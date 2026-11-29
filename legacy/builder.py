import json
import hashlib
from core.registry_loader import ROOT, load_registry, version
def build_html(profile=None,context_key='legacy'):
    kb = load_registry()
    patch = json.loads((ROOT/'knowledge/rule_overrides.json').read_text(encoding='utf-8'))
    for m in kb['methods']:
        if m['id'] in patch:
            m['applicability'] = patch[m['id']]
    directory = ROOT/'legacy'
    code = '\n'.join((directory/name).read_text(encoding='utf-8') for name in ['engine.js','dashboard.js','adapter.js'])
    if '</script' in code.lower():
        raise ValueError('Unsafe script closing token')
    payload = 'const KB = '+json.dumps(kb,ensure_ascii=False).replace('<','\\u003c')+';\n'+code
    if profile:
        from core.audit_bridge import conditions
        payload += '\n'+(directory/'audit_import.js').read_text(encoding='utf-8').replace('__PROFILE__',json.dumps(profile,allow_nan=False).replace('<','\\u003c')).replace('__CONDITIONS__',json.dumps(conditions(profile),allow_nan=False))
    # Tab-local restoration across iframe remounts, isolated by project/dataset/input/config.
    identity=json.dumps({'app_version':version(),'context':context_key,'hash':profile.get('source_sha256') if profile else None,'config':profile.get('audit_config') if profile else None},sort_keys=True)
    key='arc:'+hashlib.sha256(identity.encode()).hexdigest()
    payload+='\n'+'''try {
      const storageKey=KEY;
      const prior=sessionStorage.getItem(storageKey);
      if(prior)arcDashboard.setState(EDSS.importJSON(prior));
      const persist=()=>{try{sessionStorage.setItem(storageKey,EDSS.exportJSON(arcDashboard.getState()));}catch(e){console.warn('ARC state persistence unavailable',e);}};
      document.addEventListener('change',()=>setTimeout(persist,0));
      document.addEventListener('click',()=>setTimeout(persist,0));
      window.addEventListener('pagehide',persist);
      setInterval(persist,1000);
    } catch(e){console.warn('ARC restore unavailable',e);}
    '''.replace('KEY',json.dumps(key))
    payload+='\n{const originalExport=EDSS.exportMarkdown;EDSS.exportMarkdown=(s)=>'+json.dumps('# ARC '+version()+'\n\n')+'+originalExport(s);}'
    return (directory/'shell.html').read_text(encoding='utf-8').replace('__ARC_VERSION__', 'v'+version()).replace('/*__ARC_PAYLOAD__*/',payload,1)
