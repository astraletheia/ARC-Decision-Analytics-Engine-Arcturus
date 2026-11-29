import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pandas as pd
from data_engine.automatic_audit import register_and_audit,ensure_audit
from data_engine.workspace import ensure_workspace,current_frame,row_locations,frame_digest,encode_frame,decode_frame,identity
from data_engine.inspection import view,findings
from data_engine.preprocessing import preview,commit,undo,restore_raw,unit_conversion
from core.attributes import (ensure_profile,export_profile,preview_import,apply_import,record_attribute,
    undo_attribute,selected,effective,analysis_contract,prompt_for,validate_profile)
from core.project_manager import save_project,load_project


RAW=b'id,time,signal,category,target,fault\n1,0,1,A,0,0\n2,0.1,,B,0,0\n3,0.2,3,A,1,0\n4,0.3,4,B,0,1\n5,0.4,5,A,1,1\n'


def fixture(raw=RAW):
    datasets={};did,_=register_and_audit(datasets,'fixture.csv',raw,'P','explore');data=datasets[did]
    ensure_workspace(data);ensure_profile(data,did)
    return data,did


def incoming(data,did,name,key,value,status='AI_CANDIDATE'):
    p=export_profile(data,did,blank=True);cid=data['working']['column_ids'][name]
    p['column_attributes'][cid]['attributes'][key]['claims'][0].update(value=value,verification_status=status,
        information_source='document.pdf',evidence='quoted reference')
    return p


class Inspection(unittest.TestCase):
    def test_view_and_or_sort_search_are_read_only(self):
        data,did=fixture();frame=current_frame(data);before=frame_digest(frame);raw=data['raw']
        a={'column':'signal','operator':'between','value':[3,5]};b={'column':'category','operator':'in','value':['B']}
        self.assertEqual(list(view(frame,[a,b]).index),[3])
        self.assertEqual(list(view(frame,[a,b],'OR',sort='id',ascending=False).index),[4,3,2,1])
        self.assertEqual(len(view(frame,search='[literal]')),0)
        self.assertEqual(frame_digest(current_frame(data)),before);self.assertEqual(data['raw'],raw)
    def test_stable_positions_after_sort_filter_delete(self):
        data,did=fixture();source=row_locations(data,[2])[0]
        commit(data,preview(data,{'type':'exclude_rows','row_ids':[1]}),True)
        located=row_locations(data,[1])[0]
        self.assertEqual(located['source_record_number'],3);self.assertEqual(located['source_row_id'],source['source_row_id'])
        self.assertEqual(located['source_dataframe_index'],'2');self.assertEqual(located['current_dataframe_index'],'1')
        self.assertEqual(located['user_identifiers']['id'],'3')
    def test_synthetic_quality_findings_and_unknown(self):
        frame=pd.DataFrame({'signal':[1,1,np.inf,None,'bad',100],'constant':[4]*6,'near':[0]*5+[1],
            'fault':[0]*5+[1],'time':['2024-01-01','2024-01-03','bad','2024-01-02','2024-01-02',None]})
        roles={'signal':'Numeric Signal','constant':'Numeric Signal','near':'Continuous Feature','fault':'Auxiliary Label','time':'Timestamp'}
        result=findings(frame,roles,{},.8);by={(x['kind'],x['column']):x for x in result}
        self.assertEqual(by['Missing Values','signal']['count'],1)
        self.assertEqual(by['Infinite Values','signal']['count'],1)
        self.assertEqual(by['Numeric Conversion Failure','signal']['count'],1)
        self.assertEqual(by['Constant Column','constant']['count'],6)
        self.assertEqual(by['Near-constant Candidate','near']['count'],5)
        self.assertNotIn(('Near-constant Candidate','fault'),by)
    def test_all_unknown_allows_audit_and_descriptive_view(self):
        data,did=fixture();data['roles']={c:'Unknown' for c in data['roles']}
        ensure_audit(data,'P',did)
        self.assertEqual(data['profile']['row_count'],5)
        self.assertEqual(data['profile']['feature_sets']['feature_candidates'],[])
        self.assertEqual(data['profile']['feature_sets']['descriptive_analysis_columns'],list(current_frame(data)))
        self.assertIn('signal',data['profile']['descriptive_all_numeric'])
    def test_datetime_reversal_repetition_and_parsing_locations(self):
        data,did=fixture(b'time,signal,equipment_id\n2024-01-01,1,A\nbad,2,A\n2024-01-03,3,B\n2024-01-02,4,B\n2024-01-02,5,B\n')
        ensure_audit(data,'P',did)
        checks={x['kind']:x for x in data['profile']['checks'] if x['kind'].startswith('Timestamp')}
        self.assertEqual(checks['Timestamp Parsing']['positions'],[1])
        self.assertEqual(checks['Timestamp Reversal']['positions'],[3])
        self.assertEqual(checks['Timestamp Repetition']['positions'],[3,4])
    def test_group_and_ignore_never_become_model_features(self):
        data,did=fixture();data['roles'].update(category='Group',signal='Discrete Feature',id='Ignore')
        ensure_audit(data,'P',did)
        self.assertEqual(data['profile']['feature_sets']['feature_candidates'],['signal'])
        self.assertIn('category',data['profile']['feature_sets']['excluded_features'])


