import unittest
from data_engine.dataset_registration import register_csv

class Registration(unittest.TestCase):
    def test_excel_renamed_csv(self):
        with self.assertRaisesRegex(ValueError,'CSV UTF-8'):
            register_csv({},'fake.csv',b'PK\x03\x04not-csv')
    def test_register_select_duplicate_and_reattach(self):
        datasets={};raw=b'time,x\n0,1\n0.1,2\n'
        did,status=register_csv(datasets,'../../sample.csv',raw)
        self.assertEqual(status,'registered')
        self.assertEqual(datasets[did]['metadata']['filename'],'sample.csv')
        again,status=register_csv(datasets,'same.csv',raw)
        self.assertEqual((again,status),(did,'duplicate'))
        datasets[did].pop('raw')
        again,status=register_csv(datasets,'sample.csv',raw)
        self.assertEqual((again,status),(did,'reattached'))
        self.assertEqual(len(datasets),1)
    def test_failed_registration_preserves_existing(self):
        datasets={};did,_=register_csv(datasets,'a.csv',b'x\n1\n')
        with self.assertRaises(ValueError): register_csv(datasets,'bad.csv',b'')
        self.assertEqual(list(datasets),[did])
