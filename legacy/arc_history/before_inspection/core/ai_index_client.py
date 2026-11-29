"""OpenAI JSON interpretation transport. All validation/analysis stays local."""
import json
import urllib.error
import urllib.request
from core.index_interpretation import INSTRUCTIONS, schema, parse_spec, validate_spec

def response_request(context,model):
    if not model.strip(): raise ValueError('사용할 모델 ID를 입력하세요.')
    return {'model':model.strip(),'store':False,'instructions':INSTRUCTIONS,
        'input':[{'role':'user','content':json.dumps(context,ensure_ascii=False)}],
        'text':{'format':{'type':'json_schema','name':'arc_index_spec','strict':True,'schema':schema([c['name'] for c in context['columns']])}}}

def send_openai(body,key):
    if not key.strip(): raise ValueError('OpenAI API 키가 필요합니다.')
    request=urllib.request.Request('https://api.openai.com/v1/responses',data=json.dumps(body).encode(),
        headers={'Authorization':'Bearer '+key.strip(),'Content-Type':'application/json'},method='POST')
    # Never forward credentials to redirects.
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*args,**kwargs): return None
    try:
        with urllib.request.build_opener(NoRedirect).open(request,timeout=60) as response:
            raw=response.read(2*1024*1024+1)
            if len(raw)>2*1024*1024: raise ValueError('AI 응답 크기 제한을 초과했습니다.')
            return json.loads(raw)
    except urllib.error.HTTPError as exc:
        raise ValueError(f'OpenAI HTTP {exc.code}: 키·모델 권한·잔액·요청 제한을 확인하세요.') from None
    except (urllib.error.URLError,TimeoutError) as exc:
        raise ValueError('OpenAI 연결 실패 또는 시간 초과입니다. 다시 시도하세요.') from None

def output_text(response):
    if response.get('status')!='completed': raise ValueError('AI 응답이 완료되지 않았습니다. 적용하지 않았습니다.')
    parts=[]
    for item in response.get('output',[]):
        for part in item.get('content',[]):
            if part.get('type')=='refusal': raise ValueError('AI가 요청을 거절했습니다. 적용하지 않았습니다.')
            if part.get('type')=='output_text': parts.append(part['text'])
    if not parts: raise ValueError('AI 응답에 JSON이 없습니다.')
    return ''.join(parts)

def interpret(context,frame,model,key,transport=send_openai):
    body=response_request(context,model);errors=[]
    # One bounded repair call for malformed/unusable mappings; never retry API errors automatically.
    for attempt in range(2):
        reply=transport(body,key)
        text=output_text(reply)
        try:
            spec=parse_spec(text);errors,warnings=validate_spec(spec,context,frame)
        except (ValueError,TypeError,KeyError,RecursionError) as exc:
            errors=[str(exc)[:500]]
        if not errors:
            return spec,{'provider':'openai','model':model,'response_id':reply.get('id'),'attempts':attempt+1}
        if attempt==0:
            body['input'].extend([{'role':'assistant','content':text},{'role':'user','content':'Correct only these validation errors and return a complete replacement JSON: '+json.dumps(errors,ensure_ascii=False)}])
    raise ValueError('AI 명세 검증 실패. 기존 데이터는 유지했습니다.\n'+'\n'.join(errors))
