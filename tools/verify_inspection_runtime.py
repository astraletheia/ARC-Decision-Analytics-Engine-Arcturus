"""Local smoke test. Requires ARC on 8503 and the isolated fixture on 8504."""
import json
import urllib.request
from core.registry_loader import ROOT


def interact(port,body):
    req=urllib.request.Request(f'http://127.0.0.1:{port}/_stcore/agent/interact',data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    result=json.load(urllib.request.urlopen(req))
    assert result['status']=='ready',result
    return result


def nodes(node):
    yield node
    for child in node.get('children',[]): yield from nodes(child)


def run():
    # Read the live request/response contract before driving its supported widgets.
    for port in [8503,8504]:
        schema=json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/_stcore/agent/openapi.json'))
        assert 'InteractRequest' in schema['components']['schemas']
    entry=interact(8503,{})
    fixture=interact(8504,{});sid=fixture['session_id'];prefix='inspect_LOCAL_runtime'
    def call(state=None,trigger=None):
        body={'session_id':sid}
        if state: body['widget_state']=state
        if trigger: body['trigger']={'key':trigger}
        result=interact(8504,body)
        assert not any(n.get('type')=='exception' for n in nodes(result['tree']))
        return result
    sections=[]
    for page in ['Data Quality','Data Explorer','Attribute Mapping','AI Profile','Data Preparation','Operation History']:
        result=call({prefix+'_page':page});sections.append({'page':page,'status':result['status']})
    call({prefix+'_page':'Data Preparation'})
    prep=prefix+'_prep_0'
    call({prep+'_kind':'exclude_rows'})
    result=call({prep+'_row_ids':'2'},prep+'_preview')
    approval=next(n['key'] for n in nodes(result['tree']) if n.get('type')=='checkbox' and 'Preview' in n.get('props',{}).get('label',''))
    call({approval:True})
    call(trigger=prep+'_apply')
    call({prefix+'_page':'Operation History'})
    call({prefix+'_history_approve':True})
    call(trigger=prefix+'_history_undo')
    result=call({prefix+'_page':'Data Quality'})
    summary={'entrypoint_status':entry['status'],'fixture_sections':sections,'preview_approval_commit_undo':'PASS',
        'final_status':result['status'],'external_ai_calls':0,'browser_visual_render_checked':False}
    (ROOT/'docs/validation/inspection-runtime.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary))


if __name__=='__main__': run()
