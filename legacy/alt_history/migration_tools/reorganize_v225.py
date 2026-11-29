"""One-time, source-preserving migration to team-owned packages. Refuses reruns."""
import ast
import hashlib
import json
import shutil
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def write(relative,text):
    target=(ROOT/relative).resolve()
    if not target.is_relative_to(ROOT): raise ValueError('Target outside ALT')
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(text,encoding='utf-8')

def segment(tree,source,name):
    node=next(n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.Assign)) and
        (getattr(n,'name',None)==name or isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==name))
    return ast.get_source_segment(source,node)+'\n'

def run():
    if (ROOT/'data_engine/audit.py').exists() or (ROOT/'archive/v2.2.4').exists():
        raise SystemExit('Migration target exists; refusing to overwrite')
    files=[ROOT/'ALT.py']
    for directory in ['app','core','analysis','tests']:
        files.extend((ROOT/directory).rglob('*.py'))
    manifest={}
    for source in files:
        relative=source.relative_to(ROOT)
        target=(ROOT/'archive/v2.2.4'/relative).resolve()
        if not target.is_relative_to(ROOT/'archive/v2.2.4'): raise ValueError('Invalid archive path')
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(source,target)
        manifest[relative.as_posix()]=hashlib.sha256(source.read_bytes()).hexdigest()
    write('archive/v2.2.4/manifest.json',json.dumps(manifest,indent=2))
    original=(ROOT/'analysis/data_quality/audit.py').read_text(encoding='utf-8')
    tree=ast.parse(original)
    write('core/serialization.py','"""Shared JSON-safe serialization; no UI or dataset lifecycle."""\nimport json\nimport numpy as np\n\n'+segment(tree,original,'safe_json'))
    write('data_engine/schema.py','"""Column and Dataset role vocabulary shared with AI/UI adapters."""\n'+segment(tree,original,'ROLES')+segment(tree,original,'DATASET_ROLES'))
    write('data_engine/loader.py','"""Read-only CSV loading and file-format checks."""\nimport csv\nimport hashlib\nimport io\nimport pandas as pd\n\n'+segment(tree,original,'read_csv'))
    header='''"""Read-only numerical/data-quality audit; no Streamlit dependency."""
import json
from datetime import datetime,timezone
import numpy as np
import pandas as pd
from core.registry_loader import version
from core.serialization import safe_json
from data_engine.schema import ROLES,DATASET_ROLES
from data_engine.loader import read_csv

'''
    implementation='\n'.join(segment(tree,original,n) for n in ['dt_histogram','infer_roles','audit'])
    write('data_engine/audit.py',header+implementation.replace('analysis.data_quality.semantics','data_engine.semantics'))
    write('data_engine/semantics.py',(ROOT/'analysis/data_quality/semantics.py').read_text(encoding='utf-8'))
    automatic=(ROOT/'core/automatic_audit.py').read_text(encoding='utf-8')
    automatic=automatic.replace('from analysis.data_quality.audit import read_csv,audit','from data_engine.loader import read_csv\nfrom data_engine.audit import audit').replace('analysis.data_quality.semantics','data_engine.semantics').replace('core.dataset_registration','data_engine.dataset_registration')
    write('data_engine/automatic_audit.py',automatic)
    registration=(ROOT/'core/dataset_registration.py').read_text(encoding='utf-8')
    registration=registration.replace('from analysis.data_quality.audit import read_csv, infer_roles, DATASET_ROLES','from data_engine.loader import read_csv\nfrom data_engine.audit import infer_roles\nfrom data_engine.schema import DATASET_ROLES')
    write('data_engine/dataset_registration.py',registration)
    # Update application/tests to canonical paths, including patch() targets.
    for source in files:
        if source.parts[-2]=='data_quality' or source.name in ['automatic_audit.py','dataset_registration.py']: continue
        text=source.read_text(encoding='utf-8')
        updated=text.replace('analysis.data_quality.audit','data_engine.audit').replace('analysis.data_quality.semantics','data_engine.semantics').replace('core.automatic_audit','data_engine.automatic_audit').replace('core.dataset_registration','data_engine.dataset_registration')
        updated=updated.replace('from data_engine.audit import safe_json','from core.serialization import safe_json')
        updated=updated.replace('from data_engine.audit import read_csv\n','from data_engine.loader import read_csv\n')
        updated=updated.replace('from data_engine.audit import read_csv, safe_json','from data_engine.loader import read_csv\nfrom core.serialization import safe_json')
        updated=updated.replace('from data_engine.audit import ROLES, read_csv, safe_json','from data_engine.schema import ROLES\nfrom data_engine.loader import read_csv\nfrom core.serialization import safe_json')
        updated=updated.replace('from data_engine.audit import read_csv,infer_roles,safe_json,ROLES,DATASET_ROLES','from data_engine.loader import read_csv\nfrom data_engine.audit import infer_roles\nfrom core.serialization import safe_json\nfrom data_engine.schema import ROLES,DATASET_ROLES')
        if updated!=text: source.write_text(updated,encoding='utf-8')
    write('analysis/data_quality/audit.py','''"""Compatibility imports. Canonical implementation: data_engine.audit/loader."""
from data_engine.audit import audit,infer_roles,dt_histogram
from data_engine.loader import read_csv
from data_engine.schema import ROLES,DATASET_ROLES
from core.serialization import safe_json
__all__=['audit','infer_roles','dt_histogram','read_csv','safe_json','ROLES','DATASET_ROLES']
''')
    write('analysis/data_quality/semantics.py','''"""Compatibility imports. New code must use data_engine.semantics."""
from data_engine.semantics import IDENTIFIERS,LABELS,STRUCTURES,binary,role_proposals,classify_structure,token,label_audit
__all__=['IDENTIFIERS','LABELS','STRUCTURES','binary','role_proposals','classify_structure','token','label_audit']
''')
    write('core/automatic_audit.py','''"""Compatibility imports. Canonical data lifecycle: data_engine.automatic_audit."""
from data_engine.automatic_audit import digest,default_config,calculation_key,compute_profile,questions,ensure_audit,register_and_audit
__all__=['digest','default_config','calculation_key','compute_profile','questions','ensure_audit','register_and_audit']
''')
    write('core/dataset_registration.py','''"""Compatibility import. Canonical implementation: data_engine.dataset_registration."""
from data_engine.dataset_registration import register_csv
__all__=['register_csv']
''')
    for package,description in [('data_engine','Data loading/audit ownership: 정통맨.'),('engineering','Engineering analysis ownership: 기계맨. Algorithms are planned, not registered.'),('machine_learning','Machine learning ownership: 정통맨 주도. Model algorithms are not implemented.')]:
        write(package+'/__init__.py','"""'+description+'"""\n')
    moves={
        'refactor.py':'archive/migrations/v2.1.0/refactor.py',
        'upgrade_v21.py':'archive/migrations/v2.1.0/upgrade_v21.py',
        'Readme.editor-recovery-20261129-01.md':'archive/editor_recovery/Readme.editor-recovery-20261129-01.md',
        'Readme.disk-recovery-20261129-01.md':'archive/editor_recovery/Readme.disk-recovery-20261129-01.md'}
    moved={}
    # Only individually named files are moved; no recursive moves or deletions.
    for before,after in moves.items():
        source=(ROOT/before).resolve();target=(ROOT/after).resolve()
        if not source.is_relative_to(ROOT) or not target.is_relative_to(ROOT): raise ValueError('Move outside ALT')
        if not source.exists(): continue
        if target.exists(): raise ValueError('Move target exists')
        digest=hashlib.sha256(source.read_bytes()).hexdigest()
        target.parent.mkdir(parents=True,exist_ok=True);shutil.move(source,target)
        assert hashlib.sha256(target.read_bytes()).hexdigest()==digest
        moved[before]={'target':after,'sha256':digest}
    write('archive/migrations/reorganization_v2.2.5.json',json.dumps({'archived_source_files':len(manifest),'moves':moved},indent=2))
    print(json.dumps({'archived_source_files':len(manifest),'moved_files':len(moved),'canonical_package':'data_engine'}))

if __name__=='__main__': run()
