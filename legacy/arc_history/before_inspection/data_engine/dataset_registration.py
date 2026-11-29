"""CSV registration independent from Streamlit widget lifecycle."""
import hashlib
import uuid
from data_engine.loader import read_csv
from data_engine.audit import infer_roles
from data_engine.schema import DATASET_ROLES

def register_csv(datasets, name, raw, role='Unknown', encoding='auto', separator='auto'):
    if role not in DATASET_ROLES:
        raise ValueError('Unknown dataset role')
    digest=hashlib.sha256(raw).hexdigest()
    for did, dataset in datasets.items():
        if dataset['metadata']['sha256']==digest:
            if not dataset.get('raw'):
                read_csv(raw,dataset['metadata']['encoding'],dataset['metadata']['separator'])
                dataset['raw']=raw
                return did,'reattached'
            return did,'duplicate'
    frame,metadata=read_csv(raw,encoding,separator)
    metadata.update(filename=name.replace('\\','/').split('/')[-1],role=role,role_source='user' if role!='Unknown' else 'unknown')
    did='dataset_'+uuid.uuid4().hex[:12]
    datasets[did]={'raw':raw,'metadata':metadata,'roles':infer_roles(frame),'role_inference_version':'arc-0.1.0'}
    return did,'registered'
