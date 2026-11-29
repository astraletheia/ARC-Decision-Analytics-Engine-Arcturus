"""Explicit preview/approval transactions on working copies, with versioned undo."""
import copy
import uuid
import numpy as np
import pandas as pd
from data_engine.workspace import ensure_workspace,raw_frame,identity,invalidate,now,frame_digest
from data_engine.inspection import filter_mask

# Affine units expressed against a common physical base, no cross-quantity conversion.
UNITS={'K':('Temperature',1.,0.),'degC':('Temperature',1.,273.15),'°C':('Temperature',1.,273.15),
    'degF':('Temperature',5/9,255.3722222222222),'Pa':('Pressure',1.,0.),'kPa':('Pressure',1000.,0.),'MPa':('Pressure',1e6,0.),'bar':('Pressure',1e5,0.),
    'm':('Length',1.,0.),'mm':('Length',.001,0.),'m/s':('Velocity',1.,0.),'mm/s':('Velocity',.001,0.),
    'm/s²':('Acceleration',1.,0.),'m/s^2':('Acceleration',1.,0.),'g':('Acceleration',9.80665,0.),
    'A':('Current',1.,0.),'mA':('Current',.001,0.),'V':('Voltage',1.,0.),'mV':('Voltage',.001,0.),
    'N':('Force',1.,0.),'kN':('Force',1000.,0.),'Nm':('Torque',1.,0.),'N·m':('Torque',1.,0.),
    'W':('Power',1.,0.),'kW':('Power',1000.,0.),'J':('Energy',1.,0.),'kJ':('Energy',1000.,0.),
    's':('Time',1.,0.),'ms':('Time',.001,0.),'us':('Time',1e-6,0.),'ns':('Time',1e-9,0.),
    'kg':('Mass',1.,0.),'gram':('Mass',.001,0.),'rpm':('Rotational Speed',2*np.pi/60,0.),'rad/s':('Rotational Speed',1.,0.),
    'm3/s':('Flow Rate',1.,0.),'L/s':('Flow Rate',.001,0.),'L/min':('Flow Rate',1/60000,0.),
    '1':('Dimensionless',1.,0.),'%':('Dimensionless',.01,0.)}


def unit_conversion(series,source,target):
    if source not in UNITS or target not in UNITS or UNITS[source][0]!=UNITS[target][0]:
        raise ValueError('검증된 같은 물리량의 호환 단위만 변환할 수 있습니다.')
    _,scale,offset=UNITS[source];_,new_scale,new_offset=UNITS[target]
    return (pd.to_numeric(series,errors='raise')*scale+offset-new_offset)/new_scale


def summary(frame):
    return {'rows':len(frame),'columns':len(frame.columns),'missing_cells':int(frame.isna().sum().sum()),
        'duplicate_rows':int(frame.duplicated().sum()),'dtypes':{c:str(x) for c,x in frame.dtypes.items()},
        'numeric':{c:{'mean':float(s.mean()) if s.notna().any() else None,'median':float(s.median()) if s.notna().any() else None}
            for c in frame.select_dtypes('number') for s in [frame[c].replace([np.inf,-np.inf],np.nan)]}}


