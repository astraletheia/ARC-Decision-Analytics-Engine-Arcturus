"""Dataset-scoped AI interpretation UI."""
import os
import pandas as pd
import streamlit as st
from data_engine.loader import read_csv
from core.serialization import safe_json
from core.index_interpretation import context_for,read_document,apply_spec,undo_spec,parse_spec,schema,INSTRUCTIONS
from core.ai_index_client import interpret
from data_engine.automatic_audit import ensure_audit

def render(data,did,pid,purpose='explore'):
    st.header('AI Index · 데이터 구조 해석')
    st.caption('AI는 컬럼 역할·의미·단위를 JSON으로 작성합니다. 계산·분석·판단은 ARC 내부에서 수행합니다.')
    if not data:
        st.info('Data Manager에서 CSV를 먼저 등록하세요.');return
    key=pid+'_'+did
    document=st.file_uploader('이 Dataset의 README (.md / .txt)',type=['md','txt'],key='readme_file_'+key)
    current=data.get('readme',{})
    text=st.text_area('README 내용을 직접 입력할 수도 있습니다',value=current.get('text',''),key='readme_text_'+key,height=160)
    if st.button('README 연결 / 갱신',key='readme_save_'+key):
        try:
            content=read_document(document.getvalue()) if document else text
            if not content.strip(): raise ValueError('README를 선택하거나 내용을 입력하세요.')
            if len(content)>40000: raise ValueError('README는 40,000자 이내여야 합니다.')
            if content!=current.get('text'):
                if data.get('index_spec'): data['index_spec']['status']='stale'
            data['readme']={'filename':document.name if document else 'pasted_readme.md','text':content}
            ensure_audit(data,pid,did,purpose)
            st.success('README를 이 Dataset에 연결했습니다.')
        except ValueError as exc: st.error(str(exc))
    if not data.get('readme',{}).get('text'):
        st.info('README를 연결하면 AI 해석을 시작할 수 있습니다.');return
    if not data.get('raw'):
        st.info('새 해석에는 원본 CSV를 다시 등록하세요.')
        if data.get('index_spec'): st.json(data['index_spec'])
        return
    include=st.checkbox('AI 입력에 CSV 샘플 5행 포함',False,key='ai_samples_'+key)
    try: context=context_for(data,include)
    except ValueError as exc: st.error(str(exc));return
    with st.expander('AI에 전달할 내용 확인'): st.json(context)
    df,_=read_csv(data['raw'],data['metadata']['encoding'],data['metadata']['separator'])
    st.download_button('다른 AI에서 사용할 해석 요청 다운로드',safe_json({'instructions':INSTRUCTIONS,'input':context,'response_schema':schema(df.columns)}),'arc_index_request.json','application/json',key='ai_request_'+key)
    api_key=st.text_input('OpenAI API key (서버 환경변수 OPENAI_API_KEY도 지원)',value='',type='password',key='ai_api_key_'+key)
    model=st.text_input('사용할 모델 ID (Structured Outputs 지원 모델)',value=os.environ.get('ARC_AI_MODEL',''),key='ai_model_'+key)
    consent=st.checkbox('위 README·컬럼 요약과 선택한 샘플을 OpenAI로 전송',False,key='ai_consent_'+key)
    st.caption('API 키는 프로젝트 파일에 저장하지 않습니다. 검증 오류 시 최대 1회 수정 요청이 추가됩니다.')
    if st.button('OpenAI에 전송해 JSON 생성·검증·적용',disabled=not(consent and model.strip() and (api_key or os.environ.get('OPENAI_API_KEY'))),key='ai_generate_'+key,type='primary'):
        try:
            with st.spinner('AI가 JSON 명세를 작성하고 ARC가 검증 중입니다…'):
                spec,provenance=interpret(context,df,model,api_key or os.environ.get('OPENAI_API_KEY',''))
                apply_spec(data,spec,context,provenance)
                ensure_audit(data,pid,did,purpose)
            st.success('검증된 명세를 적용했습니다. 아래에서 확인 후 Data Audit로 이동하세요.')
        except (ValueError,TypeError,RecursionError) as exc: st.error(str(exc))
    with st.expander('다른 AI가 생성한 JSON 가져오기',expanded=False):
        upload=st.file_uploader('AI 작성 명세 JSON',type=['json'],key='ai_import_file_'+key)
        pasted=st.text_area('또는 JSON 붙여넣기',key='ai_import_text_'+key)
        if st.button('JSON 검증 후 적용',key='ai_import_'+key):
            try:
                source=upload.getvalue().decode('utf-8-sig') if upload else pasted
                apply_spec(data,parse_spec(source),context,{'provider':'imported_ai_json','model':'external / unverified'})
                ensure_audit(data,pid,did,purpose)
                st.success('명세 검증 및 적용 완료')
            except (ValueError,UnicodeError,RecursionError,TypeError) as exc: st.error(str(exc))
    result=data.get('index_spec')
    if result:
        st.write('현재 명세 상태: '+result['status'])
        st.dataframe(pd.DataFrame(result['spec']['columns']),alt='AI interpreted column mappings')
        st.json(result,expanded=False)
        if result['warnings']: st.warning('\n'.join(result['warnings']))
        st.download_button('AI 명세 JSON 저장',safe_json(result['spec']),'arc_index_spec.json','application/json',key='ai_export_'+key)
    if data.get('interpretation_history') and st.button('이전 컬럼 해석으로 되돌리기',key='ai_undo_'+key):
        undo_spec(data);ensure_audit(data,pid,did,purpose);st.rerun()
    if result and result['status']=='validated_mapping':
        if st.button('다음 단계: AI 명세로 Data Audit',key='ai_next_'+key):
            st.session_state['next_page']='Data Audit';st.rerun()
