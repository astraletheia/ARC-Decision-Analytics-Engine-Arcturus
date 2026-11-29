"""One-time, lossless ALT-001 extraction. Never imports the source."""
import ast
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
source = root / 'ALT.py'
raw = source.read_bytes()
tree = ast.parse(raw.decode('utf-8-sig'))
values = {n.targets[0].id: ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in ['REGISTRY_JSON','ENGINE_JS','DASHBOARD_JS','ADAPTER_JS','SHELL_HTML']}
for folder in ['archive/v2.0.0','knowledge','legacy','core','app','docs','tests','.streamlit']:
    (root/folder).mkdir(parents=True, exist_ok=True)
archive = root/'archive/v2.0.0/ALT.py'
if archive.exists():
    raise SystemExit('Archive exists; extraction refused')
archive.write_bytes(raw)
registry = json.loads(values['REGISTRY_JSON'])
(root/'knowledge/registry.json').write_text(json.dumps(registry,ensure_ascii=False,indent=2),encoding='utf-8')
for name, filename in [('ENGINE_JS','engine.js'),('DASHBOARD_JS','dashboard.js'),('ADAPTER_JS','adapter.js'),('SHELL_HTML','shell.html')]:
    (root/'legacy'/filename).write_text(values[name],encoding='utf-8')
info = {'source_sha256':hashlib.sha256(raw).hexdigest(),'registry_counts':{k:len(v) for k,v in registry.items() if isinstance(v,(list,dict))},'source_bytes':len(raw)}
(root/'knowledge/source_info.json').write_text(json.dumps(info,indent=2),encoding='utf-8')
print(json.dumps(info))
