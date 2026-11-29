"""Actual supplied CSV acceptance. No data changes or legacy KAMP script execution."""
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path
import numpy as np
from data_engine.audit import read_csv,infer_roles,audit,safe_json
from app.reports import markdown
from core.audit_bridge import conditions
from core.registry_loader import ROOT,version

def run():
    path=next(ROOT.parent.glob('보유데이터셋/**/ai4i2020.csv'))
    raw=path.read_bytes();digest=hashlib.sha256(raw).hexdigest()
    df,meta=read_csv(raw);meta.update(filename=path.name,role='Unknown',role_source='unknown')
    roles=infer_roles(df)
    p=audit(df,meta,roles,{'timestamp_column':None,'project_goal':'detect'},'AI4I_validation','ai4i2020')
    assert p['row_count']==10000 and p['column_count']==14
    assert roles['UDI']=='Identifier' and roles['Product ID']=='Product ID'
    assert roles['Machine failure']=='Target Label'
    assert all(roles[c]=='Auxiliary Label' for c in ['TWF','HDF','PWF','OSF','RNF'])
    assert len(p['feature_columns'])==6 and len(p['signal_columns'])==5
    assert p['label_audit']['distributions'][0]['counts']=={'0':9661,'1':339}
    assert p['stored_sampling_hz'] is None and p['segment_count'] is None
    assert conditions(p)['time_series']=='NO'
    assert p['dataset_role']['effective_value']=='Unknown'
    confirmed={'timestamp_column':None,'project_goal':'detect','target_label':'Machine failure',
        'normal_label_values':['0'],'abnormal_label_values':['1'],'label_meanings_confirmed':True,'label_trusted':True}
    trusted=audit(df,meta,roles,confirmed,'AI4I_validation','ai4i2020')
    assert trusted['dataset_role']['effective_value']=='Mixed'
    assert conditions(trusted)['normal_rows']==9661 and conditions(trusted)['abnormal_rows']==339
    output=ROOT/'projects/validation/v2.2.3';output.mkdir(parents=True,exist_ok=True)
    (output/'ai4i_profile.json').write_text(safe_json(p),encoding='utf-8')
    (output/'ai4i_audit.md').write_text(markdown(p),encoding='utf-8')
    bridge=output/'ai4i_bridge.json';bridge.write_text(safe_json({'profile':p,'conditions':conditions(p)}),encoding='utf-8')
    result=subprocess.run(['node','tests/bridge.cjs',str(bridge)],cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
    assert result.returncode==0,result.stderr
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    summary={'app_version':version(),'source_sha256':digest,'row_count':p['row_count'],'columns':p['column_count'],'roles':roles,
        'feature_columns':p['feature_columns'],'signal_columns':p['signal_columns'],'label_distribution':p['label_distributions'],
        'multi_label_rows':p['label_audit']['multi_label_rows'],'label_disagreement':p['label_audit']['disagreement'],
        'unconfirmed_role':p['dataset_role'],'confirmed_role':trusted['dataset_role'],'decision_bridge':'PASS',
        'note':'AI4I is a synthetic industry-like benchmark; KAMP is checked separately. Original audit.md not found; baseline reproduced with V2.2.2.'}
    reference=json.loads((ROOT/'docs/KAMP_VALIDATION.json').read_text(encoding='utf-8'))
    kamp=[]
    for old in reference:
        source=ROOT.parent/'제조데이터분석/data'/old['source_file'];b=source.read_bytes();frame,m=read_csv(b)
        m['filename']=source.name
        q=audit(frame,m,infer_roles(frame),{'timestamp_column':'TimeStamp' if 'TimeStamp' in frame else None,'gap_multiplier':1.5,'jitter_ratio':.05},'KAMP',source.stem)
        assert q['source_sha256']==old['source_sha256']
        for key in ['row_count','segment_count','median_segment_samples','max_segment_samples','max_segment_span_sec','stored_sampling_hz']:
            if old[key] is None: assert q[key] is None,(source.name,key)
            else: assert np.isclose(q[key],old[key]),(source.name,key,q[key],old[key])
        kamp.append({'file':source.name,'row_count':q['row_count'],'segments':q['segment_count'],'stored_fs':q['stored_sampling_hz'],'status':'PASS'})
    summary['kamp_regression']=kamp
    (ROOT/'docs/VALIDATION_V2.2.3.json').write_text(safe_json(summary),encoding='utf-8')
    print(safe_json({k:v for k,v in summary.items() if k not in ['roles','label_disagreement','label_distribution']}))
    print('AI4I label mismatch:',p['label_audit']['disagreement']['count'],'multi-label rows:',p['label_audit']['multi_label_rows'])

if __name__=='__main__': run()
