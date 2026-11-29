from pathlib import Path
import hashlib,json,re,urllib.request

root=Path(__file__).resolve().parent/'ARC'
p=root/'legacy/engine.js'
s=p.read_text(encoding='utf-8').replace(' · EDSS ${KB.version} · ',' · 선행 지식 Registry ${KB.version} · ')
p.write_text(s,encoding='utf-8')
p=root/'docs/PROJECT_DEFINITION.md'
s=p.read_text(encoding='utf-8').replace('공학적 분석 가속 시스템(Analysis Routing Core)','분석 경로 결정 엔진(Analysis Routing Core)')
p.write_text(s,encoding='utf-8')
base='http://127.0.0.1:8503'
def get(path):
    return json.loads(urllib.request.urlopen(base+path).read().decode('utf-8'))
schema=get('/_stcore/agent/openapi.json')
(root/'docs/validation/v0.1.0-agent-openapi.json').write_text(json.dumps(schema,ensure_ascii=False,indent=2),encoding='utf-8')
request=urllib.request.Request(base+'/_stcore/agent/interact',data=b'{}',headers={'Content-Type':'application/json'})
result=json.loads(urllib.request.urlopen(request).read().decode('utf-8'))
assert result['status']=='ready',result
serialized=json.dumps(result,ensure_ascii=False)
assert 'ARC — Analysis Routing Core' in serialized
assert '분석 경로 결정 엔진' in serialized and 'v0.1.0' in serialized and '개발 중' in serialized
assert 'ALT Engineering System' not in serialized
(root/'docs/validation/v0.1.0-runtime.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
original=Path(r'C:\Users\astra\Desktop\ALT_Project_Definition_v0.1.0.md')
copy=root/'legacy/alt_history/sources'/original.name
assert original.read_bytes()==copy.read_bytes()
print(json.dumps({'runtime':'ready','title':'ARC — Analysis Routing Core','version':'0.1.0','development_status_present':True,'original_definition_sha256':hashlib.sha256(original.read_bytes()).hexdigest()},ensure_ascii=True))
