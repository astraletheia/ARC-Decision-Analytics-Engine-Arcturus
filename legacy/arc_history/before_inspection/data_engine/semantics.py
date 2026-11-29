"""Dataset-independent role proposals, structure routing and read-only label audit."""
import re
from itertools import combinations
import numpy as np
import pandas as pd

IDENTIFIERS={'Identifier','Product ID','Equipment ID','Lot ID','Segment ID','Cycle ID','Index','Source'}
LABELS={'Label','Target Label','Auxiliary Label'}
STRUCTURES={'tabular':'정형 데이터','product_lot':'제품 및 Lot 단위 데이터','time_series':'시계열 데이터',
    'raw_waveform':'고속 원파형 데이터','repeated':'반복 측정 데이터','experimental':'실험계획 데이터',
    'mixed':'복합 데이터','unknown':'미확인 데이터'}

def binary(series):
    values=set(pd.to_numeric(series.dropna(),errors='coerce'))
    return bool(values) and values.issubset({0,1})

def role_proposals(df):
    out={}
    for c in df:
        s=df[c];name=str(c).strip();n=name.casefold();role='Unknown';reason=[]
        # Labels precede equipment-name matching: "Machine failure" is not an asset ID.
        rules=[(r'equipment_state|\blabel\b|\bclass\b','Label'),
            (r'\btarget\b|(?:machine|system|overall|total)[ _]*(?:failure|fault|defect)|^(?:failure|fault|defect)$','Target Label'),
            (r'failure|fault|defect','Auxiliary Label'),
            (r'product[ _-]*(?:id|code)|제품.*(?:id|번호|코드)','Product ID'),
            (r'segment[ _-]*id','Segment ID'),(r'cycle[ _-]*id','Cycle ID'),
            (r'(?:lot|batch)[ _-]*(?:id|code|number)|^lot$','Lot ID'),
            (r'(?:equipment|machine|asset)[ _-]*(?:id|code|no|number)$|^(?:equipment|machine|asset)$','Equipment ID'),
            (r'source_row|index|^unnamed|pos_in_seg|seg_len|dt_sec','Index'),
            (r'(^|[ _])id($|[ _])|^u(?:i|di|id)$|identifier|serial[ _]*(?:no|number)|(?:record|sample|row)[ _]*(?:no|number)','Identifier'),
            (r'^source$','Source'),(r'timestamp|datetime|^time$|^date$|elapsed','Timestamp')]
        for pattern,candidate in rules:
            if re.search(pattern,n): role=candidate;reason.append('컬럼명에 '+candidate+' 역할을 나타내는 표현이 있음');break
        if role=='Unknown':
            if binary(s): role='Categorical Variable';reason.append('0/1 값: 이진 센서·상태·라벨 의미를 값만으로 확정할 수 없음')
            elif pd.api.types.is_numeric_dtype(s):
                v=pd.to_numeric(s,errors='coerce').dropna()
                role='Numeric Signal';reason.append('수치형 값: 측정량 의미·단위는 미확인')
                if len(v)>2 and v.is_unique and np.allclose(np.diff(v),1): reason.append('연속 정수 패턴: 순번인지 실제 측정값인지 확인 필요')
            else: role='Categorical Variable';reason.append('문자열/범주형 값')
        out[c]={'role':role,'status':'candidate','basis':reason,'uncertainty':'사용자 또는 문서로 의미 확인 필요',
            'binary':binary(s),'unique':int(s.nunique(dropna=True))}
    # Generic abbreviations next to an overall target are possible auxiliary labels.
    # No AI4I name list or dataset-name switch is used.
    if any(v['role']=='Target Label' for v in out.values()):
        for c,v in out.items():
            if v['role']=='Categorical Variable' and v['binary'] and re.fullmatch(r'[A-Z][A-Z0-9_]{1,11}',str(c)):
                v.update(role='Auxiliary Label',uncertainty='약어 이진 컬럼: 고장 라벨인지 이진 센서인지 사용자 확인 필요')
                v['basis'].append('전체 목표 라벨과 함께 존재하는 대문자 약어 이진 컬럼')
    return out