class Preparation(unittest.TestCase):
    def test_preview_and_approval_preserve_raw(self):
        data,did=fixture();before=frame_digest(current_frame(data));sha=hashlib.sha256(data['raw']).hexdigest()
        plan=preview(data,{'type':'fill_missing','columns':['signal'],'parameters':{'method':'median'}})
        self.assertEqual(frame_digest(current_frame(data)),before)
        with self.assertRaises(ValueError): commit(data,plan)
        commit(data,plan,True,'missing value review');self.assertEqual(data['working']['version'],1)
        self.assertEqual(hashlib.sha256(data['raw']).hexdigest(),sha)
        self.assertEqual(current_frame(data)['signal'].isna().sum(),0)
        self.assertEqual(data['eda_state']['status'],'stale')
        ensure_audit(data,'P',did);self.assertEqual(sum(x['missing_count'] for x in data['profile']['columns']),0)
    def test_stale_preview_is_rejected(self):
        data,did=fixture();plan=preview(data,{'type':'drop_missing','columns':['signal']})
        record_attribute(data,'dataset','industry','Metal',resolve=True)
        with self.assertRaises(ValueError): commit(data,plan,True)
    def test_undo_is_monotonic_and_exact(self):
        data,did=fixture();before=frame_digest(current_frame(data))
        commit(data,preview(data,{'type':'exclude_columns','columns':['signal']}),True)
        undo(data,True)
        self.assertEqual(frame_digest(current_frame(data)),before);self.assertEqual(data['working']['version'],2)
        self.assertEqual([x['operation_type'] for x in data['operation_history']],['exclude_columns','undo'])
    def test_restore_original(self):
        data,did=fixture();before=frame_digest(current_frame(data))
        commit(data,preview(data,{'type':'rename_column','columns':['signal'],'parameters':{'name':'renamed'}}),True)
        restore_raw(data,True);self.assertEqual(frame_digest(current_frame(data)),before)
        self.assertIn('signal',data['roles']);self.assertNotIn('renamed',data['roles'])
    def test_column_rename_preserves_attribute_id(self):
        data,did=fixture();cid=data['working']['column_ids']['signal']
        record_attribute(data,cid,'physical_quantity','Torque',resolve=True)
        commit(data,preview(data,{'type':'rename_column','columns':['signal'],'parameters':{'name':'torque'}}),True)
        self.assertEqual(data['working']['column_ids']['torque'],cid)
        self.assertEqual(effective(data['attribute_profile'],cid,'physical_quantity'),'Torque')
    def test_conditional_row_exclusion(self):
        data,did=fixture();condition={'column':'category','operator':'equals','value':'A'}
        commit(data,preview(data,{'type':'exclude_rows','conditions':[condition]}),True)
        self.assertEqual(data['working']['row_ids'],[1,3])
    def test_duplicate_removal_is_explicit(self):
        data,did=fixture(b'x,y\n1,a\n1,a\n2,b\n')
        plan=preview(data,{'type':'drop_duplicates'});self.assertEqual(plan['before']['rows'],3)
        self.assertEqual(plan['after']['rows'],2);commit(data,plan,True)
        self.assertEqual(data['working']['row_ids'],[0,2])
    def test_dtype_and_explicit_invalid_to_missing(self):
        data,did=fixture(b'signal\n12\nbad\n14\n')
        with self.assertRaises(ValueError): preview(data,{'type':'convert_dtype','columns':['signal'],'parameters':{'dtype':'Float64'}})
        plan=preview(data,{'type':'convert_dtype','columns':['signal'],'parameters':{'dtype':'Float64','invalid_to_missing':True}})
        self.assertEqual(plan['after']['missing_cells'],1)
    def test_unit_compatibility(self):
        result=unit_conversion(pd.Series([0.,100.]),'degC','K');np.testing.assert_allclose(result,[273.15,373.15])
        with self.assertRaises(ValueError): unit_conversion(pd.Series([1]),'A','K')
    def test_unit_conversion_preserves_distinct_bound_semantics(self):
        data,did=fixture();cid=data['working']['column_ids']['signal']
        for key,value in [('physical_quantity','Temperature'),('unit','degC'),('valid_min',-10.),('valid_max',100.),('spec_lsl',0.),('spec_usl',80.),('control_lcl',10.),('control_ucl',70.)]:
            record_attribute(data,cid,key,value,resolve=True)
        commit(data,preview(data,{'type':'convert_unit','columns':['signal'],'parameters':{'source_unit':'degC','target_unit':'K'}}),True)
        self.assertAlmostEqual(effective(data['attribute_profile'],cid,'spec_lsl'),273.15)
        self.assertAlmostEqual(effective(data['attribute_profile'],cid,'control_lcl'),283.15)
        self.assertAlmostEqual(effective(data['attribute_profile'],cid,'valid_min'),263.15)
        self.assertEqual(effective(data['attribute_profile'],cid,'unit'),'K')
        undo(data,True);self.assertEqual(effective(data['attribute_profile'],cid,'unit'),'degC')
    def test_timestamp_unit_conversion_updates_audit_unit(self):
        data,did=fixture();data['audit_settings']={'timestamp_unit':'s'};ensure_audit(data,'P',did)
        before=data['profile']['stored_sampling_hz']
        commit(data,preview(data,{'type':'convert_unit','columns':['time'],'parameters':{'source_unit':'s','target_unit':'ms'}}),True)
        ensure_audit(data,'P',did)
        self.assertAlmostEqual(data['profile']['stored_sampling_hz'],before)
        self.assertEqual(data['audit_settings']['timestamp_unit'],'ms')
    def test_set_value_targets_only_selected_source_rows(self):
        data,did=fixture();commit(data,preview(data,{'type':'set_value','columns':['signal'],'row_ids':[2],'parameters':{'value':30}}),True)
        self.assertEqual(current_frame(data)['signal'].iloc[2],30);self.assertEqual(current_frame(data)['signal'].iloc[0],1)
    def test_deleting_time_sample_creates_segment_boundary(self):
        data,did=fixture();data['audit_settings']={'timestamp_unit':'s','gap_seconds':10}
        ensure_audit(data,'P',did);self.assertEqual(data['profile']['segment_count'],1)
        commit(data,preview(data,{'type':'exclude_rows','row_ids':[2]}),True)
        ensure_audit(data,'P',did)
        self.assertEqual(data['profile']['segment_count'],2)
        self.assertEqual(data['profile']['column_count'],6)
        self.assertEqual(data['profile']['segments'][1]['start_row'],2)
    def test_frame_transport_preserves_nonfinite_and_nullable_types(self):
        frame=pd.DataFrame({'a':pd.Series([1,None],dtype='Int64'),'b':[np.inf,-np.inf],'c':['x',None]})
        payload=json.loads(json.dumps(encode_frame(frame),allow_nan=False))
        pd.testing.assert_frame_equal(frame,decode_frame(payload))


