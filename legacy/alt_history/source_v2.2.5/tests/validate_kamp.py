"""Read actual KAMP files only; never execute legacy KAMP scripts."""
import hashlib
import json
from pathlib import Path
from data_engine.audit import read_csv,infer_roles,audit,safe_json
from core.registry_loader import ROOT
results=[]
for name in ['press_data_normal.csv','outlier_data.csv','preprocessed_data.csv','10_04_manifest_all.csv']:
    path=ROOT.parent/'제조데이터분석'/'data'/name
    if not path.exists(): results.append({'file':name,'status':'NOT FOUND'});continue
    raw=path.read_bytes();df,metadata=read_csv(raw);metadata['filename']=name
    roles=infer_roles(df)
    config={'gap_multiplier':1.5,'jitter_ratio':.05,'timestamp_column':'TimeStamp' if 'TimeStamp' in df else None,'timestamp_unit':'unknown'}
    p=audit(df,metadata,roles,config,'KAMP',path.stem)
    results.append({k:p[k] for k in ['source_file','source_sha256','row_count','segment_count','stored_sampling_hz','median_segment_samples','max_segment_samples','max_segment_span_sec','analysis_limits','duplicate_rows','label_distributions']})
    if name=='preprocessed_data.csv': results[-1]['existing_segment_comparison']=p['existing_segment_comparison']
(ROOT/'docs/KAMP_VALIDATION.json').write_text(safe_json(results),encoding='utf-8')
for r in results: print(json.dumps({k:v for k,v in r.items() if k not in ['existing_segment_comparison','label_distributions']},ensure_ascii=True))
