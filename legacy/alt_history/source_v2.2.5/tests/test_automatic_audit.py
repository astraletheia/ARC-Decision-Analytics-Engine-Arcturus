import copy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from data_engine.automatic_audit import ensure_audit,register_and_audit
from core.project_manager import save_project,load_project

RAW=b'time,x,label\n0,12,0\n0.1,15,1\n0.2,14,0\n'

def dataset():
    ds={};did,_=register_and_audit(ds,'fixture.csv',RAW,'P','detect')
    return ds,did,ds[did]

class AutomaticAudit(unittest.TestCase):
    def test_registration_completes_without_readme_or_time_unit(self):
        ds,did,data=dataset()
        self.assertEqual(data['audit_state']['run_count'],1)
        self.assertEqual(data['profile']['row_count'],3)
        self.assertIsNone(data['profile']['stored_sampling_hz'])
        self.assertEqual(data['audit_state']['status'],'complete_with_questions')
        self.assertEqual(data['profile']['label_audit']['target_source'],'candidate')
    def test_menu_and_duplicate_reuse(self):
        ds,did,data=dataset();stamp=data['profile']['created_at']
        with patch('data_engine.automatic_audit.compute_profile',side_effect=AssertionError('Unexpected full rescan')):
            for _ in range(4): self.assertFalse(ensure_audit(data,'P',did,'detect'))
            duplicate,status=register_and_audit(ds,'renamed.csv',RAW,'P','detect')
        self.assertEqual((duplicate,status),(did,'duplicate'))
        self.assertEqual(data['audit_state']['run_count'],1);self.assertEqual(data['profile']['created_at'],stamp)
    def test_time_setting_change_recalculates_once(self):
        ds,did,data=dataset();data['audit_settings']={'timestamp_unit':'s'}
        self.assertTrue(ensure_audit(data,'P',did,'detect'))
        self.assertAlmostEqual(data['profile']['stored_sampling_hz'],10)
        self.assertEqual(data['audit_state']['last_mode'],'full')
        self.assertFalse(ensure_audit(data,'P',did,'detect'))
        self.assertEqual(data['audit_state']['run_count'],2)
    def test_label_update_does_not_repeat_quality_or_time_audit(self):
        ds,did,data=dataset();before=copy.deepcopy(data['profile']['descriptive'])
        data['semantic_settings']={'normal_label_values':['0'],'abnormal_label_values':['1'],'label_meanings_confirmed':True,'label_trusted':True}
        with patch('data_engine.automatic_audit.compute_profile',side_effect=AssertionError('Unexpected full rescan')):
            self.assertTrue(ensure_audit(data,'P',did,'detect'))
        self.assertEqual(data['audit_state']['last_mode'],'semantic_update')
        self.assertEqual(data['profile']['dataset_role']['effective_value'],'Mixed')
        self.assertEqual(data['profile']['descriptive'],before)
    def test_bad_settings_keep_last_result_and_do_not_loop(self):
        ds,did,data=dataset();old=copy.deepcopy(data['profile'])
        data['semantic_settings']={'target_label':'absent'}
        self.assertFalse(ensure_audit(data,'P',did,'detect'))
        self.assertEqual(data['audit_state']['status'],'failed');self.assertEqual(data['profile'],old)
        with patch('data_engine.automatic_audit.label_audit',side_effect=AssertionError('Repeated failure')):
            self.assertFalse(ensure_audit(data,'P',did,'detect'))
        data['semantic_settings']={}
        self.assertFalse(ensure_audit(data,'P',did,'detect'))
        self.assertEqual(data['audit_state']['status'],'complete_with_questions')
    def test_restore_without_raw_preserves_result_without_reaudit(self):
        ds,did,data=dataset()
        with tempfile.TemporaryDirectory() as tmp,patch('core.project_manager.ROOT',Path(tmp)):
            save_project('P',{'purpose':'detect','datasets':ds})
            restored=load_project('P')['datasets'][did]
        with patch('data_engine.automatic_audit.compute_profile',side_effect=AssertionError('Unexpected rescan')):
            self.assertFalse(ensure_audit(restored,'P',did,'detect'))
        self.assertEqual(restored['profile']['created_at'],data['profile']['created_at'])
        self.assertEqual(restored['audit_state']['run_count'],1)
        restored['audit_settings']={'timestamp_unit':'s'}
        self.assertFalse(ensure_audit(restored,'P',did,'detect'))
        self.assertEqual(restored['audit_state']['status'],'saved_result')
    def test_changed_source_cannot_reuse_old_signature(self):
        ds,did,data=dataset();data['raw']=RAW.replace(b'12',b'99')
        self.assertFalse(ensure_audit(data,'P',did,'detect'))
        self.assertEqual(data['audit_state']['status'],'failed')
        self.assertIn('해시',data['audit_state']['error'])
    def test_separate_files_and_projects(self):
        ds,did,data=dataset();second,_=register_and_audit(ds,'other.csv',b'x\n40\n50\n','P')
        self.assertEqual(data['profile']['row_count'],3);self.assertEqual(ds[second]['profile']['row_count'],2)
        other={};third,_=register_and_audit(other,'same.csv',RAW,'OTHER')
        self.assertNotEqual(data['audit_state']['signature'],other[third]['audit_state']['signature'])
    def test_force_is_explicit(self):
        ds,did,data=dataset();self.assertTrue(ensure_audit(data,'P',did,'detect',force=True))
        self.assertEqual(data['audit_state']['run_count'],2);self.assertEqual(data['audit_state']['last_mode'],'full')
    def test_role_change_invalidates_numeric_scan(self):
        ds,did,data=dataset();data['roles']['x']='Identifier'
        self.assertTrue(ensure_audit(data,'P',did,'detect'))
        self.assertNotIn('x',data['profile']['signal_columns'])
        self.assertEqual(data['audit_state']['last_mode'],'full')