class Attributes(unittest.TestCase):
    def test_export_roundtrip_is_identity_bound(self):
        data,did=fixture();text=json.dumps(export_profile(data,did))
        plan=preview_import(text,data,did);self.assertEqual(plan['changes'],[])
        apply_import(data,did,plan,True)
        other,other_id=fixture()
        with self.assertRaises(ValueError): preview_import(text,other,other_id)
    def test_wrong_schema_columns_and_duplicates_are_rejected(self):
        data,did=fixture();p=export_profile(data,did)
        for mutate in [lambda x:x.update(schema_version='99'),lambda x:x['column_attributes'].pop(next(iter(x['column_attributes']))),
            lambda x:x['identity'].update(source_sha256='0'*64)]:
            q=copy.deepcopy(p);mutate(q)
            with self.assertRaises(ValueError): preview_import(json.dumps(q),data,did)
        with self.assertRaises(ValueError): preview_import('{"schema_version":"1.0","schema_version":"1.0"}',data,did)
    def test_imported_trust_is_downgraded_and_manual_value_protected(self):
        data,did=fixture();cid=data['working']['column_ids']['signal']
        record_attribute(data,cid,'physical_quantity','Torque',resolve=True)
        p=incoming(data,did,'signal','physical_quantity','Temperature','DOCUMENT_VERIFIED')
        plan=preview_import(json.dumps(p),data,did)
        self.assertEqual(plan['changes'][0]['status'],'CONFLICT')
        apply_import(data,did,plan,True)
        rec=data['attribute_profile']['column_attributes'][cid]['attributes']['physical_quantity']
        self.assertEqual(selected(rec)['value'],'Torque');self.assertEqual(rec['claims'][-1]['verification_status'],'AI_CANDIDATE')
        self.assertIsNone(effective(data['attribute_profile'],cid,'physical_quantity'))
        record_attribute(data,cid,'physical_quantity','Torque',resolve=True)
        self.assertEqual(effective(data['attribute_profile'],cid,'physical_quantity'),'Torque')
    def test_document_verified_requires_actual_review(self):
        data,did=fixture()
        with self.assertRaises(ValueError): record_attribute(data,'dataset','industry','Metal','DOCUMENT_VERIFIED',evidence='paper')
    def test_attribute_undo_and_unknown_reset(self):
        data,did=fixture();cid=data['working']['column_ids']['signal'];old=data['roles']['signal']
        record_attribute(data,cid,'column_role',None,'UNKNOWN',resolve=True)
        self.assertEqual(data['roles']['signal'],'Unknown')
        version=data['attribute_profile']['version'];undo_attribute(data,True)
        self.assertEqual(data['roles']['signal'],old);self.assertGreater(data['attribute_profile']['version'],version)
    def test_sensor_acquisition_does_not_follow_stored_frequency(self):
        data,did=fixture();data['audit_settings']={'timestamp_unit':'s'};ensure_audit(data,'P',did);ensure_profile(data,did)
        cid=data['working']['column_ids']['time']
        self.assertAlmostEqual(effective(data['attribute_profile'],cid,'stored_sampling_hz'),10)
        self.assertIsNone(effective(data['attribute_profile'],cid,'sensor_acquisition_hz'))
    def test_conflict_blocks_fact_propagation_to_decision_conditions(self):
        from core.audit_bridge import conditions
        data,did=fixture();cid=data['working']['column_ids']['signal']
        record_attribute(data,cid,'sensor_acquisition_hz',1000.,resolve=True)
        ensure_audit(data,'P',did)
        self.assertEqual(conditions(data['profile'])['sensor_fs'],1000.)
        spec=incoming(data,did,'signal','sensor_acquisition_hz',2000.)
        apply_import(data,did,preview_import(json.dumps(spec),data,did),True)
        with self.assertRaises(ValueError): conditions(data['profile'])
        ensure_audit(data,'P',did);self.assertIsNone(conditions(data['profile'])['sensor_fs'])
    def test_reviewed_dataset_structure_and_goal_feed_audit(self):
        data,did=fixture();record_attribute(data,'dataset','data_structure','Tabular',resolve=True)
        record_attribute(data,'dataset','analysis_goal','Diagnosis',resolve=True)
        ensure_audit(data,'P',did)
        self.assertEqual(data['profile']['data_structure']['kind'],'tabular')
        self.assertEqual(data['profile']['audit_config']['project_goal'],'diagnose')
    def test_clearing_label_meanings_withdraws_trust(self):
        data,did=fixture();cid=data['working']['column_ids']['target']
        record_attribute(data,data['working']['column_ids']['fault'],'column_role','Auxiliary Label',resolve=True)
        for key,value in [('normal_label_values',['0']),('abnormal_label_values',['1']),('label_reliability','Trusted')]:
            record_attribute(data,cid,key,value,resolve=True)
        self.assertTrue(data['semantic_settings']['label_trusted'])
        record_attribute(data,cid,'normal_label_values',None,'UNKNOWN',resolve=True)
        self.assertFalse(data['semantic_settings']['label_trusted'])
    def test_binary_sensor_reclassification_removes_old_auxiliary_selection(self):
        data,did=fixture();cid=data['working']['column_ids']['fault']
        record_attribute(data,cid,'column_role','Auxiliary Label',resolve=True)
        data['semantic_settings']={'target_label':'target','auxiliary_labels':['fault']}
        record_attribute(data,cid,'column_role','Binary State',resolve=True)
        self.assertEqual(data['semantic_settings']['auxiliary_labels'],[])
        ensure_audit(data,'P',did)
        self.assertNotEqual(data['audit_state']['status'],'failed')
        self.assertIn('fault',data['profile']['feature_sets']['confirmed_features'])
    def test_numeric_unknown_remains_null(self):
        data,did=fixture();cid=data['working']['column_ids']['signal']
        rec=data['attribute_profile']['column_attributes'][cid]['attributes']['sensor_acquisition_hz']
        self.assertIsNone(selected(rec)['value']);self.assertEqual(selected(rec)['verification_status'],'UNKNOWN')
        with self.assertRaises(ValueError): record_attribute(data,cid,'sensor_acquisition_hz','UNKNOWN')
    def test_quantity_unit_conflict_does_not_mutate(self):
        data,did=fixture();cid=data['working']['column_ids']['signal'];record_attribute(data,cid,'physical_quantity','Torque',resolve=True)
        before=copy.deepcopy(data['attribute_profile'])
        with self.assertRaises(ValueError): record_attribute(data,cid,'unit','K',resolve=True)
        self.assertEqual(data['attribute_profile'],before)
    def test_import_numeric_role_conflicts_with_actual_values(self):
        data,did=fixture();p=incoming(data,did,'category','column_role','Continuous Feature')
        with self.assertRaises(ValueError): preview_import(json.dumps(p),data,did)
    def test_prompt_scope_and_blind_controls(self):
        data,did=fixture();data['readme']={'text':'SECRET_DOCUMENT'}
        prompt=prompt_for(data,did);self.assertNotIn('SECRET_DOCUMENT',prompt);self.assertNotIn('sample_rows',prompt)
        self.assertIn('Blind evaluation',prompt)
        self.assertIn('SECRET_DOCUMENT',prompt_for(data,did,include_document=True))
    def test_import_needs_approval_and_fresh_identity(self):
        data,did=fixture();p=incoming(data,did,'signal','unit','Nm');plan=preview_import(json.dumps(p),data,did)
        with self.assertRaises(ValueError): apply_import(data,did,plan)
        record_attribute(data,'dataset','industry','Metal')
        with self.assertRaises(ValueError): apply_import(data,did,plan,True)
    def test_downstream_contract_is_versioned_and_not_full_eda(self):
        data,did=fixture();ensure_audit(data,'P',did);contract=analysis_contract(data,did)
        self.assertEqual(contract['data_version'],0);self.assertIn('feature_sets',contract)
        self.assertEqual(contract['evidence_registry']['status'],'contract_ready')
        self.assertEqual(contract['audit_result_status'],'current')