def preview(data,operation):
    work=ensure_workspace(data);frame=work['frame'].copy(deep=True);rows=list(work['row_ids']);indexes=list(work['source_indexes']);ids=dict(work['column_ids'])
    kind=operation['type'];cols=operation.get('columns',[]);params=operation.get('parameters',{});warnings=[]
    if any(c not in frame for c in cols): raise ValueError('존재하지 않는 대상 컬럼입니다.')
    mask=pd.Series(True,index=frame.index)
    if 'row_ids' in operation: mask &= pd.Series(rows,index=frame.index).isin(operation['row_ids'])
    if operation.get('conditions'): mask &= filter_mask(frame,operation['conditions'],operation.get('combine','AND'))
    target_rows=[rows[i] for i in np.flatnonzero(mask.to_numpy())]
    keep=pd.Series(True,index=frame.index)
    renamed={}
    if kind=='exclude_rows': keep=~mask
    elif kind=='exclude_columns': frame=frame.drop(columns=cols);ids={c:i for c,i in ids.items() if c in frame}
    elif kind=='rename_column':
        if len(cols)!=1: raise ValueError('이름 변경은 한 컬럼씩 적용하세요.')
        new=params.get('name','').strip()
        if not new or new in frame: raise ValueError('비어 있거나 중복된 컬럼명입니다.')
        renamed={cols[0]:new};frame=frame.rename(columns=renamed);ids[new]=ids.pop(cols[0])
    elif kind=='convert_dtype':
        dtype=params.get('dtype')
        if dtype not in {'Float64','Int64','string','boolean','datetime'}: raise ValueError('지원하지 않는 자료형입니다.')
        for c in cols:
            if dtype in {'Float64','Int64'}:
                converted=pd.to_numeric(frame[c],errors='coerce' if params.get('invalid_to_missing') else 'raise')
                frame[c]=converted.astype(dtype)
            elif dtype=='datetime': frame[c]=pd.to_datetime(frame[c],errors='coerce' if params.get('invalid_to_missing') else 'raise',format='mixed')
            else: frame[c]=frame[c].astype(dtype)
    elif kind=='drop_missing': keep=~frame[cols or list(frame)].isna().any(axis=1)
    elif kind=='fill_missing':
        method=params.get('method','value')
        if method not in {'value','mean','median'}: raise ValueError('Invalid missing value method')
        for c in cols:
            if method in {'mean','median'}:
                numeric=pd.to_numeric(frame[c],errors='raise').replace([np.inf,-np.inf],np.nan)
                value=getattr(numeric,method)()
                if pd.isna(value): raise ValueError('대체 통계를 계산할 유효 값이 없습니다.')
                frame[c]=numeric.astype(float).fillna(value)
            else:
                value=params.get('value')
                if pd.api.types.is_numeric_dtype(frame[c]): value=float(value)
                frame[c]=frame[c].fillna(value)
        warnings.append('평균·중앙값 등 통계 기반 변환은 탐색용 전체 데이터에 적합합니다. ML에서는 학습 분할에서만 적합하고 평가 자료에 적용해야 합니다.')
    elif kind=='drop_duplicates': keep=~frame.duplicated(subset=cols or None,keep='first')
    elif kind=='convert_unit':
        if len(cols)!=1: raise ValueError('단위 변환은 한 컬럼씩 적용하세요.')
        if data['roles'].get(cols[0])=='Timestamp':
            current_time_unit=data.get('audit_settings',{}).get('timestamp_unit')
            if current_time_unit in {'s','ms','us','ns'} and current_time_unit!=params['source_unit']: raise ValueError('현재 Timestamp 단위와 변환 시작 단위가 다릅니다.')
        if data.get('attribute_profile'):
            from core.attributes import effective
            current_unit=effective(data['attribute_profile'],ids[cols[0]],'unit')
            if current_unit is not None and current_unit!=params['source_unit']: raise ValueError('확인된 현재 단위와 변환 시작 단위가 다릅니다.')
        frame[cols[0]]=unit_conversion(frame[cols[0]],params['source_unit'],params['target_unit'])
        warnings.append('단위가 확인된 물리적 범위·규격·목표·관리 한계도 같은 변환으로 갱신합니다. 이 변환은 서로 다른 한계의 의미를 통합하지 않습니다.')
    elif kind=='set_value':
        for c in cols:
            value=params.get('value')
            if value is not None and pd.api.types.is_numeric_dtype(frame[c]): value=float(value)
            if value is None: frame[c]=frame[c].astype(object)
            frame.loc[mask,c]=value
    else: raise ValueError('지원하지 않는 전처리 작업입니다.')
    if kind in {'exclude_rows','drop_missing','drop_duplicates'}: target_rows=[rows[i] for i in np.flatnonzero((~keep).to_numpy())]
    elif kind=='fill_missing': target_rows=[rows[i] for i in np.flatnonzero(work['frame'][cols].isna().any(axis=1).to_numpy())]
    kept=np.flatnonzero(keep.to_numpy()).tolist()
    frame=frame.loc[keep].reset_index(drop=True);rows=[rows[i] for i in kept];indexes=[indexes[i] for i in kept]
    if frame.empty or not len(frame.columns): raise ValueError('모든 행 또는 컬럼을 없애는 작업은 적용할 수 없습니다.')
    if kind in {'exclude_rows','drop_missing','drop_duplicates'}:
        warnings.append('행 삭제는 관측 순서·시간 간격·연속 구간에 영향을 줍니다. 감사에서 원본 행 단절도 구간 경계로 재검사합니다. 보간은 수행하지 않습니다.')
    if frame.memory_usage(deep=True).sum()>512*1024**2: raise ValueError('작업 사본 메모리 제한 512 MB를 초과했습니다.')
    return {'operation':copy.deepcopy(operation),'base_identity':identity(data),'base_digest':frame_digest(work['frame']),
        'frame':frame,'row_ids':rows,'source_indexes':indexes,'column_ids':ids,'renamed':renamed,
        'target_rows':target_rows,'before':summary(work['frame']),'after':summary(frame),'warnings':warnings,
        'result_digest':frame_digest(frame),'created_at':now()}


