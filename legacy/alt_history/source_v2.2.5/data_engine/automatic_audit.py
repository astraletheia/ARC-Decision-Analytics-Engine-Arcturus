"""Dataset-scoped automatic audit lifecycle. No UI, AI or external service calls."""
import copy
import hashlib
import json
from datetime import datetime,timezone
from time import perf_counter
from data_engine.loader import read_csv
from data_engine.audit import audit
from data_engine.semantics import LABELS,label_audit
from core.registry_loader import version

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()).hexdigest()

def default_config(data,purpose):
    roles=data['roles'];settings=copy.deepcopy(data.get('semantic_settings',{}))
    labels=[c for c,r in roles.items() if r in LABELS];targets=[c for c in labels if roles[c]=='Target Label']
    target=targets[0] if len(targets)==1 else labels[0] if len(labels)==1 else None
    interpretation=data.get('index_spec')
    active=interpretation if interpretation and interpretation.get('status')=='validated_mapping' else None
    spec=active['spec'] if active else {}
    times=[c for c,r in roles.items() if r=='Timestamp']
    cfg={'project_goal':purpose,'data_structure':'auto','target_label':target,'target_label_source':'candidate',
        'auxiliary_labels':[c for c in labels if c!=target],'normal_label_values':[],'abnormal_label_values':[],
        'label_meanings_confirmed':False,'label_trusted':False,'timestamp_column':spec.get('timestamp_column',times[0] if times else None),
        'timestamp_unit':spec.get('timestamp_unit','unknown'),'timestamp_mode':'datetime','time_column':None,
        'gap_multiplier':1.5,'gap_seconds':None,'jitter_ratio':.05,'target_hz':None,'boundary_columns':[]}
    cfg.update(settings)
    cfg.update(data.get('audit_settings',{}))
    cfg.update(index_interpretation=active,role_confirmations=data.get('role_confirmations',{}))
    return cfg

def calculation_key(data,config,pid,did):
    fields=['data_structure','timestamp_column','timestamp_unit','timestamp_mode','time_column','gap_multiplier','gap_seconds',
        'jitter_ratio','consistent_fraction','boundary_columns','minimum_segment_samples','near_constant_ratio','target_hz']
    interpretation=config.get('index_interpretation') or {}
    return digest({'version':version(),'project':pid,'dataset':did,'source':data['metadata']['sha256'],
        'parser':{k:data['metadata'].get(k) for k in ['encoding','separator']},
        'roles':data['roles'],'calculation':{k:config.get(k) for k in fields},'record_kind':interpretation.get('spec',{}).get('record_kind')})

def compute_profile(raw,metadata,roles,config,pid,did):
    frame,_=read_csv(raw,metadata['encoding'],metadata['separator'])
    result=audit(frame,metadata,roles,config,pid,did)
    interpretation=config.get('index_interpretation')
    if interpretation:
        result['index_interpretation']=copy.deepcopy(interpretation)
        if interpretation['spec']['record_kind'] in ['production_records','events']:
            result['sampling']['interpretation']='Intervals between records; not continuous sensor sampling'
    return result

def questions(profile):
    result=[];labels=profile.get('label_audit',{})
    if labels.get('distributions'):
        if not labels.get('target'): result.append({'id':'target','text':'여러 라벨 중 분석할 목표 라벨을 선택하세요.'})
        if not labels.get('label_meanings_confirmed'): result.append({'id':'label_meanings','text':'정상·고장 값의 의미와 라벨 신뢰성을 확인하세요. 분포·불일치 계산은 이미 완료됐습니다.'})
        elif not labels.get('label_trusted'): result.append({'id':'label_trust','text':'라벨 출처와 신뢰성을 확인하세요. 미확인 상태로도 기본 결과를 검토할 수 있습니다.'})
    ambiguous=[c['column'] for c in profile['columns'] if c['role'] in {'Auxiliary Label','Unknown'} and c.get('role_status')!='user_confirmed']
    if ambiguous: result.append({'id':'roles','text':'역할 후보 확인: '+', '.join(ambiguous)})
    structure=profile.get('data_structure',{})
    if structure.get('kind')=='unknown': result.append({'id':'structure','text':'한 행의 관측 단위를 확인하세요.'})
    if structure.get('time_based') and profile.get('stored_sampling_hz') is None:
        result.append({'id':'timestamp','text':'시간 컬럼의 형식·숫자 단위·유효한 시간 간격을 확인하세요. 시간 외 감사는 완료됐습니다.'})
    return result

