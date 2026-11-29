"""Read-only AND/OR views and audit findings linked to stable source records."""
import numpy as np
import pandas as pd
from data_engine.workspace import current_frame, row_locations

NUMERIC_ROLES={'Numeric Signal','Continuous Feature','Discrete Feature'}
FEATURE_ROLES=NUMERIC_ROLES|{'Categorical Variable','Categorical Feature','Binary State'}


def filter_mask(frame,conditions,combine='AND'):
    if combine not in {'AND','OR'}: raise ValueError('Use AND or OR')
    result=pd.Series(combine=='AND',index=frame.index)
    if not conditions: return pd.Series(True,index=frame.index)
    for condition in conditions:
        c=condition['column'];op=condition['operator'];value=condition.get('value')
        if c not in frame: raise ValueError('필터 컬럼이 없습니다: '+c)
        s=frame[c]
        if op=='contains': match=s.astype('string').str.contains(str(value),case=False,regex=False,na=False)
        elif op=='equals': match=s.astype('string').eq(str(value)).fillna(False)
        elif op=='in': match=s.astype('string').isin([str(x) for x in value])
        elif op=='between':
            lo,hi=value
            if lo>hi: raise ValueError('최솟값은 최댓값 이하여야 합니다.')
            match=pd.to_numeric(s,errors='coerce').between(lo,hi)
        elif op=='missing': match=s.isna()
        else: raise ValueError('지원하지 않는 필터 조건입니다.')
        result=result&match if combine=='AND' else result|match
    return result


def view(frame,conditions=None,combine='AND',search='',sort=None,ascending=True):
    mask=filter_mask(frame,conditions or [],combine)
    if search:
        matches=frame.astype('string').apply(lambda s:s.str.contains(search,case=False,regex=False,na=False)).any(axis=1)
        mask &= matches
    out=frame.loc[mask].copy()
    if sort:
        try: out=out.sort_values(sort,ascending=ascending,kind='stable')
        except TypeError: out=out.loc[out[sort].astype(str).sort_values(ascending=ascending,kind='stable').index]
    return out


def findings(frame,roles,profile,near_constant=.99):
    n=len(frame);result=[]
    def add(kind,column,mask,status,criterion,reason,next_action):
        positions=np.flatnonzero(np.asarray(mask,dtype=bool)).tolist()
        result.append({'id':kind+':'+str(column),'kind':kind,'column':column,'count':len(positions),
            'ratio':len(positions)/n if n else 0.,'positions':positions,'status':status if positions else 'PASS',
            'criterion':criterion,'reason':reason,'next_action':next_action})
    add('Duplicate Rows',None,frame.duplicated(keep=False),'REVIEW','All columns equal, all members of duplicate groups',
        '동일한 값의 행이 같은 관측을 뜻하지는 않음','식별자·관측 단위를 확인 후 사본에서 제거 검토')
    for c in frame:
        s=frame[c];num=pd.to_numeric(s,errors='coerce');finite=num.replace([np.inf,-np.inf],np.nan).dropna();role=roles.get(c,'Unknown')
        add('Missing Values',c,s.isna(),'WARNING','isna, not empty-string inference','결측 위치를 계산함','결측 원인·삭제/대체 필요성 검토')
        add('Infinite Values',c,np.isinf(num.to_numpy(dtype=float,na_value=np.nan)),'WARNING','numeric +inf / -inf','유한 수치가 아님','원본 확인 후 지정값 수정 검토')
        if role in NUMERIC_ROLES:
            add('Numeric Conversion Failure',c,s.notna()&num.isna(),'ERROR','to_numeric(errors=coerce), originally non-null','지정한 수치 역할과 값 충돌','자료형·역할 또는 원본 값을 검토')
        else:
            result.append({'id':'Numeric Conversion Failure:'+c,'kind':'Numeric Conversion Failure','column':c,'count':None,'ratio':None,'positions':[],
                'status':'NOT_APPLICABLE','criterion':'Only declared numeric features','reason':'문자열·라벨·ID의 수치 변환 실패를 오류로 취급하지 않음','next_action':'역할 확인'})
        is_constant=s.nunique(dropna=True)==1
        add('Constant Column',c,s.notna()&is_constant,'INFO','one non-null unique value','상수는 자동 오류가 아님','설계상 고정값인지 검토')
        if role in NUMERIC_ROLES:
            common=s.value_counts(dropna=True,normalize=True)
            dominant=s.value_counts(dropna=True).index[0] if len(common) else None
            mask=s.eq(dominant).fillna(False) if len(common) and common.iloc[0]>=near_constant else np.zeros(n,bool)
            add('Near-constant Candidate',c,mask,'REVIEW',f'dominant non-null ratio >= {near_constant}',
                '수치 Feature 탐색 기준, 고장 판정 아님','운전 조건·분해능 검토')
            if len(finite):
                q1,q3=finite.quantile([.25,.75]);iqr=q3-q1;low=q1-1.5*iqr;high=q3+1.5*iqr
                add('IQR Outlier Candidate',c,(num.lt(low)|num.gt(high))&np.isfinite(num),'REVIEW',f'finite values outside [{low:g}, {high:g}], Q1/Q3 +/- 1.5 IQR',
                    '극단값 후보는 오류·희소 고장 확정이 아님','분포·라벨·물리 전제 확인')
        if role in {'Identifier','Product ID','Equipment ID','Lot ID','Index','Group'}:
            add('Identifier Repetition',c,s.notna()&s.duplicated(keep=False),'REVIEW','non-null repeated identifier',
                '그룹 키의 반복은 정상일 수 있음','고유 키인지 그룹 키인지 확인')
        if role in {'Categorical Variable','Categorical Feature','Binary State'}:
            counts=s.value_counts(dropna=True);rare=counts[counts/max(1,s.notna().sum())<.01].index
            add('Rare Category',c,s.isin(rare),'INFO','non-null category ratio < 0.01, exploration threshold',
                '희소 범주는 오류가 아님','범주 의미 확인')
    label=profile.get('label_audit',{})
    d=label.get('disagreement',{});mask=np.zeros(n,bool)
    if d.get('status')=='computed': mask[d['rows']]=True
    add('Label Disagreement',label.get('target'),mask,'REVIEW','binary target != OR(auxiliary), structural comparison only',
        'OR 관계는 사용자 확인 전 의무 관계가 아님','라벨 생성 방식·관계 확인, 자동 수정 없음')
    if d.get('status')!='computed': result[-1].update(status='UNKNOWN' if label.get('target') else 'NOT_APPLICABLE',count=None,ratio=None)
    return result