def _snapshot(data):
    keys=['working','roles','role_confirmations','attribute_profile','semantic_settings','audit_settings','metadata']
    return {k:copy.deepcopy(data[k]) for k in keys if k in data}


def _record(data,kind,previous,before,after,parameters,reason,rows=None,columns=None):
    record={'operation_id':uuid.uuid4().hex,'operation_type':kind,'target_rows':rows or [],'target_columns':columns or [],
        'parameters':copy.deepcopy(parameters),'reason':reason,'timestamp':now(),'previous_version':previous,
        'current_version':data['working']['version'],'rows_before':before['rows'],'rows_after':after['rows'],
        'columns_before':before['columns'],'columns_after':after['columns'],'execution_status':'APPLIED',
        'before':before,'after':after}
    data.setdefault('operation_history',[]).append(record)
    return record


def commit(data,plan,approved=False,reason=''):
    if not approved: raise ValueError('사용자 승인이 필요합니다.')
    work=ensure_workspace(data)
    if identity(data)!=plan['base_identity'] or frame_digest(work['frame'])!=plan['base_digest']:
        raise ValueError('Preview 이후 데이터 또는 속성이 변경됐습니다. 다시 Preview하세요.')
    # Recompute from validated operation rather than trusting mutable preview results.
    checked=preview(data,plan['operation'])
    if checked['result_digest']!=plan['result_digest']: raise ValueError('Preview 결과가 변경됐습니다.')
    previous=work['version']
    if previous==0: data.setdefault('raw_workspace_state',_snapshot(data))
    data.setdefault('undo_stack',[]).append(_snapshot(data));data['undo_stack']=data['undo_stack'][-10:]
    op=checked['operation'];kind=op['type']
    data['working']={k:copy.deepcopy(checked[k]) for k in ['frame','row_ids','source_indexes','column_ids']}
    data['working']['version']=previous+1
    names=set(checked['frame'].columns);renamed=checked['renamed']
    data['roles']={renamed.get(c,c):r for c,r in data['roles'].items() if renamed.get(c,c) in names}
    data['role_confirmations']={renamed.get(c,c):v for c,v in data.get('role_confirmations',{}).items() if renamed.get(c,c) in names}
    for setting in ['audit_settings','semantic_settings']:
        values=data.get(setting,{})
        for key in ['timestamp_column','time_column','target_label']:
            if values.get(key):
                values[key]=renamed.get(values[key],values[key])
                if values[key] not in names: values[key]=None
        for key in ['auxiliary_labels','boundary_columns']:
            if key in values: values[key]=[renamed.get(c,c) for c in values[key] if renamed.get(c,c) in names]
    if data.get('attribute_profile'):
        from core.attributes import refresh_identity,record_attribute
        refresh_identity(data)
        if kind=='convert_unit':
            from core.attributes import effective
            cid=checked['column_ids'][op['columns'][0]]
            transformed={}
            for field in ['valid_min','valid_max','spec_lsl','spec_usl','target_value','control_lcl','control_ucl']:
                value=effective(data['attribute_profile'],cid,field)
                if value is not None: transformed[field]=float(unit_conversion(pd.Series([value]),op['parameters']['source_unit'],op['parameters']['target_unit']).iloc[0])
            # Batch the linked bounds to avoid validating a half-converted interval.
            from core.attributes import claim
            attrs=data['attribute_profile']['column_attributes'][cid]['attributes']
            for field,value in transformed.items():
                attrs[field]['claims'].append(claim(value,'COMPUTED','ARC unit conversion',description='[RESOLVED] converted with working data'))
                attrs[field]['selected']=len(attrs[field]['claims'])-1
            record_attribute(data,cid,'unit',op['parameters']['target_unit'],
                'COMPUTED','ARC unit conversion',reason=reason,resolve=True)
            name=op['columns'][0];target_unit=op['parameters']['target_unit']
            if data['roles'].get(name)=='Timestamp' and target_unit in {'s','ms','us','ns'}:
                data.setdefault('audit_settings',{})['timestamp_unit']=target_unit
                record_attribute(data,cid,'timestamp_unit',target_unit,'COMPUTED','ARC unit conversion',reason=reason,resolve=True)
    if kind=='convert_unit' and data['roles'].get(op['columns'][0])=='Timestamp' and op['parameters']['target_unit'] in {'s','ms','us','ns'}:
        data.setdefault('audit_settings',{})['timestamp_unit']=op['parameters']['target_unit']
    invalidate(data,'Working data changed')
    return _record(data,kind,previous,checked['before'],checked['after'],
        {**op.get('parameters',{}),'conditions':copy.deepcopy(op.get('conditions',[])),'combine':op.get('combine','AND')},reason,checked['target_rows'],op.get('columns',[]))


