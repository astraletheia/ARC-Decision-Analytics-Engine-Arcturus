import json
import re
import uuid
from pathlib import Path
from core.registry_loader import ROOT
from core.serialization import safe_json
def safe_id(value):
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,64}',value) or value.upper() in ['CON','PRN','AUX','NUL']: raise ValueError('Use 1–64 letters, numbers, _ or - for ID')
    return value
def save_project(project_id,state):
    folder=ROOT/'projects'/safe_id(project_id);folder.mkdir(parents=True,exist_ok=True)
    run=uuid.uuid4().hex
    for did,data in state['datasets'].items():
        path=folder/'datasets'/safe_id(did);path.mkdir(parents=True,exist_ok=True)
        (path/'metadata.json').write_text(safe_json(data['metadata']),encoding='utf-8')
        if data.get('profile'):
            out=path/'profiles';out.mkdir(exist_ok=True)
            (out/(run+'.json')).write_text(safe_json(data['profile']),encoding='utf-8')
    # Only metadata/profiles are persisted unless raw storage explicitly selected.
    optional=['readme','index_spec','interpretation_history','role_confirmations','role_inference_version','semantic_settings','audit_settings','audit_state']
    snapshot={'purpose':state['purpose'],'datasets':{k:{'metadata':v['metadata'],'profile':v.get('profile'),'roles':v['roles'],**{name:v[name] for name in optional if name in v}} for k,v in state['datasets'].items()}}
    target=folder/'project.json';temp=folder/'project.tmp'
    temp.write_text(safe_json(snapshot),encoding='utf-8');temp.replace(target)
    return run
def load_project(project_id):
    return json.loads((ROOT/'projects'/safe_id(project_id)/'project.json').read_text(encoding='utf-8'))
def persist_raw(project_id,dataset_id,raw):
    p=ROOT/'projects'/safe_id(project_id)/'datasets'/safe_id(dataset_id)/'raw'
    p.mkdir(parents=True,exist_ok=True);(p/'source.csv').write_bytes(raw)
