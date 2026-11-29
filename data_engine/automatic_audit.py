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
from data_engine.workspace import current_frame,identity
from data_engine.inspection import enrich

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
    if data.get('attribute_profile'):
        from core.attributes import effective
        goal=effective(data['attribute_profile'],'dataset','analysis_goal')
        aliases={'explore':'explore','diagnosis':'diagnose','diagnose':'diagnose','quality':'quality','detection':'detect','detect':'detect','forecast':'forecast','improve':'improve','modal':'modal'}
        if goal and str(goal).casefold() in aliases: cfg['project_goal']=aliases[str(goal).casefold()]
    cfg['workspace_identity']=identity(data)
    cfg.update(index_interpretation=active,role_confirmations=data.get('role_confirmations',{}))
    return cfg

def calculation_key(data,config,pid,did):
    fields=['data_structure','timestamp_column','timestamp_unit','timestamp_mode','time_column','gap_multiplier','gap_seconds',
        'jitter_ratio','consistent_fraction','boundary_columns','minimum_segment_samples','near_constant_ratio','target_hz']
    interpretation=config.get('index_interpretation') or {}
    return digest({'version':version(),'project':pid,'dataset':did,'source':data['metadata']['sha256'],
        'parser':{k:data['metadata'].get(k) for k in ['encoding','separator']},
        'roles':data['roles'],'data_version':config.get('workspace_identity',{}).get('data_version',0),
        'calculation':{k:config.get(k) for k in fields},'record_kind':interpretation.get('spec',{}).get('record_kind')})

def compute_profile(raw,metadata,roles,config,pid,did,frame=None):
    if frame is None: frame,_=read_csv(raw,metadata['encoding'],metadata['separator'])
    import numpy as np
    original=frame
    aliases={'Continuous Feature':'Numeric Signal','Discrete Feature':'Numeric Signal','Categorical Feature':'Categorical Variable','Binary State':'Categorical Variable','Group':'Identifier','Ignore':'Source'}
    mapped={c:aliases.get(r,r) for c,r in roles.items()};cfg=copy.deepcopy(config)
    row_ids=frame.attrs.get('source_row_ids',list(range(len(frame))))
    helper=None
    if len(row_ids)>1 and any(b-a!=1 for a,b in zip(row_ids,row_ids[1:])):
        helper='__ARC_source_continuity__'
        while helper in frame: helper+='_' 
        frame=frame.copy();frame[helper]=np.r_[True,np.diff(row_ids)!=1].cumsum();mapped[helper]='Index'
        cfg['boundary_columns']=list(cfg.get('boundary_columns',[]))+[helper]
    result=audit(frame,metadata,mapped,cfg,pid,did)
    if helper:
        result['columns']=[c for c in result['columns'] if c['column']!=helper]
        result['column_count']=len(original.columns);result['memory_bytes']=int(original.memory_usage(deep=True).sum())
        for field in ['excluded_features']:
            result[field]=[c for c in result[field] if c!=helper]
        result['label_audit']['excluded_features']=[c for c in result['label_audit']['excluded_features'] if c!=helper]
        result['label_audit']['leakage_review']['excluded_identifiers']=[c for c in result['label_audit']['leakage_review']['excluded_identifiers'] if c!=helper]
        result['audit_config']=copy.deepcopy(config)
    result=enrich(result,original,roles,config.get('role_confirmations'))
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
    if not data.get('raw') and not data.get('working'):
        state.update(status='saved_result' if data.get('profile') else 'source_required',
            message='저장된 결과입니다. 변경 사항을 다시 감사하려면 같은 원본 CSV를 재등록하세요.')
        return False
    if not force and state.get('failed_signature')==signature: return False
    start=perf_counter()
    try:
        if data.get('raw') and hashlib.sha256(data['raw']).hexdigest()!=data['metadata']['sha256']:
            raise ValueError('원본 파일 해시가 변경됐습니다. 변경된 CSV를 새 Dataset으로 등록하세요.')
        major=calculation_key(data,config,pid,did)
        if data.get('profile') and state.get('calculation_key')==major and not force:
            # Semantic-only changes do not rerun missing/statistical/time/segment scans.
            frame=current_frame(data)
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
            result=enrich(result,frame,data['roles'],config.get('role_confirmations'));mode='semantic_update'
        else:
            if data.get('working'):
                frame=current_frame(data);frame.attrs['source_row_ids']=data['working']['row_ids']
                result=compute_profile(data.get('raw'),data['metadata'],data['roles'],config,pid,did,frame=frame)
            else: result=compute_profile(data['raw'],data['metadata'],data['roles'],config,pid,did)
            mode='full'
        result['workspace_identity']=identity(data)
        result['row_identity']={'source_sha256':data['metadata']['sha256'],'source_record_positions':data.get('working',{}).get('row_ids',list(range(result['row_count']))),
            'meaning':'zero-based logical CSV record positions, not physical file line numbers'}
        if data.get('attribute_profile'):
            from core.attributes import effective
            attrs=data['attribute_profile']
            result['observation_structure']['row_order_meaning']=effective(data['attribute_profile'],'dataset','order_meaning') or 'UNKNOWN'
            result['observation_structure']['observation_order']=effective(data['attribute_profile'],'dataset','observation_unit') or 'UNKNOWN'
            result['attribute_summary']={'version':attrs['version'],'unknown_count':len(attrs.get('unknown_information',[])),
                'conflicts':copy.deepcopy(attrs.get('conflicts',[])),'physical_interpretation':'not automatically verified'}
            result['attribute_facts']={name:{key:effective(attrs,cid,key) for key in ['unit','physical_quantity','sensor_acquisition_hz','sensor_bandwidth_hz','sensor_location','measurement_direction','anti_aliasing','synchronization','signal_representation']} for name,cid in data['working']['column_ids'].items()}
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