def classify_structure(roles,config,timestamp_column):
    requested=config.get('data_structure','auto')
    if requested not in {'auto',*STRUCTURES}: raise ValueError('지원하지 않는 데이터 구조입니다.')
    interpretation=config.get('index_interpretation') or {}
    kind=interpretation.get('spec',{}).get('record_kind') if interpretation.get('status')=='validated_mapping' else None
    if requested!='auto': selected=requested;source='user';basis='사용자가 분석 단위를 선택함'
    elif kind in ['production_records','events']: selected='tabular';source='ai_candidate';basis='문서 기반 기록 단위 명세'
    elif kind=='time_series': selected='time_series';source='ai_candidate';basis='문서 기반 시계열 후보; 시간축과 샘플링은 별도 확인'
    elif timestamp_column: selected='time_series';source='auto_candidate';basis='시간 컬럼 존재; 등간격/물리 센서 여부는 별도 검증'
    elif 'Lot ID' in roles.values(): selected='product_lot';source='auto_candidate';basis='Lot 식별자 후보 존재; 행 단위 확인 필요'
    elif any(r not in IDENTIFIERS|{'Unknown'} for r in roles.values()): selected='tabular';source='auto_candidate';basis='시간축 없는 컬럼/행 구조'
    else: selected='unknown';source='auto_candidate';basis='관측 단위 근거 부족'
    time_based=selected in {'time_series','raw_waveform'} or selected in {'repeated','mixed'} and bool(timestamp_column)
    time_status='not_applicable' if not time_based and selected not in {'unknown','mixed'} else 'unknown' if not timestamp_column else 'pending_validation'
    current=['컬럼 역할·결측·중복 감사','수치 분포·범주 분포','목표/보조 라벨 감사','Feature 제외 목록 검토']
    paths={
        'tabular':['목표 라벨 정의','클래스별 분포 비교','ID·보조 라벨 누수 검토'],
        'product_lot':['제품/Lot 그룹별 분포 비교','같은 그룹의 학습·평가 중복 검토'],
        'time_series':['시간 역전·Gap·Segment 감사','샘플링/집계 단위 검토'],
        'raw_waveform':['센서 취득주파수·대역폭·anti-aliasing 확인','연속 기록시간 검토'],
        'repeated':['측정 대상·반복 번호 확인','대상별 묶음 및 독립성 검토'],
        'experimental':['인자·수준·반복·무작위화 확인','설계표 검토'],
        'mixed':['서로 다른 관측 단위 분리','시간축·제품·실험 자료 연결키 검토'],
        'unknown':['한 행의 관측 단위와 변수 의미 확인']}
    return {'kind':selected,'name':STRUCTURES[selected],'source':source,'basis':basis,'time_based':time_based,
        'time_status':time_status,'available_now':current+(['시간축·Gap·Segment 계산'] if time_based and timestamp_column else []),
        'recommended_review':paths[selected],
        'future_implementation':['본격적인 머신러닝','DSP·Cycle 분석','고급 SPC/실험계획 분석'],
        'time_limit':'시간 컬럼이 없으면 행 순서를 실제 시간 간격으로 해석하지 않음'}

def token(value):
    if pd.isna(value): return '<missing>'
    if isinstance(value,(bool,np.bool_)): return str(int(value))
    if isinstance(value,(int,float,np.number)) and np.isfinite(value): return format(float(value),'.15g')
    return str(value)

