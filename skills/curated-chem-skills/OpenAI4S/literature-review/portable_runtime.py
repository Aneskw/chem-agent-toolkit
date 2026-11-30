"""Standalone transport for the bundled OpenAI4S literature and PDF helpers.

Chat protocol: https://developers.openai.com/api/reference/python/resources/chat
TypeSafe questions and response validation are retained from the pinned source.
"""
from __future__ import annotations
import base64,json,mimetypes,os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request,build_opener,HTTPRedirectHandler
from urllib.error import HTTPError

class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

def _request(url,*,data=None,headers=None,method=None,timeout=60,limit=16*1024*1024):
    request=Request(url,data=data,headers=headers or {},method=method)
    try:response=build_opener(_NoRedirect).open(request,timeout=timeout)
    except HTTPError as exc:response=exc
    with response:
        raw=response.read(limit+1)
        if len(raw)>limit:raise ValueError('Response exceeds the configured byte limit')
        return response.status,raw,dict(response.headers)

def get_user_email():return os.environ.get('SKILL_CONTACT_EMAIL','')

def web_fetch(url,*,method='GET',timeout=30,max_chars=20000,user_agent=None,format='text',**kwargs):
    status,raw,headers=_request(url,method=method,timeout=timeout,headers={'User-Agent':user_agent or 'chem-agent-toolkit/1.0'})
    text=raw.decode('utf-8',errors='replace')
    result={'status':status,'status_code':status,'content':text[:max_chars],'truncated':len(text)>max_chars,'headers':headers,'url':url}
    if status>=400:result['error']=f'HTTP {status}'
    return result

def artifact_path(value):
    if Path(value).is_file():return str(Path(value).resolve())
    manifest=os.environ.get('SKILL_ARTIFACTS_JSON')
    if manifest:
        mapping=json.loads(Path(manifest).read_text(encoding='utf-8'))
        if value in mapping and Path(mapping[value]).is_file():return str(Path(mapping[value]).resolve())
    raise FileNotFoundError('Supply a local file path or map the artifact ID in SKILL_ARTIFACTS_JSON')

def _completion(request):
    model=request.get('model')
    if not model or model in {'low-cost-default','default'}:model=os.environ.get('SKILL_LLM_MODEL')
    if not model:raise ValueError('Set SKILL_LLM_MODEL to the deployed model name')
    base=os.environ.get('SKILL_LLM_BASE_URL','https://api.openai.com/v1').rstrip('/')
    key=os.environ.get('SKILL_LLM_API_KEY') or os.environ.get('OPENAI_API_KEY')
    content=[{'type':'text','text':request.get('prompt','')}]
    for path in request.get('images',[]):
        p=Path(path);mime=mimetypes.guess_type(p.name)[0] or 'image/png'
        content.append({'type':'image_url','image_url':{'url':'data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode('ascii')}})
    body={'model':model,'messages':[{'role':'user','content':content}],'max_completion_tokens':int(request.get('max_tokens',2048))}
    if request.get('tools'):
        body['tools']=[{'type':'function','function':{'name':t['name'],'description':t.get('description',''),'parameters':t['input_schema']}} for t in request['tools']]
        choice=request.get('tool_choice')
        if isinstance(choice,dict) and choice.get('name'):body['tool_choice']={'type':'function','function':{'name':choice['name']}}
    headers={'Content-Type':'application/json'}
    if key:headers['Authorization']='Bearer '+key
    status,raw,_=_request(base+'/chat/completions',data=json.dumps(body).encode(),headers=headers,timeout=float(os.environ.get('SKILL_LLM_TIMEOUT','120')))
    if status>=400:raise RuntimeError(f'Model endpoint returned HTTP {status}')
    response=json.loads(raw);choice=response['choices'][0];msg=choice['message'];usage=response.get('usage',{})
    result={'text':msg.get('content') or '', 'stop_reason':'max_tokens' if choice.get('finish_reason')=='length' else choice.get('finish_reason'),'usage':{'input_tokens':usage.get('prompt_tokens',0),'output_tokens':usage.get('completion_tokens',0)}}
    calls=msg.get('tool_calls') or []
    if calls:
        call=calls[0]['function'];result['tool_use']={'name':call['name'],'input':json.loads(call['arguments'])}
    return result

def llm(requests,*,max_concurrency=4):
    single=isinstance(requests,dict);items=[requests] if single else requests
    with ThreadPoolExecutor(max_workers=max(1,min(int(max_concurrency),16))) as pool:results=list(pool.map(_completion,items))
    return results[0] if single else results

def judge(template,state,**params):
    import judge_templates
    from judge_registry import get_template
    from judge_validate import parse_response
    key=os.environ.get('TYPESAFE_API_KEY') or os.environ.get('OPENAI4S_TYPESAFE_API_KEY')
    if not key:raise ValueError('Set TYPESAFE_API_KEY for the optional TypeSafe semantic checks')
    spec=get_template(template);questions=spec.build_questions(params)
    model=os.environ.get('SKILL_JUDGE_MODEL')
    if not model:raise ValueError('Set SKILL_JUDGE_MODEL to the TypeSafe model name')
    body={'model':model,'state':state,'questions':{k:q.to_api() for k,q in questions.items()}}
    status,raw,_=_request('https://api.typesafe.ai/v1/systemone',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+key},timeout=float(params.get('timeout',60)))
    if status>=400:raise RuntimeError(f'TypeSafe returned HTTP {status}')
    reply=parse_response(json.loads(raw),questions)
    return {'status':spec.policy(reply.answers,params),'answers':{k:a.to_dict() for k,a in reply.answers.items()},'usage':dict(reply.usage),'model':reply.model,'provider':'typesafe'}
