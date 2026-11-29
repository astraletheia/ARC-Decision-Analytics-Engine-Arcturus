import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest
class UI(unittest.TestCase):
    def test_registration_automatically_opens_results_and_reuses(self):
        from types import SimpleNamespace
        from unittest.mock import patch
        root=Path(__file__).resolve().parents[1]
        matches=list(root.parent.glob('보유데이터셋/**/ai4i2020.csv'))
        if not matches: self.skipTest('Actual AI4I CSV is not present')
        raw=matches[0].read_bytes()
        upload=SimpleNamespace(name='ai4i2020.csv',getvalue=lambda:raw)
        at=AppTest.from_file(str(root/'ARC.py'))
        at.session_state['menu']='Data Manager'
        # Only the browser file picker is substituted; registration/auditing/UI are real.
        with patch('app.dashboard.st.file_uploader',return_value=[upload]):
            at.run(timeout=30)
            next(b for b in at.button if b.label=='등록 및 자동 감사').click().run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        self.assertEqual(at.get('segmented_control')[0].value,'Data Audit')
        ds=at.session_state['projects']['LOCAL']['datasets'];did=next(iter(ds))
        data=ds[did];stamp=data['profile']['created_at']
        self.assertEqual(data['audit_state']['run_count'],1)
        self.assertEqual(data['profile']['row_count'],10000)
        self.assertFalse(any(b.label=='Data Audit 실행' for b in at.button))
        self.assertFalse(any(c.key=='audit_details_'+did and c.value for c in at.checkbox))
        for menu in ['Reports','Overview','Decision Engine','Data Audit']:
            at.get('segmented_control')[0].set_value(menu).run(timeout=30)
            self.assertFalse(at.exception,str(at.exception))
        data=at.session_state['projects']['LOCAL']['datasets'][did]
        self.assertEqual(data['audit_state']['run_count'],1)
        self.assertEqual(data['profile']['created_at'],stamp)
    def test_actual_ai4i_no_timestamp_full_flow(self):
        from data_engine.dataset_registration import register_csv
        root=Path(__file__).resolve().parents[1]
        matches=list(root.parent.glob('보유데이터셋/**/ai4i2020.csv'))
        if not matches: self.skipTest('Actual AI4I CSV is not present')
        datasets={};did,_=register_csv(datasets,matches[0].name,matches[0].read_bytes())
        at=AppTest.from_file(str(root/'ARC.py'))
        at.session_state['projects']={'LOCAL':{'purpose':'detect','datasets':datasets}}
        at.session_state['menu']='Data Audit'
        at.run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        self.assertEqual(at.get('segmented_control')[0].value,'Data Audit')
        self.assertEqual(len(at.radio),0)
        self.assertFalse(any(s.key=='unit_'+did for s in at.selectbox))
        self.assertFalse(at.exception,str(at.exception))
        profile=at.session_state['projects']['LOCAL']['datasets'][did]['profile']
        self.assertIsNone(profile['stored_sampling_hz'])
        self.assertEqual(profile['data_structure']['kind'],'tabular')
        self.assertEqual(profile['label_audit']['target'],'Machine failure')
        self.assertEqual(profile['label_audit']['disagreement']['count'],27)
        created=profile['created_at']
        for page in ['Reports','Decision Engine','Overview','Data Audit']:
            at.get('segmented_control')[0].set_value(page).run(timeout=30)
            self.assertFalse(at.exception,str(at.exception))
        self.assertEqual(at.session_state['projects']['LOCAL']['datasets'][did]['profile']['created_at'],created)
        # Explicit semantics and trust turn the auto Dataset role into Mixed.
        at.multiselect(key='normal_values_LOCAL_'+did).set_value(['0'])
        at.multiselect(key='abnormal_values_LOCAL_'+did).set_value(['1'])
        at.checkbox(key='label_meanings_LOCAL_'+did).check()
        at.checkbox(key='label_trust_LOCAL_'+did).check().run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        self.assertEqual(at.session_state['projects']['LOCAL']['datasets'][did]['profile']['dataset_role']['effective_value'],'Mixed')
    def test_ai_generate_to_audit(self):
        from unittest.mock import patch
        from tests.test_ai_index import fixture,reply
        from core.ai_index_client import interpret
        data,context,spec,frame=fixture()
        at=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'ARC.py'))
        at.session_state['projects']={'LOCAL':{'purpose':'detect','datasets':{'d':data}}}
        at.session_state['menu']='AI Index'
        at.run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        at.text_input(key='ai_model_LOCAL_d').set_value('test-model')
        at.text_input(key='ai_api_key_LOCAL_d').set_value('test-key')
        at.checkbox(key='ai_consent_LOCAL_d').check().run()
        def fake(*args):
            return interpret(*args,transport=lambda body,key:reply(spec))
        with patch('app.ai_index.interpret',side_effect=fake):
            at.button(key='ai_generate_LOCAL_d').click().run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
        self.assertEqual(at.session_state['projects']['LOCAL']['datasets']['d']['roles']['Maquina'],'Equipment ID')
        at.button(key='ai_next_LOCAL_d').click().run(timeout=30)
        self.assertEqual(at.get('segmented_control')[0].value,'Data Audit')
        self.assertEqual(at.selectbox(key='tc_d').value,'Fecha')
        self.assertEqual(at.selectbox(key='unit_d').value,'s')
        self.assertFalse(at.exception,str(at.exception))
        p=at.session_state['projects']['LOCAL']['datasets']['d']['profile']
        self.assertAlmostEqual(p['stored_sampling_hz'],10)
        self.assertEqual(p['signal_columns'],['Presion'])
        at.get('segmented_control')[0].set_value('Reports').run(timeout=30)
        self.assertFalse(at.exception,str(at.exception))
    def test_next_step_buttons(self):
        from data_engine.dataset_registration import register_csv
        datasets={};did,_=register_csv(datasets,'flow.csv',b'time,x\n0,1\n0.1,2\n0.2,3\n')
        at=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'ARC.py'))
        at.session_state['projects']={'LOCAL':{'purpose':'detect','datasets':datasets}}
        at.session_state['menu']='Data Manager'
        at.run(timeout=30)
        next(b for b in at.button if b.label=='다음 단계: 컬럼 역할 적용 후 Data Audit').click().run(timeout=30)
        self.assertEqual(at.get('segmented_control')[0].value,'Data Audit')
        at.selectbox(key='unit_'+did).set_value('s').run()
        self.assertFalse(at.exception,str(at.exception))
        next(b for b in at.button if b.label=='다음 단계: Decision Engine').click().run(timeout=30)
        self.assertEqual(at.get('segmented_control')[0].value,'Decision Engine')
        self.assertFalse(at.exception,str(at.exception))
    def test_audit_menu_state(self):
        from data_engine.audit import read_csv,infer_roles
        raw=b'time,x\n0,1\n0.1,2\n0.2,3\n'
        df,m=read_csv(raw);m.update(filename='ui.csv',role='Unknown')
        at=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'ARC.py'))
        at.session_state['projects']={'LOCAL':{'purpose':'detect','datasets':{'d':{'raw':raw,'metadata':m,'roles':infer_roles(df)}}}}
        at.run(timeout=30);at.get('segmented_control')[0].set_value('Data Audit').run(timeout=30)
        at.selectbox(key='unit_d').set_value('s').run()
        self.assertFalse(at.exception,str(at.exception))
        stamp=at.session_state['projects']['LOCAL']['datasets']['d']['profile']['created_at']
        for menu in ['Reports','Decision Engine','Overview','Data Audit']:
            at.get('segmented_control')[0].set_value(menu).run(timeout=30)
            self.assertFalse(at.exception,str(at.exception))
        self.assertEqual(stamp,at.session_state['projects']['LOCAL']['datasets']['d']['profile']['created_at'])
    def test_navigation(self):
        at=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'ARC.py')).run(timeout=30)
        self.assertFalse(at.exception)
        for name in ['Data Manager','Data Audit','Decision Engine','Knowledge','Reports','Overview']:
            at.get('segmented_control')[0].set_value(name).run(timeout=30)
            self.assertFalse(at.exception,str(at.exception))
