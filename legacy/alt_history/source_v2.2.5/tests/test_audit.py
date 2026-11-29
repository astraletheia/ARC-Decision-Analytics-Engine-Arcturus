import unittest
import tempfile
import hashlib
from pathlib import Path
import pandas as pd
import numpy as np
from data_engine.audit import audit,read_csv,infer_roles,safe_json
from core.audit_bridge import conditions
class Audit(unittest.TestCase):
    def profile(self,df,**cfg):
        return audit(df,{'filename':'test.csv','sha256':'abc'},infer_roles(df),{'timestamp_unit':'s',**cfg},'test','dataset')
    def test_regular(self):
        p=self.profile(pd.DataFrame({'time':np.arange(50)/10,'signal':np.arange(50)}))
        self.assertAlmostEqual(p['stored_sampling_hz'],10)
        self.assertEqual(p['max_segment_samples'],50)
        self.assertAlmostEqual(p['max_segment_span_sec'],4.9)
        self.assertAlmostEqual(p['analysis_limits']['dft_grid_max_segment_hz'],.2)
        self.assertIsNone(p['sensor_sampling_hz'])
    def test_boundaries(self):
        for times in [[0,.1,.1,.2],[0,.1,0,.1],[0,.1,4,4.1],[0,.1,None,.3]]:
            with self.subTest(times=times):
                p=self.profile(pd.DataFrame({'time':times,'x':[1,2,3,4]}))
                self.assertGreaterEqual(p['segment_count'],2)
    def test_unknown_unit(self):
        p=self.profile(pd.DataFrame({'time':[0,1],'x':[1,2]}),timestamp_unit='unknown')
        self.assertIsNone(p['stored_sampling_hz'])
    def test_no_time_and_single(self):
        for df in [pd.DataFrame({'x':[1]}),pd.DataFrame({'x':[1,2,3]})]:
            p=self.profile(df);self.assertIsNone(p['segment_count']);self.assertIsNone(p['label_column'])
    def test_quality(self):
        df=pd.DataFrame({'x':[1,np.inf,None,1],'constant':[2]*4,'label':[0,0,0,1]})
        p=self.profile(df);self.assertEqual(p['columns'][0]['inf_count'],1)
        self.assertTrue(p['columns'][1]['constant']);self.assertNotIn('label',p['signal_columns'])
        self.assertNotIn('NaN',safe_json(p));self.assertNotIn('Infinity',safe_json(p))
    def test_encoding(self):
        for encoding in ['utf-8','cp949']:
            raw='시간,값\n0,1\n1,2\n'.encode(encoding)
            df,m=read_csv(raw);self.assertEqual(len(df),2)
    def test_bad(self):
        for raw in [b'',b'\x00\x01\x02',b'a,b\n']:
            with self.assertRaises(ValueError): read_csv(raw)
    def test_irregular(self):
        p=self.profile(pd.DataFrame({'time':[0,.1,.3,.4,1.],'x':range(5)}))
        self.assertFalse(p['sampling_consistent']);self.assertTrue(p['gaps_exist'])
    def test_bridge(self):
        p=self.profile(pd.DataFrame({'time':[0,.1,.2],'x':[0,1,2]}))
        self.assertEqual(conditions(p)['rows'],3)
        self.assertIsNone(conditions(p).get('sensor_fs'))
    def test_numeric_failure(self):
        df=pd.DataFrame({'x':['1','bad','3']});r=infer_roles(df);r['x']='Numeric Signal'
        p=audit(df,{'filename':'a','sha256':'a'},r,{},'p','d')
        self.assertEqual(p['columns'][0]['numeric_conversion_failures'],1)
    def test_existing_segments(self):
        p=self.profile(pd.DataFrame({'time':[0,.1,4,4.1],'segment_id':[0,0,0,0],'x':[1,2,3,4]}))
        self.assertEqual(p['existing_segment_comparison']['segment_id']['boundary_mismatch_rows'],[2])
