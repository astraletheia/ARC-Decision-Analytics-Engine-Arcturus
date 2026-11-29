"""Read-only CSV auditing. Physical facts are never inferred from filenames."""
import csv
import hashlib
import io
import json
import re
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from core.registry_loader import version

ROLES=['Timestamp','Numeric Signal','Categorical Variable','Label','Target Label','Auxiliary Label','Identifier','Product ID','Equipment ID','Lot ID','Segment ID','Cycle ID','Index','Source','Unknown']
DATASET_ROLES=['Normal','Abnormal','Mixed','Train','Calibration','Validation','Test','Unknown']
def dt_histogram(values):
    a=np.asarray(values,dtype=float)
    if not len(a): return {'counts':[],'edges':[]}
    if np.ptp(a)<max(abs(float(np.median(a)))*1e-10,1e-12):
        center=float(np.median(a));width=max(abs(center)*.01,1e-9)
        counts,edges=np.histogram(a,bins=1,range=(center-width,center+width))
    else: counts,edges=np.histogram(a,bins=min(30,len(a)))
    return {'counts':counts.tolist(),'edges':edges.tolist()}
def safe_json(value):
    def clean(v):
        if isinstance(v,dict): return {str(k):clean(x) for k,x in v.items()}
        if isinstance(v,(list,tuple)): return [clean(x) for x in v]
        if isinstance(v,(float,np.floating)): return float(v) if np.isfinite(v) else None
        if isinstance(v,np.integer): return int(v)
        if isinstance(v,np.bool_): return bool(v)
        return v
    return json.dumps(clean(value),ensure_ascii=False,allow_nan=False,indent=2)

