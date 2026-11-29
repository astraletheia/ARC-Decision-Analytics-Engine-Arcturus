import copy
import unittest
import numpy as np
import pandas as pd
from data_engine.audit import audit,infer_roles
from data_engine.semantics import role_proposals,STRUCTURES
from core.audit_bridge import conditions
from app.reports import markdown

def profile(df,config=None,roles=None,metadata=None):
    return audit(df,metadata or {'filename':'generic.csv','sha256':'fixture','role':'Unknown'},roles or infer_roles(df),config or {},'p','d')

class Semantics(unittest.TestCase):
    def test_numeric_string_product_ids(self):
        df=pd.DataFrame({'record_id':[100,200,300],'serial number':['a','b','c'],'Product ID':['L1','M2','L1'],'measurement':[4.,2.,5.]})
        p=profile(df)
        for c in ['record_id','serial number','Product ID']: self.assertNotIn(c,p['feature_columns'])
        self.assertEqual(infer_roles(df)['Product ID'],'Product ID')
        self.assertEqual(p['signal_columns'],['measurement'])
    def test_labels_precede_equipment_and_generic_abbreviations(self):
        df=pd.DataFrame({'System failure':[0,1,0],'ABC':[0,1,0],'XYZ':[0,0,1],'door_open':[0,1,0]})
        r=infer_roles(df)
        self.assertEqual(r['System failure'],'Target Label')
        self.assertEqual(r['ABC'],'Auxiliary Label');self.assertEqual(r['XYZ'],'Auxiliary Label')
        self.assertEqual(r['door_open'],'Categorical Variable')
        self.assertEqual(role_proposals(df)['door_open']['status'],'candidate')
    def test_binary_sensor_explicit_override(self):
        df=pd.DataFrame({'switch':[0,1,1,0],'label':[0,0,1,0]});roles=infer_roles(df);roles['switch']='Numeric Signal'
        p=profile(df,{'role_confirmations':{'switch':True}},roles)
        self.assertEqual(p['signal_columns'],['switch'])
        self.assertEqual(p['columns'][0]['role_status'],'user_confirmed')
    def test_no_time_no_guessed_frequency_and_report(self):
        p=profile(pd.DataFrame({'x':[3,2,4],'target':[0,1,0]}))
        self.assertIsNone(p['stored_sampling_hz']);self.assertIsNone(p['segment_count'])
        self.assertEqual(p['sampling']['status'],'not_applicable')
        self.assertEqual(conditions(p)['time_series'],'NO')
        report=markdown(p);self.assertNotIn('```json',report);self.assertIn('적용 불가',report);self.assertIn('정보 미확인',report)
    def test_absent_labels(self):
        p=profile(pd.DataFrame({'x':[3.,1.,8.]}))
        self.assertEqual(p['label_audit']['status'],'not_applicable');self.assertEqual(p['dataset_role']['effective_value'],'Unknown')
    def test_overlap_and_inconsistency_preserves_original(self):
        df=pd.DataFrame({'Overall failure':[1,0,1,0],'ABC':[1,1,0,0],'XYZ':[1,0,0,0]});before=df.copy(deep=True)
        p=profile(df);l=p['label_audit']
        self.assertEqual(l['multi_label_rows'],1);self.assertEqual(l['disagreement']['count'],2)
        self.assertEqual(l['disagreement']['rows'],[1,2]);pd.testing.assert_frame_equal(df,before)
        self.assertEqual(p['feature_columns'],[])
    def test_mixed_requires_meanings_and_trust(self):
        df=pd.DataFrame({'target':[0,0,1,1],'x':[4,8,2,9]})
        cfg={'target_label':'target','normal_label_values':['0'],'abnormal_label_values':['1'],'label_meanings_confirmed':True}
        p=profile(df,cfg);self.assertEqual(p['dataset_role']['effective_value'],'Unknown')
        cfg['label_trusted']=True;p=profile(df,cfg)
        self.assertEqual(p['dataset_role']['effective_value'],'Mixed')
        self.assertEqual(conditions(p)['normal_rows'],2);self.assertEqual(conditions(p)['abnormal_rows'],2)
        self.assertEqual(conditions(p)['label_trusted'],'YES')
    def test_user_role_and_legacy_role_distinguished(self):
        df=pd.DataFrame({'x':[3,1,8]})
        meta={'filename':'a','sha256':'a','role':'Normal'}
        self.assertEqual(profile(df,metadata=meta)['dataset_role']['effective_value'],'Unknown')
        meta['role_source']='user'
        self.assertEqual(profile(df,metadata=meta)['dataset_role']['effective_value'],'Normal')
    def test_confirmed_mixed_conflicts_with_user_normal(self):
        df=pd.DataFrame({'target':[0,1,0]})
        cfg={'normal_label_values':['0'],'abnormal_label_values':['1'],'label_meanings_confirmed':True,'label_trusted':True}
        p=profile(df,cfg,metadata={'filename':'x','sha256':'x','role':'Normal','role_source':'user'})
        self.assertTrue(p['dataset_role']['conflict'])
        self.assertEqual(p['dataset_role']['effective_value'],'Normal')
        self.assertEqual(p['dataset_role']['automatic_value'],'Mixed')
    def test_all_structures_explicit_and_unknown_time(self):
        df=pd.DataFrame({'x':[3,1,8]})
        for kind in STRUCTURES:
            with self.subTest(kind=kind):
                p=profile(df,{'data_structure':kind})
                self.assertEqual(p['data_structure']['kind'],kind)
                self.assertIsNone(p['stored_sampling_hz'])
        self.assertEqual(profile(df,{'data_structure':'raw_waveform'})['data_structure']['time_status'],'unknown')
    def test_explicit_no_timestamp_does_not_fall_back(self):
        df=pd.DataFrame({'time':[0,.1,.2],'x':[1,2,3]})
        p=profile(df,{'timestamp_column':None,'timestamp_unit':'s'})
        self.assertIsNone(p['timestamp_column']);self.assertIsNone(p['stored_sampling_hz'])
    def test_label_semantic_errors(self):
        df=pd.DataFrame({'label':[0,1,0]})
        with self.assertRaises(ValueError): profile(df,{'target_label':'missing'})
        with self.assertRaises(ValueError): profile(df,{'normal_label_values':['0'],'abnormal_label_values':['0']})
    def test_missing_not_imbalance_class(self):
        p=profile(pd.DataFrame({'target':[0,1,None]}))
        self.assertEqual(p['label_audit']['distributions'][0]['class_count'],2)
        self.assertEqual(p['label_audit']['distributions'][0]['minority_ratio'],.5)