def enrich(profile,frame,roles,confirmations=None):
    """Extend the legacy numerical audit without replacing its algorithms."""
    from data_engine.semantics import IDENTIFIERS,LABELS
    confirmations=confirmations or {}
    checks=findings(frame,roles,profile,profile.get('audit_config',{}).get('near_constant_ratio',.99))
    for distribution in profile.get('label_audit',{}).get('distributions',[]):
        checks.append({'id':'Label Distribution:'+distribution['column'],'kind':'Label Distribution','column':distribution['column'],
            'count':distribution.get('class_count'),'ratio':distribution.get('minority_ratio'),'positions':[],
            'status':'REVIEW' if distribution.get('imbalance_candidate') else 'INFO','criterion':'minority class ratio < configured imbalance threshold',
            'reason':'희소 고장 라벨을 준상수 연속 Feature로 분류하지 않음','next_action':'라벨 신뢰성·평가 분할 검토'})
    time_column=profile.get('timestamp_column')
    if time_column:
        s=frame[time_column];unit=profile.get('audit_config',{}).get('timestamp_unit','unknown')
        if pd.api.types.is_numeric_dtype(s):
            factors={'s':1.,'ms':.001,'us':1e-6,'ns':1e-9}
            t=pd.to_numeric(s,errors='coerce')*factors[unit] if unit in factors else None
        else: t=pd.to_datetime(s,errors='coerce',utc=True,format='mixed')
        if t is not None:
            delta=t.diff();zero=pd.Timedelta(0) if pd.api.types.is_datetime64_any_dtype(t) else 0
            for kind,mask,reason in [('Timestamp Parsing',t.isna(),'시간 파싱 실패 위치'),('Timestamp Reversal',delta.lt(zero),'현재 관측 순서에서 시간 역전'),('Timestamp Repetition',t.notna()&t.duplicated(keep=False),'시간 중복은 그룹·반복 관측일 수 있음')]:
                positions=np.flatnonzero(mask.to_numpy()).tolist()
                checks.append({'id':kind+':'+time_column,'kind':kind,'column':time_column,'count':len(positions),'ratio':len(positions)/len(frame),
                    'positions':positions,'status':'REVIEW' if positions else 'PASS','criterion':reason,'reason':reason,'next_action':'시간 단위·그룹·관측 순서 확인, 자동 정렬 없음'})
    for c in profile['columns']:
        c['role']=roles[c['column']]
        if c['role'] not in NUMERIC_ROLES: c['near_constant_candidate']=None
    candidates=[c for c in frame if roles[c] in FEATURE_ROLES]
    excluded=[c for c in frame if roles[c] in IDENTIFIERS|LABELS|{'Group','Ignore'}]
    profile['feature_sets']={'descriptive_analysis_columns':list(frame), 'feature_candidates':candidates,
        'confirmed_features':[c for c in candidates if confirmations.get(c)],'excluded_features':excluded,
        'target_labels':[profile['label_audit']['target']] if profile.get('label_audit',{}).get('target') else [c for c in frame if roles[c]=='Target Label'],
        'auxiliary_labels':list(profile.get('label_audit',{}).get('auxiliary_labels',[c for c in frame if roles[c]=='Auxiliary Label'])),
        'unresolved_columns':[c for c in frame if roles[c]=='Unknown' or not confirmations.get(c)]}
    profile['checks']=checks
    profile['review_items']=[{k:v for k,v in x.items() if k!='positions'} for x in checks if x['status'] in {'REVIEW','WARNING','ERROR','UNKNOWN'}]
    profile['descriptive_all_numeric']=frame.select_dtypes('number').replace([np.inf,-np.inf],np.nan).describe().to_dict() if len(frame.select_dtypes('number').columns) else {}
    profile['observation_structure']={'timestamp_present':any(r=='Timestamp' for r in roles.values()),
        'row_order_meaning':'UNKNOWN','observation_order':'UNKNOWN','actual_time_axis':'COMPUTED' if profile.get('stored_sampling_hz') else 'UNKNOWN',
        'equally_spaced':profile.get('sampling_consistent'),'continuous_segments':profile.get('segment_count'),
        'group_columns':[c for c in frame if roles[c] in {'Group','Equipment ID','Lot ID','Product ID'}],
        'limitation':'Missing timestamps do not prove row independence; order meaning requires confirmation.'}
    profile['result_status']='current'
    return profile