class Persistence(unittest.TestCase):
    def test_restart_restores_working_attributes_undo_and_history(self):
        data,did=fixture();cid=data['working']['column_ids']['signal']
        record_attribute(data,cid,'unit','Nm',resolve=True)
        commit(data,preview(data,{'type':'rename_column','columns':['signal'],'parameters':{'name':'torque'}}),True)
        with tempfile.TemporaryDirectory() as tmp,patch('core.project_manager.ROOT',Path(tmp)):
            save_project('P',{'purpose':'explore','datasets':{did:data}});restored=load_project('P')['datasets'][did]
        self.assertEqual(frame_digest(current_frame(restored)),frame_digest(current_frame(data)))
        self.assertEqual(restored['attribute_profile'],data['attribute_profile'])
        self.assertEqual(len(restored['operation_history']),1);self.assertEqual(len(restored['undo_stack']),1)
        undo(restored,True);self.assertIn('signal',current_frame(restored))
        ensure_audit(restored,'P',did);self.assertEqual(restored['profile']['column_count'],6)
    def test_separate_dataset_registry_and_history(self):
        data,did=fixture();other,other_id=fixture();record_attribute(data,'dataset','industry','Metal')
        self.assertIsNone(effective(other['attribute_profile'],'dataset','industry'))
        self.assertNotIn('attribute_history',other)