def undo(data,approved=False):
    if not approved: raise ValueError('Undo 승인이 필요합니다.')
    if not data.get('undo_stack'): raise ValueError('되돌릴 작업이 없습니다.')
    attribute_revision=data.get('attribute_profile',{}).get('version',0)
    previous=data['working']['version'];before=summary(data['working']['frame']);prior=data['undo_stack'].pop()
    for key in ['working','roles','role_confirmations','attribute_profile','semantic_settings','audit_settings','metadata']:
        if key in prior: data[key]=prior[key]
        else: data.pop(key,None)
    data['working']['version']=previous+1
    if data.get('attribute_profile'):
        from core.attributes import refresh_identity
        data['attribute_profile']['version']=max(attribute_revision,data['attribute_profile']['version'])+1
        data['attribute_profile']['updated_at']=now()
        refresh_identity(data)
    invalidate(data,'Undo changed data')
    return _record(data,'undo',previous,before,summary(data['working']['frame']),{},'사용자 승인 Undo')


def restore_raw(data,approved=False):
    if not approved: raise ValueError('원본 복원 승인이 필요합니다.')
    work=ensure_workspace(data);frame=raw_frame(data);previous=work['version'];before=summary(work['frame'])
    from data_engine.workspace import column_id
    from data_engine.audit import infer_roles
    data.setdefault('undo_stack',[]).append(_snapshot(data));data['undo_stack']=data['undo_stack'][-10:]
    data['working']={'frame':frame.copy(),'row_ids':list(range(len(frame))),'source_indexes':[str(x) for x in frame.index],
        'column_ids':{c:column_id(data,c) for c in frame},'version':previous+1}
    attribute_revision=data.get('attribute_profile',{}).get('version',0)
    baseline=data.get('raw_workspace_state',{})
    old=baseline.get('roles',data['roles']);inferred=infer_roles(frame);data['roles']={c:old.get(c,inferred[c]) for c in frame}
    if baseline.get('attribute_profile'): data['attribute_profile']=copy.deepcopy(baseline['attribute_profile'])
    data['role_confirmations']={c:v for c,v in data.get('role_confirmations',{}).items() if c in frame}
    for key in ['audit_settings','semantic_settings']:
        if key in baseline: data[key]=copy.deepcopy(baseline[key])
        else: data.pop(key,None)
    if data.get('attribute_profile'):
        from core.attributes import refresh_identity
        data['attribute_profile']['version']=max(attribute_revision,data['attribute_profile']['version'])+1
        data['attribute_profile']['updated_at']=now()
        refresh_identity(data)
    invalidate(data,'Raw restored')
    return _record(data,'restore_raw',previous,before,summary(frame),{},'원본 사본 복원')
