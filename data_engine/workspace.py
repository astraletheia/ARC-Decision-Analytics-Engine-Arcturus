"""Immutable source identity and versioned working frames. No UI or implicit edits."""
import copy
import hashlib
import json
import math
from datetime import datetime, timezone
import pandas as pd
from data_engine.loader import read_csv


def now():
    return datetime.now(timezone.utc).isoformat()


def raw_frame(data):
    raw=data.get('raw')
    if raw is None:
        raise ValueError('원본 CSV를 다시 연결하세요.')
    if hashlib.sha256(raw).hexdigest()!=data['metadata']['sha256']:
        raise ValueError('원본 해시가 다릅니다. 새 Dataset으로 등록하세요.')
    return read_csv(raw,data['metadata']['encoding'],data['metadata']['separator'])[0]


def column_id(data,name):
    return hashlib.sha256((data['metadata']['sha256']+'\0'+str(name)).encode()).hexdigest()[:24]


def ensure_workspace(data):
    if 'working' not in data:
        frame=raw_frame(data)
        data['working']={'frame':frame.copy(deep=True),'row_ids':list(range(len(frame))),
            'source_indexes':[str(x) for x in frame.index],
            'column_ids':{c:column_id(data,c) for c in frame},'version':0}
        data.setdefault('operation_history',[])
        data.setdefault('undo_stack',[])
    return data['working']


def current_frame(data):
    if 'working' in data:
        return data['working']['frame'].copy(deep=True)
    return raw_frame(data)


def identity(data):
    work=data.get('working',{})
    return {'source_sha256':data['metadata']['sha256'],'data_version':work.get('version',0),
        'attribute_version':data.get('attribute_profile',{}).get('version',0)}


def invalidate(data,reason):
    for name in ['eda_state','decision_state','evidence_state']:
        data.setdefault(name,{}).update(status='stale',reason=reason,**identity(data))
    if data.get('profile'): data['profile']['result_status']='stale'
    if data.get('index_spec'): data['index_spec']['status']='stale'
    if data.get('evidence_registry'):
        from core.evidence import stale_evidence
        data['evidence_registry']=[
            stale_evidence(
                evidence,
                dataset_version=identity(data)['data_version'],
                attribute_profile_version=identity(data)['attribute_version'],
            )
            for evidence in data['evidence_registry']
        ]


def row_locations(data,positions,raw=False):
    work=data.get('working') if not raw else None
    frame=raw_frame(data) if raw else current_frame(data)
    row_ids=work['row_ids'] if work else list(range(len(frame)))
    indexes=work['source_indexes'] if work else [str(x) for x in frame.index]
    identifiers=[c for c,r in data['roles'].items() if c in frame and r in {'Identifier','Product ID','Equipment ID','Lot ID','Index'}]
    return [{'position':int(i),'source_row_id':data['metadata']['sha256']+':'+str(row_ids[i]),
        'source_record_number':int(row_ids[i])+1,'source_dataframe_index':indexes[i],
        'current_dataframe_index':str(frame.index[i]),
        'user_identifiers':{c:str(frame.iloc[i][c]) for c in identifiers}} for i in positions]


def encode_frame(frame):
    """JSON transport preserves null, nonfinite, dtype and values; never pickle/eval."""
    def encode(v):
        if v is pd.NA or v is pd.NaT or v is None: return {'kind':'missing'}
        if isinstance(v,float) and not math.isfinite(v): return {'kind':'float','value':str(v)}
        if isinstance(v,pd.Timestamp): return {'kind':'datetime','value':v.isoformat()}
        if hasattr(v,'item'): v=v.item()
        return {'kind':'value','value':v}
    return {'columns':list(frame.columns),'dtypes':[str(x) for x in frame.dtypes],
        'values':[[encode(v) for v in row] for row in frame.itertuples(index=False,name=None)]}


def decode_frame(payload):
    def decode(x):
        if x['kind']=='missing': return None
        if x['kind']=='float':
            if x['value'] not in {'inf','-inf','nan'}: raise ValueError('Invalid numeric encoding')
            return float(x['value'])
        if x['kind']=='datetime': return pd.Timestamp(x['value'])
        if x['kind']=='value': return x['value']
        raise ValueError('Invalid frame encoding')
    frame=pd.DataFrame([[decode(x) for x in row] for row in payload['values']],columns=payload['columns'])
    for c,dtype in zip(frame,payload['dtypes']):
        if dtype.startswith('datetime64'): frame[c]=pd.to_datetime(frame[c])
        elif dtype in {'object','str','string','bool','boolean','int64','int32','Int64','float64','float32','Float64'}:
            frame[c]=frame[c].astype(dtype)
        else: raise ValueError('Unsupported stored dtype: '+dtype)
    return frame


def pack_workspace(work):
    return {**{k:copy.deepcopy(v) for k,v in work.items() if k!='frame'},'frame':encode_frame(work['frame'])}


def unpack_workspace(work):
    return {**work,'frame':decode_frame(work['frame'])}


def frame_digest(frame):
    return hashlib.sha256(json.dumps(encode_frame(frame),sort_keys=True,allow_nan=False).encode()).hexdigest()
