"""Actual AI4I + KAMP acceptance for inspection, attributes and working-data lifecycle."""
import copy
import hashlib
import json
from pathlib import Path
import numpy as np
from core.registry_loader import ROOT,version
from core.serialization import safe_json
from core.attributes import ensure_profile,record_attribute,effective,export_profile,preview_import
from data_engine.automatic_audit import register_and_audit,ensure_audit
from data_engine.workspace import ensure_workspace,current_frame,frame_digest
from data_engine.inspection import view
from data_engine.preprocessing import preview,commit,undo


def run():
    baseline=json.loads((ROOT/'legacy/alt_history/docs/KAMP_VALIDATION.json').read_text(encoding='utf-8'))
    prior=json.loads((ROOT/'docs/validation/v0.0.1-baseline.json').read_text(encoding='utf-8'))
    expected_sha={x['file']:x['source_sha256'] for x in prior['actual_csv_cases']}
    paths=[next(ROOT.parent.glob('보유데이터셋/**/ai4i2020.csv'))]+[ROOT.parent/'제조데이터분석/data'/x['source_file'] for x in baseline]
    results=[]
    for path in paths:
        raw=path.read_bytes();source_sha=hashlib.sha256(raw).hexdigest()
        assert source_sha==expected_sha[path.name],path.name+' source differs from previous audit'
        datasets={};did,_=register_and_audit(datasets,path.name,raw,'inspection_acceptance','explore');data=datasets[did]
        ensure_workspace(data);attrs=ensure_profile(data,did);ensure_audit(data,'inspection_acceptance',did)
        frame=current_frame(data);before=frame_digest(frame);p=data['profile']
        check={'file':path.name,'source_sha256':source_sha,'rows':len(frame),'columns':len(frame.columns)}
        if path.name=='ai4i2020.csv':
            assert frame.shape==(10000,14)
            assert sum(x['missing_count'] for x in p['columns'])==0 and p['duplicate_rows']==0
            assert frame['Machine failure'].value_counts().to_dict()=={0:9661,1:339}
            positives={'TWF':46,'HDF':115,'PWF':95,'OSF':98,'RNF':19}
            assert {c:int(frame[c].eq(1).sum()) for c in positives}==positives
            lab=p['label_audit'];d=lab['disagreement']
            assert (d['count'],d['target_one_without_auxiliary'],d['auxiliary_one_without_target'],lab['multi_label_rows'])==(27,9,18,24)
            assert p['descriptive']['Rotational speed [rpm]']['extreme_iqr_candidates']==418
            assert p['descriptive']['Torque [Nm]']['extreme_iqr_candidates']==69
            assert len(p['feature_columns'])==6 and len(p['excluded_features'])==8
            assert p['stored_sampling_hz'] is None
            assert not any(x['column'] in positives and x['kind']=='Near-constant Candidate' for x in p['checks'])
            queried=view(frame,[{'column':'Machine failure','operator':'in','value':['1']}],sort='Torque [Nm]',ascending=False)
            assert len(queried)==339
            check.update(label_disagreement=27,target_one_without_aux=9,aux_one_without_target=18,multi_label_rows=24,
                iqr_speed=418,iqr_torque=69,feature_candidates=6,excluded_features=8,failed_label_view_rows=339)
        else:
            old=next(x for x in baseline if x['source_file']==path.name)
            for field in ['row_count','segment_count','stored_sampling_hz','max_segment_samples','max_segment_span_sec']:
                assert p[field] is None if old[field] is None else np.isclose(p[field],old[field]),(path.name,field)
            for column in frame:
                quantity='Vibration' if 'Vibration' in column else 'Current' if 'Current' in column else None
                if quantity:
                    cid=data['working']['column_ids'][column]
                    record_attribute(data,cid,'physical_quantity',quantity,'USER_CONFIRMED','Acceptance-test supplied mapping',resolve=True)
                    assert effective(data['attribute_profile'],cid,'physical_quantity')==quantity
                    assert effective(data['attribute_profile'],cid,'sensor_model') is None
                    assert effective(data['attribute_profile'],cid,'sensor_acquisition_hz') is None
            check.update(stored_sampling_hz=p['stored_sampling_hz'],segments=p['segment_count'])
        assert frame_digest(current_frame(data))==before
        profile_text=safe_json(export_profile(data,did));assert not preview_import(profile_text,data,did)['changes']
        # All changes are explicit test approvals on ephemeral working copies.
        commit(data,preview(data,{'type':'exclude_rows','row_ids':[1]}),True,'acceptance test working copy only')
        ensure_audit(data,'inspection_acceptance',did)
        assert data['profile']['row_count']==len(frame)-1
        if p['stored_sampling_hz'] is not None:
            assert any(x['start_row']==1 for x in data['profile']['segments'])
        assert data['eda_state']['status']=='stale' and data['decision_state']['status']=='stale'
        undo(data,True);ensure_audit(data,'inspection_acceptance',did)
        assert frame_digest(current_frame(data))==before
        assert data['raw']==raw and hashlib.sha256(path.read_bytes()).hexdigest()==source_sha
        check.update(profile_roundtrip=True,working_delete_reaudited=True,undo_exact=True,raw_unchanged=True,status='PASS')
        results.append(check)
    summary={'app_version':version(),'phase':'Data Inspection & Attribute Management','actual_cases':results,
        'external_ai_calls':0,'knowledge_registry_modified':False,'performance_kpi_measured':False}
    (ROOT/'docs/validation/inspection-real-data.json').write_text(safe_json(summary),encoding='utf-8')
    print(safe_json(summary))


if __name__=='__main__': run()
