import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from data_engine.dataset_registration import register_csv
from core.index_interpretation import context_for,apply_spec,parse_spec,validate_spec,undo_spec,schema
from core.ai_index_client import interpret,response_request,output_text

def fixture():
    datasets={};did,_=register_csv(datasets,'foreign.csv',b'Fecha,Presion,Maquina,Clase\n0,12,7,0\n0.1,15,7,1\n')
    data=datasets[did]
    data['readme']={'text':'Fecha is elapsed time in s. Presion is pressure in bar. Maquina is equipment ID. Clase 0 is normal, 1 is abnormal. Continuously sampled time series.'}
    context=context_for(data)
    spec={'schema_version':1,'source_sha256':context['source_sha256'],'readme_sha256':context['readme_sha256'],
        'record_kind':'time_series','record_kind_evidence':'Continuously sampled time series.',
        'columns':[], 'timestamp_column':'Fecha','timestamp_unit':'s','timestamp_unit_evidence':'Fecha is elapsed time in s.','unresolved':['Sensor acquisition frequency UNKNOWN']}
    for name,role,unit,quote in [('Fecha','Timestamp','s','Fecha is elapsed time in s.'),('Presion','Numeric Signal','bar','Presion is pressure in bar.'),('Maquina','Equipment ID',None,'Maquina is equipment ID.'),('Clase','Label',None,'Clase 0 is normal, 1 is abnormal.')]:
        spec['columns'].append({'source_column':name,'role':role,'quantity':None,'unit':unit,'description':name,'evidence_source':'readme','evidence_quote':quote,'label_meanings':[]})
    from data_engine.loader import read_csv
    frame,_=read_csv(data['raw'])
    return data,context,spec,frame

def reply(spec):
    return {'id':'test_response','status':'completed','output':[{'type':'message','content':[{'type':'output_text','text':json.dumps(spec)}]}]}

class AIIndex(unittest.TestCase):
    def test_dynamic_mapping_and_internal_audit(self):
        from app.dashboard import compute
        from core.audit_bridge import conditions
        from app.reports import markdown
        data,context,spec,frame=fixture()
        apply_spec(data,spec,context,{'provider':'test'})
        self.assertEqual(data['roles']['Maquina'],'Equipment ID')
        result=compute(data['raw'],data['metadata'],data['roles'],{'timestamp_column':'Fecha','timestamp_unit':'s','index_interpretation':data['index_spec']},'p','d','test')
        self.assertAlmostEqual(result['stored_sampling_hz'],10)
        self.assertEqual(result['signal_columns'],['Presion'])
        self.assertIsNone(result['sensor_sampling_hz'])
        self.assertEqual(conditions(result)['label_trusted'],'UNKNOWN')
        self.assertIn('AI 데이터 해석 명세',markdown(result))
    def test_input_samples_are_opt_in(self):
        data,context,spec,frame=fixture()
        self.assertEqual(context['sample_rows'],[])
        self.assertEqual(len(context_for(data,True)['sample_rows']),2)
    def test_generated_not_handwritten_pipeline(self):
        data,context,spec,frame=fixture();calls=[]
        def fake(body,key): calls.append(copy.deepcopy(body));return reply(spec)
        generated,provenance=interpret(context,frame,'test-model','test-key',fake)
        apply_spec(data,generated,context,provenance)
        self.assertEqual(data['index_spec']['provenance']['attempts'],1)
        self.assertFalse(calls[0]['store']);self.assertTrue(calls[0]['text']['format']['strict'])
    def test_one_repair(self):
        data,context,spec,frame=fixture();calls=[]
        bad=copy.deepcopy(spec);bad['source_sha256']='wrong'
        def fake(body,key): calls.append(copy.deepcopy(body));return reply(bad if len(calls)==1 else spec)
        _,info=interpret(context,frame,'m','k',fake)
        self.assertEqual(info['attempts'],2)
        self.assertIn('validation errors',calls[-1]['input'][-1]['content'])
    def test_failure_preserves_roles(self):
        data,context,spec,frame=fixture();before=copy.deepcopy(data)
        spec['columns'][1]['source_column']='invented'
        with self.assertRaises(ValueError): apply_spec(data,spec,context,{})
        self.assertEqual(data,before)
    def test_grounding_and_unit(self):
        data,context,spec,frame=fixture()
        for field,value in [('unit','MPa'),('evidence_quote','not in README')]:
            bad=copy.deepcopy(spec);bad['columns'][1][field]=value
            self.assertTrue(validate_spec(bad,context,frame)[0])
    def test_duplicate_and_missing_columns(self):
        data,context,spec,frame=fixture()
        spec['columns'][-1]=copy.deepcopy(spec['columns'][0])
        self.assertTrue(validate_spec(spec,context,frame)[0])
    def test_stale_and_undo(self):
        data,context,spec,frame=fixture();original=copy.deepcopy(data['roles'])
        apply_spec(data,spec,context,{})
        undo_spec(data);self.assertEqual(data['roles'],original)
        data['readme']['text']+='changed'
        with self.assertRaises(ValueError): apply_spec(data,spec,context,{})
    def test_production_record_not_waveform(self):
        from core.audit_bridge import conditions
        from app.dashboard import compute
        data,context,spec,frame=fixture()
        data['readme']['text']+=' Each row is a production order.'
        context=context_for(data);spec['readme_sha256']=context['readme_sha256']
        spec.update(record_kind='production_records',record_kind_evidence='Each row is a production order.')
        apply_spec(data,spec,context,{})
        p=compute(data['raw'],data['metadata'],data['roles'],{'timestamp_unit':'s','index_interpretation':data['index_spec']},'p','d','test')
        self.assertEqual(conditions(p)['time_series'],'NO')
    def test_refusal_and_incomplete(self):
        for response in [{'status':'incomplete'},{'status':'completed','output':[{'content':[{'type':'refusal'}]}]}]:
            with self.assertRaises(ValueError): output_text(response)
    def test_json_strictness(self):
        for text in ['{"a":1,"a":2}','{"x":NaN}','```json\n{}\n```']:
            with self.assertRaises(ValueError): parse_spec(text)
    def test_project_restore_contains_spec_no_api_key(self):
        from core.project_manager import save_project,load_project
        data,context,spec,frame=fixture();apply_spec(data,spec,context,{})
        data['api_key']='SHOULD_NOT_SAVE'
        with tempfile.TemporaryDirectory() as temp,patch('core.project_manager.ROOT',Path(temp)):
            save_project('p',{'purpose':'explore','datasets':{'d':data}})
            restored=load_project('p')['datasets']['d']
            self.assertEqual(restored['index_spec'],data['index_spec'])
            self.assertEqual(restored['readme'],data['readme'])
            self.assertNotIn('api_key',restored)
