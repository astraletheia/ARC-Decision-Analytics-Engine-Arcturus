"""Acceptance on supplied AI4I and existing KAMP files using the automatic path."""
import hashlib
import json
from pathlib import Path
import numpy as np
from data_engine.automatic_audit import register_and_audit,ensure_audit
from core.registry_loader import ROOT,version
from core.serialization import safe_json
from app.reports import markdown

def run():
    inputs=[next(ROOT.parent.glob('보유데이터셋/**/ai4i2020.csv'))]
    reference=json.loads((ROOT/'legacy/alt_history/docs/KAMP_VALIDATION.json').read_text(encoding='utf-8'))
    inputs += [ROOT.parent/'제조데이터분석/data'/r['source_file'] for r in reference]
    baseline={r['source_file']:r for r in reference};results=[]
    output=ROOT/'projects/validation'/('v'+version());output.mkdir(parents=True,exist_ok=True)
    for source in inputs:
        raw=source.read_bytes();original_hash=hashlib.sha256(raw).hexdigest();datasets={}
        did,_=register_and_audit(datasets,source.name,raw,'automatic_validation','detect')
        data=datasets[did];profile=data['profile'];state=data['audit_state']
        assert state['run_count']==1 and profile['row_count']>0
        stamp=profile['created_at']
        for _ in range(4): assert not ensure_audit(data,'automatic_validation',did,'detect')
        assert state['run_count']==1 and profile['created_at']==stamp
        if source.name=='ai4i2020.csv':
            assert profile['row_count']==10000 and profile['column_count']==14
            assert profile['stored_sampling_hz'] is None and profile['segment_count'] is None
            assert profile['label_audit']['disagreement']['count']==27
            assert len(profile['feature_columns'])==6
            data['semantic_settings']={'normal_label_values':['0'],'abnormal_label_values':['1'],'label_meanings_confirmed':True,'label_trusted':True}
            assert ensure_audit(data,'automatic_validation',did,'detect')
            assert state['last_mode']=='semantic_update' and data['profile']['dataset_role']['effective_value']=='Mixed'
            (output/'ai4i_audit.md').write_text(markdown(data['profile']),encoding='utf-8')
            (output/'ai4i_profile.json').write_text(safe_json(data['profile']),encoding='utf-8')
        else:
            old=baseline[source.name]
            for k in ['row_count','segment_count','stored_sampling_hz','max_segment_samples','max_segment_span_sec']:
                assert profile[k] is None if old[k] is None else np.isclose(profile[k],old[k]),(source.name,k)
        assert hashlib.sha256(source.read_bytes()).hexdigest()==original_hash
        results.append({'file':source.name,'source_sha256':original_hash,'rows':profile['row_count'],
            'segments':profile['segment_count'],'stored_fs':profile['stored_sampling_hz'],
            'initial_run_count':1,'reused_without_recalculation':True,'final_mode':state['last_mode'],
            'initial_full_audit_seconds':profile['automatic_audit']['duration_seconds'],'status':'PASS'})
    summary={'app_version':version(),'actual_csv_cases':results,'raw_files_unchanged':True,'external_ai_calls':0}
    (ROOT/'docs/validation'/('v'+version()+'-baseline.json')).write_text(safe_json(summary),encoding='utf-8')
    print(safe_json(summary))

if __name__=='__main__': run()
