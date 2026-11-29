import json
from pathlib import Path
root=Path(__file__).resolve().parent
k=json.loads((root/'knowledge/registry.json').read_text(encoding='utf-8'))
spc=[m for m in k['methods'] if (m.get('applicability') or {}).get('op')=='goal' and any(t in m['name'] for t in ['I-MR','EWMA','CUSUM','Hotelling','SPE','잔차 관리'])]
overrides={m['id']:{'op':'goal','values':list(dict.fromkeys(m['applicability']['values']+['detect','diagnose']))} for m in spc}
(root/'knowledge/rule_overrides.json').write_text(json.dumps(overrides,ensure_ascii=False,indent=2),encoding='utf-8')
p=root/'legacy/engine.js';s=p.read_text(encoding='utf-8')
s=s.replace("const values={};if(level==='dataset')", "const values={};if(level==='dataset')for(const c of base.KB.conditions){if(c.inputType!=='derived'&&!['project_name','asset','goal','target_metric','objective'].includes(c.id))values[c.id]=base.blankValues()[c.id];}if(level==='dataset')")
s=s.replace("if(r.stale||r.applicabilityAtRecord==='blocked'||", "if(r.stale||r.verificationStatus!=='verified'||!['ready','conditional'].includes(r.applicabilityAtRecord)||")
s=s.replace("r.applicabilityAtRecord==='blocked'||f.conflicts", "(!['ready','conditional'].includes(r.applicabilityAtRecord)||r.verificationStatus!=='verified')||f.conflicts")
# Explicit verification requires a separate workflow; user-entered data starts unverified.
s=s.replace('sourceId,data:checked,computed:p.computed',"sourceId,verificationStatus:'unverified',data:checked,computed:p.computed")
p.write_text(s,encoding='utf-8')
for folder in ['core','app','legacy','tests']:(root/folder/'__init__.py').write_text('',encoding='utf-8')
print('SPC overrides',list(overrides))
