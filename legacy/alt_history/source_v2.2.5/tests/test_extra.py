import unittest
import numpy as np
import pandas as pd
from data_engine.audit import audit,infer_roles,read_csv
class Extra(unittest.TestCase):
    def test_datetime_resolution(self):
        df=pd.DataFrame({'TimeStamp':['2022-07-12 00:00:00.019','2022-07-12 00:00:00.119','bad'],'x':[1,2,3]})
        p=audit(df,{'filename':'x','sha256':'x'},infer_roles(df),{},'p','d')
        self.assertAlmostEqual(p['stored_sampling_hz'],10)
        self.assertEqual(p['timestamp']['unparseable'],1)
    def test_single_column(self):
        df,_=read_csv(b'x\n1\n2\n');self.assertEqual(df.shape,(2,1))
    def test_separate_files(self):
        profiles=[]
        for date in ['2022-01-01','2023-01-01']:
            df=pd.DataFrame({'time':[date+' 00:00:00',date+' 00:00:01'],'x':[1,2]})
            profiles.append(audit(df,{'filename':date,'sha256':date},infer_roles(df),{},'p',date))
        self.assertEqual([p['segment_count'] for p in profiles],[1,1])
    def test_equipment_boundaries(self):
        df=pd.DataFrame({'time':[0,.1,.2,.3],'equipment_id':[1,1,2,2],'signal':[0,1,2,3]})
        p=audit(df,{'filename':'x','sha256':'x'},infer_roles(df),{'timestamp_unit':'s'},'p','d')
        self.assertEqual(p['segment_count'],2)