def read_csv(raw,encoding='auto',separator='auto',limit_mb=50):
    if not raw or len(raw)>limit_mb*1024**2: raise ValueError('Empty file or file exceeds configured 50 MB limit')
    if raw.startswith(b'PK\x03\x04'):
        raise ValueError('이 파일은 텍스트 CSV가 아닌 ZIP 기반 파일입니다. Excel 파일의 확장자만 CSV로 바꾼 경우 Excel에서 CSV UTF-8로 다른 이름으로 저장한 뒤 등록하세요.')
    if raw.startswith(bytes.fromhex('d0cf11e0a1b11ae1')):
        raise ValueError('이 파일은 Excel XLS 형식입니다. 확장자 변경 대신 CSV UTF-8로 내보낸 뒤 등록하세요.')
    errors=[]
    for enc in (['utf-8-sig','cp949','utf-16'] if encoding=='auto' else [encoding]):
        try:
            text=raw.decode(enc)
            if '\x00' in text: raise ValueError('Binary content')
            if separator=='auto':
                try: sep=csv.Sniffer().sniff(text[:65536],delimiters=',;\t|').delimiter
                except csv.Error: sep=','
            else: sep=separator
            df=pd.read_csv(io.StringIO(text),sep=sep,on_bad_lines='error',low_memory=False)
            if len(df.columns)==0 or df.empty: raise ValueError('CSV has no data rows')
            if len(df)>2_000_000 or df.memory_usage(deep=True).sum()>512*1024**2: raise ValueError('Decoded data exceeds memory/row limit')
            return df,{'encoding':enc,'separator':sep,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
        except (UnicodeError,ValueError,csv.Error,pd.errors.ParserError) as exc: errors.append(str(exc))
    raise ValueError('CSV parse failed: '+'; '.join(errors))

def infer_roles(df):
    from analysis.data_quality.semantics import role_proposals
    return {c:p['role'] for c,p in role_proposals(df).items()}

def audit(df,metadata,roles,config,project_id,dataset_id):
    if df.empty: raise ValueError('No observations')
    if any(r not in ROLES for r in roles.values()): raise ValueError('Unknown column role')
    from analysis.data_quality.semantics import role_proposals,classify_structure,label_audit,LABELS
    if set(roles)!=set(df.columns): raise ValueError('컬럼 역할 목록이 실제 CSV와 일치하지 않습니다.')
    proposals=role_proposals(df)
    n=len(df); quality=[]; stats={}; columns=[]
    for c in df:
        s=df[c]; numeric=pd.to_numeric(s,errors='coerce'); finite=numeric.replace([np.inf,-np.inf],np.nan).dropna()
        declared=roles.get(c)=='Numeric Signal'
        failures=int((s.notna()&numeric.isna()).sum()) if declared else None
        common=float(s.value_counts(normalize=True,dropna=True).iloc[0]) if s.notna().any() else None
        longest=0;run=0;prev=object()
        for x in s:
            if pd.isna(x): run=0
            else: run=run+1 if x==prev else 1
            longest=max(longest,run);prev=x
        item={'column':c,'role':roles.get(c,'Unknown'),'dtype':str(s.dtype),'unique':int(s.nunique()),'missing_count':int(s.isna().sum()),'missing_ratio':float(s.isna().mean()),'inf_count':int(np.isinf(numeric.to_numpy(dtype=float,na_value=np.nan)).sum()),'numeric_conversion_failures':failures,'constant':s.nunique()==1,'near_constant_candidate':common is not None and common>=config.get('near_constant_ratio',.99),'longest_fixed_run_samples':longest}
        columns.append(item)
        item.update(role_proposal=proposals[c]['role'],role_basis=proposals[c]['basis'],
            role_status='user_confirmed' if config.get('role_confirmations',{}).get(c) else 'candidate',
            role_uncertainty='' if config.get('role_confirmations',{}).get(c) else proposals[c]['uncertainty'])
        if item['missing_count'] or item['inf_count'] or failures: quality.append({'column':c,'issue':'missing / nonfinite / numeric conversion','details':item})
        if declared and len(finite):
            a=finite.to_numpy(dtype=float);q1,q3=np.quantile(a,[.25,.75]);iqr=q3-q1
            stats[c]={'count':len(a),'mean':float(a.mean()),'median':float(np.median(a)),'std_sample_ddof1':float(a.std(ddof=1)) if len(a)>1 else None,'variance_sample_ddof1':float(a.var(ddof=1)) if len(a)>1 else None,'std_population_ddof0':float(a.std()),'min':float(a.min()),'max':float(a.max()),'q1':q1,'q3':q3,'iqr':iqr,'rms':float(np.sqrt(np.mean(a*a))),'ac_rms':float(np.sqrt(np.mean((a-a.mean())**2))),'peak_to_peak':float(np.ptp(a)),'skewness':float(finite.skew()) if len(a)>2 else None,'kurtosis_excess':float(finite.kurt()) if len(a)>3 else None,'extreme_iqr_candidates':int(((a<q1-1.5*iqr)|(a>q3+1.5*iqr)).sum())}
    times=[c for c,r in roles.items() if r=='Timestamp']
    tc=config['timestamp_column'] if 'timestamp_column' in config else times[0] if times else None
    if tc is not None and tc not in df: raise ValueError('시간 컬럼이 CSV에 없습니다.')
    structure=classify_structure(roles,config,tc)
    if not structure['time_based']: tc=None
    labels=[c for c,r in roles.items() if r in LABELS]; segments=[];dt=None;t=None;fs=None;consistent=None;gaps=None;sampling={};temporal={};comparison={}
    if tc:
        s=df[tc]; unit=config.get('timestamp_unit','unknown');mode=config.get('timestamp_mode','datetime')
        if pd.api.types.is_numeric_dtype(s) or mode in ['elapsed','unix']:
            factors={'s':1.,'ms':.001,'us':.000001,'ns':.000000001}
            if unit in factors: t=pd.to_numeric(s,errors='coerce')*factors[unit]
            else: quality.append({'issue':'Numeric timestamp unit UNKNOWN; select s/ms/us/ns'})
        else:
            combined=s.astype(str)
            if config.get('time_column'): combined=combined+' '+df[config['time_column']].astype(str)
            parsed=pd.to_datetime(combined,errors='coerce',utc=True,format='mixed')
            # Normalize pandas datetime resolution and subtract origin before float conversion.
            ticks=parsed.dt.as_unit('ns').astype('int64')
            origin=int(ticks[parsed.notna()].iloc[0]) if parsed.notna().any() else 0
            t=pd.Series(np.where(parsed.notna(),(ticks-origin)/1e9,np.nan),index=df.index)
    if t is not None:
        dt=t.diff();positive=dt[dt>0];median=float(positive.median()) if len(positive) else None
        fs=1/median if median else None
        tolerance=config.get('jitter_ratio',.05)
        fraction=float(((positive-median).abs()<=median*tolerance).mean()) if median else None
        consistent=bool(fraction>=config.get('consistent_fraction',.99)) if fraction is not None else None
        threshold=config.get('gap_seconds') or (median*config.get('gap_multiplier',1.5) if median else None)
        gapmask=dt>threshold if threshold else pd.Series(False,index=df.index)
        gaps=bool(gapmask.any())
        boundary=gapmask|dt.le(0)|t.isna()|t.shift().isna()
        equipment=[c for c,r in roles.items() if r=='Equipment ID']+config.get('boundary_columns',[])
        for c in equipment: boundary|=df[c].ne(df[c].shift())
        ids=boundary.cumsum()
        for sid,idx in df.groupby(ids,sort=False).groups.items():
            valid=t.loc[idx].dropna();count=len(valid)
            if not count: continue
            segments.append({'segment_id':int(sid),'start_row':int(df.index.get_loc(idx[0])),'samples':count,'timestamp_span_sec':float(valid.iloc[-1]-valid.iloc[0]),'dft_record_sec':count/fs if fs else None,'dft_grid_hz':fs/count if fs else None})
        temporal={'unparseable':int(t.isna().sum()),'duplicate_timestamp_rows':int(t.dropna().duplicated().sum()),'time_reversals':int(dt.lt(0).sum())}
        sampling={'min_dt':float(dt.min()),'max_dt':float(dt.max()),'mean_dt':float(dt.mean()),'median_positive_dt':median,'std_dt':float(dt.std()),'iqr_dt':float(dt.quantile(.75)-dt.quantile(.25)),'positive_count':int(dt.gt(0).sum()),'zero_count':int(dt.eq(0).sum()),'negative_count':int(dt.lt(0).sum()),'quantiles':positive.quantile([0,.01,.25,.5,.75,.99,1]).to_dict(),'within_jitter_fraction':fraction,'gap_threshold_sec':threshold,'gap_locations':[{'row':int(i),'duration_sec':float(dt.iloc[i])} for i in np.flatnonzero(gapmask.to_numpy())],'dt_histogram':dt_histogram(positive),'multiple_sampling_regimes_candidate':not consistent if consistent is not None else None}
        for c,r in roles.items():
            if r=='Segment ID':
                old=df[c].ne(df[c].shift()); mismatch=(old!=boundary)&pd.Series(np.arange(n)>0,index=df.index)
                comparison[c]={'boundary_mismatch_rows':np.flatnonzero(mismatch.to_numpy()).tolist(),'reason':'Compare original boundaries with configured gap, duplicate, reverse, missing and equipment policy'}
        for c in ['dt_sec','pos_in_seg','seg_len','elapsed_sec']:
            if c not in df: continue
            expected={'dt_sec':dt,'pos_in_seg':df.groupby(ids).cumcount(),'seg_len':ids.map(ids.value_counts()),'elapsed_sec':t-t.groupby(ids).transform('first')}[c]
            actual=pd.to_numeric(df[c],errors='coerce');mismatch=~np.isclose(actual,expected,rtol=1e-5,atol=1e-8,equal_nan=True)
            comparison[c]={'mismatch_rows':np.flatnonzero(mismatch).tolist(),'policy':'new segment boundaries; original columns preserved'}
    sizes=[s['samples'] for s in segments]; spans=[s['timestamp_span_sec'] for s in segments]
    target=config.get('target_hz');maxn=max(sizes) if sizes else None
    profile={'schema_version':1,'app_version':version(),'project_id':project_id,'dataset_id':dataset_id,'source_file':metadata['filename'],'source_sha256':metadata['sha256'],'file_metadata':metadata,'row_count':n,'column_count':len(df.columns),'memory_bytes':int(df.memory_usage(deep=True).sum()),'columns':columns,'signal_columns':list(stats),'timestamp_column':tc,'label_column':labels[0] if labels else None,'label_distributions':{c:{str(k):int(v) for k,v in df[c].value_counts(dropna=False).items()} for c in labels},'stored_sampling_hz':fs,'sensor_sampling_hz':None,'sampling_consistent':consistent,'gaps_exist':gaps,'segment_count':len(segments) if t is not None else None,'median_segment_samples':float(np.median(sizes)) if sizes else None,'max_segment_samples':maxn,'max_segment_span_sec':max(spans) if spans else None,'segment_summary':{'min_samples':min(sizes) if sizes else None,'mean_samples':float(np.mean(sizes)) if sizes else None,'total_valid_span_sec':sum(spans),'eligible_ratio':sum(x for x in sizes if x>=config.get('minimum_segment_samples',2))/n if sizes else None},'segments':segments,'existing_segment_comparison':comparison,'sampling':sampling,'timestamp':temporal,'descriptive':stats,'duplicate_rows':int(df.duplicated().sum()),'duplicate_index':int(df.index.duplicated().sum()),'raw_waveform_verified':None,'quality_issues':quality,'audit_config':config,'analysis_limits':{'nyquist_hz':fs/2 if fs else None,'dft_grid_max_segment_hz':fs/maxn if fs and maxn else None,'samples_per_target_period':fs/target if fs and target else None,'target_cycles_max_span':max(spans)*target if spans and target else None,'physical_band_verified':None},'unknown_information':['sensor acquisition frequency','sensor bandwidth','anti-aliasing','sensor units/location','label trust','physical cycle'],'evidence':{'method':'read-only full dataframe audit','data_version':metadata['sha256'],'verification':'computed, physical assumptions unverified','time_policy':'original order; split at gaps, duplicates, reverse, missing, equipment; global median candidate requires regime review'},'created_at':datetime.now(timezone.utc).isoformat()}
    label_result=label_audit(df,roles,config,metadata)
    profile.update(data_structure=structure,label_audit=label_result,
        feature_columns=label_result['feature_columns'],excluded_features=label_result['excluded_features'],
        dataset_role=label_result['dataset_role'],label_column=label_result['target'])
    if structure['time_status']=='not_applicable':
        profile['sampling']={'status':'not_applicable','reason':'이 관측 단위에서는 시계열 샘플링을 적용하지 않음'}
        profile['timestamp']={'status':'not_applicable','reason':'행 순서와 실제 시간 간격은 별개'}
        profile['segment_summary']['total_valid_span_sec']=None
    elif not tc:
        profile['sampling']={'status':'unknown','reason':'시간축 미확인'}
    else: profile['sampling']['status']='computed' if fs is not None else 'unknown'
    if not structure['time_based']:
        for item in profile['columns']: item['longest_fixed_run_samples']=None
        profile['unknown_information']=['관측 단위·단위·라벨 의미 및 신뢰성','그룹·반복 측정 독립성','설명변수의 관측 시점 및 누수']
    return json.loads(safe_json(profile))