def label_audit(df,roles,config,metadata):
    labels=[c for c in df if roles[c] in LABELS]
    candidates=[c for c in labels if roles[c]=='Target Label']
    target=config.get('target_label') if 'target_label' in config else candidates[0] if len(candidates)==1 else labels[0] if len(labels)==1 else None
    if target is not None and target not in labels: raise ValueError('목표 라벨은 Label 역할로 지정한 실제 컬럼이어야 합니다.')
    auxiliary=config.get('auxiliary_labels',[c for c in labels if c!=target])
    if any(c not in labels or c==target for c in auxiliary) or len(set(auxiliary))!=len(auxiliary): raise ValueError('보조 라벨 선택이 잘못됐습니다.')
    distributions=[]
    for c in labels:
        counts=df[c].map(token).value_counts(dropna=False)
        valid_counts=counts.drop('<missing>',errors='ignore');minimum=int(valid_counts.min()) if len(valid_counts) else None
        distributions.append({'column':c,'usage':'target' if c==target else 'auxiliary' if c in auxiliary else 'unused_label',
            'counts':{str(k):int(v) for k,v in counts.items()},'class_count':len(valid_counts),'minority_ratio':minimum/int(valid_counts.sum()) if minimum is not None else None,
            'majority_to_minority_ratio':float(valid_counts.max()/minimum) if minimum else None,
            'imbalance_candidate':len(valid_counts)>1 and minimum/int(valid_counts.sum())<config.get('imbalance_ratio',.1),
            'missing':int(df[c].isna().sum())})
    positives={};invalid=[]
    for c in ([target] if target else [])+auxiliary:
        if binary(df[c]): positives[c]=pd.to_numeric(df[c],errors='coerce').eq(1)
        else: invalid.append(c)
    comparable=[c for c in auxiliary if c in positives]
    overlap=[];multi=None;disagreement={'status':'unknown','reason':'전체 목표 및 이진 보조 라벨이 필요함','count':None,'rows':[]}
    if comparable:
        matrix=pd.DataFrame({c:positives[c] for c in comparable});complete=df[comparable].notna().all(axis=1)
        multi=int((matrix.sum(axis=1).ge(2)&complete).sum())
        for a,b in combinations(comparable,2): overlap.append({'label_a':a,'label_b':b,'both_one_count':int((positives[a]&positives[b]&complete).sum())})
        if target in positives:
            valid=complete&df[target].notna();union=matrix.any(axis=1);mismatch=valid&positives[target].ne(union)
            rows=np.flatnonzero(mismatch.to_numpy()).tolist()
            disagreement={'status':'computed','comparison':'target == OR(auxiliary); 1값 구조 비교이며 의미는 별도 확인',
                'count':int(mismatch.sum()),'compared_rows':int(valid.sum()),'excluded_missing_rows':int((~valid).sum()),
                'target_one_without_auxiliary':int((valid&positives[target]&~union).sum()),'auxiliary_one_without_target':int((valid&~positives[target]&union).sum()),
                'rows':rows,'correction':'none; original labels preserved'}
    normal={str(x) for x in config.get('normal_label_values',[])};abnormal={str(x) for x in config.get('abnormal_label_values',[])}
    if normal&abnormal: raise ValueError('정상·고장 라벨 값이 중복됩니다.')
    semantics=bool(config.get('label_meanings_confirmed')) and bool(normal) and bool(abnormal) and bool(target)
    trusted=bool(config.get('label_trusted')) and semantics
    normal_count=abnormal_count=None;unmapped=None
    if semantics:
        vals=df[target].map(token);normal_count=int(vals.isin(normal).sum());abnormal_count=int(vals.isin(abnormal).sum());unmapped=int((~vals.isin(normal|abnormal)).sum())
    auto='Mixed' if trusted and normal_count and abnormal_count else 'Normal' if trusted and normal_count==len(df) else 'Abnormal' if trusted and abnormal_count==len(df) else 'Unknown'
    source=metadata.get('role_source','legacy_unverified');user_role=metadata.get('role','Unknown')
    selected=user_role if source=='user' and user_role!='Unknown' else auto
    ids=[c for c in df if roles[c] in IDENTIFIERS];excluded=ids+labels
    # Ambiguous binary variables remain out of numeric sensor analysis; may be categorical inputs after review.
    features=[c for c in df if roles[c] in {'Numeric Signal','Categorical Variable'}]
    return {'status':'computed' if labels else 'not_applicable','target':target,'target_source':config.get('target_label_source','user' if 'target_label' in config else 'candidate'),
        'auxiliary_labels':auxiliary,'distributions':distributions,'label_meanings_confirmed':semantics,'label_trusted':trusted,
        'normal_rows':normal_count,'abnormal_rows':abnormal_count,'unmapped_rows':unmapped,'overlap':overlap,'multi_label_rows':multi,
        'disagreement':disagreement,'nonbinary_labels':invalid,'positive_convention':'binary 1; semantic meaning not assumed',
        'feature_columns':features,'excluded_features':excluded,'leakage_review':{'status':'review_required' if labels or ids else 'unknown',
            'excluded_identifiers':ids,'excluded_targets':labels,'reason':'목표 및 보조 고장 라벨을 입력 Feature에서 모두 제외; ID 및 그룹 분할은 별도 확인'},
        'dataset_role':{'user_value':user_role,'user_source':source,'automatic_value':auto,'effective_value':selected,
            'conflict':source=='user' and user_role in {'Normal','Abnormal','Mixed'} and auto!='Unknown' and user_role!=auto,
            'effective_source':'user' if source=='user' and user_role!='Unknown' else 'verified_label_distribution' if auto!='Unknown' else 'unknown'}}
