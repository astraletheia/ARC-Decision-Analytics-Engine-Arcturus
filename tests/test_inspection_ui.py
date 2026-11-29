import json
import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest
from tests.test_inspection import fixture,incoming


class InspectionUI(unittest.TestCase):
    def app(self):
        data,did=fixture()
        at=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'ARC.py'))
        at.session_state['projects']={'LOCAL':{'purpose':'explore','datasets':{did:data}}}
        at.session_state['menu']='Data Inspection';at.run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        return at,data,did,'inspect_LOCAL_'+did
    def test_all_workspace_sections_render(self):
        at,data,did,key=self.app()
        for section in ['Data Explorer','Attribute Mapping','AI Profile','Data Preparation','Operation History','Data Quality']:
            at.get('segmented_control')[1].set_value(section).run(timeout=30)
            self.assertFalse(at.exception,section+str(at.exception))
    def test_preview_approval_apply_and_undo(self):
        at,data,did,key=self.app()
        at.get('segmented_control')[1].set_value('Data Preparation').run(timeout=30)
        prep=key+'_prep_0'
        at.selectbox(key=prep+'_kind').select('exclude_rows').run()
        at.text_input(key=prep+'_row_ids').set_value('2').run()
        at.button(key=prep+'_preview').click().run()
        self.assertEqual(data['working']['version'],0)
        self.assertTrue(at.button(key=prep+'_apply').disabled)
        next(x for x in at.checkbox if x.label=='이 Preview의 작업 사본 변경을 승인합니다').check().run()
        at.button(key=prep+'_apply').click().run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        live=at.session_state['projects']['LOCAL']['datasets'][did]
        self.assertEqual(live['working']['version'],1);self.assertEqual(live['profile']['row_count'],4)
        at.get('segmented_control')[1].set_value('Operation History').run()
        at.checkbox(key=key+'_history_approve').check().run()
        at.button(key=key+'_history_undo').click().run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        self.assertEqual(live['profile']['row_count'],5)
    def test_external_profile_import_preview_and_approval(self):
        at,data,did,key=self.app();at.get('segmented_control')[1].set_value('AI Profile').run()
        ai=key+'_ai';spec=incoming(data,did,'signal','physical_quantity','Torque')
        at.text_area(key=ai+'_import_text').set_value(json.dumps(spec)).run()
        at.button(key=ai+'_preview').click().run()
        self.assertFalse(at.exception,str(at.exception));self.assertTrue(at.button(key=ai+'_apply').disabled)
        next(x for x in at.checkbox if x.label=='변경 및 충돌 내용을 검토하고 Import를 승인합니다').check().run();at.button(key=ai+'_apply').click().run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        live=at.session_state['projects']['LOCAL']['datasets'][did]
        self.assertEqual(live['attribute_history'][-1]['operation_type'],'attribute_import')
    def test_dataset_attribute_save(self):
        at,data,did,key=self.app();at.get('segmented_control')[1].set_value('Attribute Mapping').run()
        mapping=key+'_mapping_0'
        at.text_area(key=mapping+'_value_industry').set_value('Metal Forming')
        at.button(key=mapping+'_save').click().run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        live=at.session_state['projects']['LOCAL']['datasets'][did]
        self.assertEqual(live['attribute_profile']['dataset_attributes']['industry']['claims'][-1]['value'],'Metal Forming')
    def test_return_to_old_audit_does_not_revert_converted_time_unit(self):
        from data_engine.preprocessing import preview,commit
        from data_engine.automatic_audit import ensure_audit
        at,data,did,key=self.app()
        at.get('segmented_control')[0].set_value('Data Audit').run(timeout=30)
        at.selectbox(key='unit_'+did).select('s').run(timeout=30)
        live=at.session_state['projects']['LOCAL']['datasets'][did]
        before=live['profile']['stored_sampling_hz']
        commit(live,preview(live,{'type':'convert_unit','columns':['time'],'parameters':{'source_unit':'s','target_unit':'ms'}}),True)
        ensure_audit(live,'LOCAL',did)
        at.run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        self.assertEqual(at.selectbox(key='unit_'+did).value,'ms')
        self.assertAlmostEqual(live['profile']['stored_sampling_hz'],before)