def ensure_audit(data,pid,did,purpose='explore',force=False):
    """Return True only if a new result was calculated. Reuse survives menu changes/restores."""
    config=default_config(data,purpose)
    actual_hash=hashlib.sha256(data['raw']).hexdigest() if data.get('raw') else data['metadata']['sha256']
    signature=digest({'calculation':calculation_key(data,config,pid,did),'config':config,'metadata':data['metadata'],'actual_hash':actual_hash})
    state=data.setdefault('audit_state',{})
    if not force and data.get('profile') and state.get('signature')==signature:
        if state.get('status') in {'failed','saved_result','source_required'}:
            state.update(status='complete_with_questions' if state.get('questions') else 'complete',failed_signature=None,error=None,message=None)
        return False
    if not data.get('raw'):
        state.update(status='saved_result' if data.get('profile') else 'source_required',
            message='저장된 결과입니다. 변경 사항을 다시 감사하려면 같은 원본 CSV를 재등록하세요.')
        return False
    if not force and state.get('failed_signature')==signature: return False
    start=perf_counter()
    try:
        if hashlib.sha256(data['raw']).hexdigest()!=data['metadata']['sha256']:
            raise ValueError('원본 파일 해시가 변경됐습니다. 변경된 CSV를 새 Dataset으로 등록하세요.')
        major=calculation_key(data,config,pid,did)
        if data.get('profile') and state.get('calculation_key')==major and not force:
            # Semantic-only changes do not rerun missing/statistical/time/segment scans.
            frame,_=read_csv(data['raw'],data['metadata']['encoding'],data['metadata']['separator'])
            result=copy.deepcopy(data['profile']);labels=label_audit(frame,data['roles'],config,data['metadata'])
            result.update(source_file=data['metadata']['filename'],label_audit=labels,label_column=labels['target'],feature_columns=labels['feature_columns'],
                excluded_features=labels['excluded_features'],dataset_role=labels['dataset_role'],
                audit_config=copy.deepcopy(config),file_metadata=copy.deepcopy(data['metadata']),
                created_at=datetime.now(timezone.utc).isoformat())
            for col in result['columns']:
                col['role_status']='user_confirmed' if config['role_confirmations'].get(col['column']) else 'candidate'
                col['role_uncertainty']='' if col['role_status']=='user_confirmed' else '사용자 또는 문서로 의미 확인 필요'
            if config['index_interpretation']: result['index_interpretation']=copy.deepcopy(config['index_interpretation'])
            else: result.pop('index_interpretation',None)
            mode='semantic_update'
        else:
            result=compute_profile(data['raw'],data['metadata'],data['roles'],config,pid,did);mode='full'
        result['automatic_audit']={'signature':signature,'mode':mode,'duration_seconds':perf_counter()-start}
        pending=questions(result)
        result['automatic_audit'].update(status='complete_with_questions' if pending else 'complete',questions=pending)
        data['profile']=result
        state.update(status='complete_with_questions' if pending else 'complete',signature=signature,
            calculation_key=major,run_count=state.get('run_count',0)+1,last_mode=mode,
            questions=pending,failed_signature=None,error=None,message=None)
        return True
    except (ValueError,TypeError,KeyError,OverflowError) as exc:
        # Keep the last valid result. A failed configuration is not retried on every menu visit.
        state.update(status='failed',failed_signature=signature,error=str(exc),
            message='새 설정을 적용하지 못했습니다. 이전 결과는 보존했으며 아래에서 설정을 수정할 수 있습니다.')
        return False

def register_and_audit(datasets,name,raw,pid,purpose='explore',role='Unknown',encoding='auto',separator='auto'):
    from data_engine.dataset_registration import register_csv
    did,status=register_csv(datasets,name,raw,role,encoding,separator)
    ensure_audit(datasets[did],pid,did,purpose)
    return did,status
