"""Inspection workspace UI. All computations and mutations live outside Streamlit."""
import copy
import json
import pandas as pd
import streamlit as st
from core.serialization import safe_json
from core.attributes import (ensure_profile,export_profile,profile_schema,prompt_for,preview_import,apply_import,
    record_attribute,undo_attribute,selected,has_conflict,effective,analysis_contract,DATASET_FIELDS,COLUMN_FIELDS,NUMERIC_FIELDS,
    QUANTITIES,SIGNAL_REPRESENTATIONS)
from data_engine.schema import ROLES
from data_engine.workspace import ensure_workspace,current_frame,raw_frame,row_locations,identity
from data_engine.inspection import view
from data_engine.preprocessing import preview,commit,undo,restore_raw
from data_engine.automatic_audit import ensure_audit


def conditions_ui(frame,key):
    count=st.number_input('필터 조건 수',min_value=0,max_value=8,value=0,key=key+'_count')
    conditions=[]
    for i in range(int(count)):
        a,b,c=st.columns([2,2,3])
        col=a.selectbox('컬럼 '+str(i+1),list(frame),key=key+'_col_'+str(i))
        op=b.selectbox('조건 '+str(i+1),['contains','equals','in','between','missing'],key=key+'_op_'+str(i))
        value=None
        if op=='between':
            lo=c.number_input('최솟값 '+str(i+1),value=0.,key=key+'_lo_'+str(i))
            hi=c.number_input('최댓값 '+str(i+1),value=1.,key=key+'_hi_'+str(i));value=[lo,hi]
        elif op=='in':
            # Includes categorical variables, labels and numeric tokens. Never truncates the actual filter.
            values=frame[col].dropna().astype(str).unique().tolist()
            value=c.multiselect('범주 / 라벨 값 '+str(i+1),values,key=key+'_values_'+str(i))
        elif op!='missing': value=c.text_input('검색 / 일치 값 '+str(i+1),key=key+'_value_'+str(i))
        conditions.append({'column':col,'operator':op,'value':value})
    combine=st.selectbox('조건 결합',['AND','OR'],key=key+'_combine')
    return conditions,combine


def explorer(data,key):
    st.subheader('Data Explorer')
    raw=st.toggle('Raw Dataset 보기',False,key=key+'_raw')
    if raw and not data.get('raw'): st.info('원본 조회는 같은 CSV를 다시 연결해야 합니다.');return
    frame=raw_frame(data) if raw else current_frame(data)
    a,b,c=st.columns(3);a.metric('전체 행',len(frame));b.metric('전체 열',len(frame.columns));c.metric('데이터 버전',data['working']['version'])
    st.caption('조회·필터·정렬·표의 행 선택은 데이터를 수정하지 않습니다. 원본 레코드 번호는 1부터이며 CSV 헤더와 다중 행 텍스트의 물리적 줄 번호는 아닙니다. DataFrame Index 및 사용자 Identifier와 구분합니다.')
    columns=st.multiselect('표시할 컬럼',list(frame),default=list(frame),key=key+'_columns')
    search=st.text_input('전체 컬럼 값 검색 (문자 그대로)',key=key+'_search')
    conditions,combine=conditions_ui(frame,key+'_filter')
    order=st.selectbox('조회 정렬',['없음']+list(frame),key=key+'_sort')
    ascending=st.selectbox('정렬 방향',['오름차순','내림차순'],key=key+'_ascending')=='오름차순'
    filtered=view(frame,conditions,combine,search,None if order=='없음' else order,ascending)
    checks=data.get('profile',{}).get('checks',[])
    if not raw and checks:
        options=['전체']+[x['id'] for x in checks]
        chosen=st.selectbox('감사 결과 위치로 이동',options,key=key+'_finding',
            format_func=lambda x:x if x=='전체' else next((f"{v['kind']} · {v['column']} · {v['status']} · {v['count']}" for v in checks if v['id']==x),x))
        if chosen!='전체':
            check=next(x for x in checks if x['id']==chosen)
            st.dataframe(pd.DataFrame([{k:v for k,v in check.items() if k!='positions'}]),hide_index=True,alt='Selected audit finding, criteria and follow-up')
            filtered=filtered.loc[filtered.index.isin(check['positions'])]
    st.metric('조회 결과',len(filtered),f'{len(filtered)/len(frame):.2%}' if len(frame) else '0%')
    if not raw:
        data['view_selection']={'identity':identity(data),'row_ids':[data['working']['row_ids'][int(i)] for i in filtered.index]}
    a,b=st.columns(2)
    start=int(a.number_input('표시 시작 위치 (조회 결과, 0부터)',min_value=0,max_value=max(len(filtered),0),value=0,key=key+'_start'))
    count=int(b.number_input('표시할 행 수',min_value=1,max_value=10000,value=100,key=key+'_limit'))
    page=filtered.iloc[start:start+count]
    locations=row_locations(data,[int(i) for i in page.index],raw=raw)
    table=page[columns].copy();table.index=[x['source_row_id'] for x in locations];table.index.name='Source row ID'
    result=st.dataframe(table,on_select='rerun',selection_mode='multi-row',key=key+'_table',alt='Read-only view with stable source row IDs')
    if not raw:
        data['selected_source_rows']=[data['working']['row_ids'][int(page.index[i])] for i in result.selection.rows if i<len(page)]
    with st.expander('원본 행 · DataFrame Index · 사용자 Identifier 대응',expanded=False):
        st.dataframe(pd.DataFrame(locations),hide_index=True,alt='Separate source record numbers, dataframe indexes and user identifiers')
    st.download_button('조회 결과 CSV 추출 (Derived Dataset)',filtered[columns].to_csv(index=False).encode('utf-8-sig'),'arc_view.csv','text/csv',key=key+'_csv')
    st.download_button('조회 결과 원본 위치 JSON',safe_json({'identity':identity(data),'locations':row_locations(data,[int(i) for i in filtered.index],raw=raw)}),
        'arc_view_provenance.json','application/json',key=key+'_locations')


def quality(data,key):
    profile=data.get('profile',{})
    st.subheader('Data Quality')
    attributes=data.get('attribute_profile',{})
    if attributes.get('conflicts'): st.warning('속성 충돌 '+str(len(attributes['conflicts']))+'개 — Attribute Mapping에서 두 근거를 검토하세요. 충돌 값은 확인 사실로 전달하지 않습니다.')
    st.caption('미확인 속성 '+str(len(attributes.get('unknown_information',[])))+'개. 필요한 속성만 확인해도 진행할 수 있습니다.')
    checks=profile.get('checks',[])
    st.dataframe(pd.DataFrame([{k:v for k,v in x.items() if k!='positions'} for x in checks]),hide_index=True,alt='All audit checks including review, unknown and not-applicable states')
    st.caption('quality_issues가 비어 있어도 REVIEW·UNKNOWN·불균형·라벨 구조 차이를 별도로 표시합니다. 희소 고장 라벨은 연속형 준상수 Feature가 아닙니다.')
    st.dataframe(pd.DataFrame([{'목록':k,'컬럼':', '.join(v)} for k,v in profile.get('feature_sets',{}).items()]),hide_index=True,alt='Descriptive columns, candidate and confirmed features, exclusions and unresolved columns')
    st.json(profile.get('observation_structure',{}),expanded=False)
    with st.expander('미확인 수치 컬럼도 포함한 제한된 기술통계',expanded=False):
        st.dataframe(pd.DataFrame(profile.get('descriptive_all_numeric',{})),alt='Descriptive statistics independent of confirmed model features')
        st.caption('기술통계에 포함돼도 모델 입력 확정 또는 물리 의미 검증을 뜻하지 않습니다.')
    st.caption('Data Explorer의 “감사 결과 위치로 이동”에서 항목을 선택하면 실제 행을 확인할 수 있습니다. OR 불일치는 비교 결과이며 라벨 관계가 틀렸다는 확정이 아닙니다.')


def mapping(data,did,key):
    profile=ensure_profile(data,did);work=data['working']
    st.subheader('Attribute Mapping')
    st.caption('자료형·역할·물리량·단위·측정 조건은 독립 속성입니다. UNKNOWN을 남겨도 검사는 계속됩니다. 기존 후보와 모든 출처를 보존합니다.')
    scope_type=st.selectbox('편집 대상',['Dataset','Columns'],key=key+'_scope')
    targets=['dataset']
    if scope_type=='Dataset': fields=DATASET_FIELDS
    else:
        names=st.multiselect('컬럼 선택 (복수 선택 시 일괄 적용)',list(work['frame']),key=key+'_targets')
        targets=[work['column_ids'][c] for c in names]
        group=st.selectbox('속성 영역',['기본 의미','Signal & Acquisition','Label','사용자 정의'],key=key+'_group')
        fields=COLUMN_FIELDS[:19] if group=='기본 의미' else COLUMN_FIELDS[19:34] if group=='Signal & Acquisition' else COLUMN_FIELDS[34:] if group=='Label' else []
    custom=st.checkbox('사용자 정의 속성',value=not bool(fields),key=key+'_custom')
    field=st.text_input('Attribute ID',key=key+'_custom_id') if custom else st.selectbox('속성',fields,key=key+'_field_'+scope_type)
    if not field: return
    if not targets: st.info('편집할 컬럼을 선택하세요.');return
    comparisons=[]
    for scope in targets:
        attrs=profile['dataset_attributes'] if scope=='dataset' else profile['column_attributes'][scope]['attributes']
        rec=attrs.get(field)
        if rec:
            for i,item in enumerate(rec['claims']): comparisons.append({'대상':scope if scope=='dataset' else profile['column_attributes'][scope]['column_name'],
                '선택값':i==rec['selected'],'충돌':has_conflict(rec),**item})
    st.dataframe(pd.DataFrame(comparisons),hide_index=True,alt='Automatic, AI, computed and reviewed claims with provenance')
    choices=ROLES if field=='column_role' else QUANTITIES if field=='physical_quantity' else SIGNAL_REPRESENTATIONS if field=='signal_representation' else None
    if field=='data_type': st.info('자료형은 실제 데이터에서 계산합니다. 변경은 Data Preparation에서 수행하세요.');return
    if choices:
        value=st.selectbox('새 값',choices,key=key+'_choice_'+field,accept_new_options=field=='physical_quantity')
        if value=='Unknown': value=None
    else:
        text=st.text_area('새 값 (JSON: 숫자·배열·null, 또는 일반 문자열)',value='null',key=key+'_value_'+field)
        try: value=json.loads(text)
        except json.JSONDecodeError:
            value=text
    status=st.selectbox('확인 상태',['USER_CONFIRMED','UNKNOWN','DOCUMENT_VERIFIED','NOT_APPLICABLE'],key=key+'_status')
    if status in {'UNKNOWN','NOT_APPLICABLE'}: value=None
    source=st.text_input('정보 출처 (상태와 별도)',value='user',key=key+'_source')
    evidence=st.text_area('근거 / Reference',key=key+'_evidence')
    reason=st.text_input('설명 / 변경 이유',key=key+'_reason')
    reviewed=st.checkbox('해당 문서 근거를 직접 검토했습니다',key=key+'_reviewed') if status=='DOCUMENT_VERIFIED' else False
    resolve=st.checkbox('후보와의 차이를 검토했고 이 값을 선택합니다 (다른 근거는 보존)',key=key+'_resolve')
    if st.button('속성 저장 / 일괄 적용',key=key+'_save',type='primary'):
        staged=copy.deepcopy(data)
        try:
            for target in targets: record_attribute(staged,target,field,value,status,source,evidence,reason,reviewed,resolve)
            # Atomic bulk updates: no partial mutation if any column fails.
            data.clear();data.update(staged);st.success('속성을 저장했습니다. 프로젝트 상태 저장으로 재실행 후 복원할 수 있습니다.');st.rerun()
        except (ValueError,KeyError,TypeError) as exc: st.error(str(exc))
    with st.expander('현재 충돌 및 UNKNOWN',expanded=False):
        st.json({'conflicts':profile['conflicts'],'unknown_information':profile['unknown_information']},expanded=False)


def ai_profile(data,did,key):
    st.subheader('External AI Attribute Profile')
    st.caption('이 화면에서는 외부 API를 호출하지 않습니다. 프롬프트·양식을 다운로드하거나 복사해 원하는 외부 AI에서 사용한 뒤 JSON을 검토해서 가져옵니다.')
    st.download_button('빈 Attribute Profile 양식',safe_json(export_profile(data,did,blank=True)),'arc_attribute_template.json','application/json',key=key+'_template')
    st.download_button('컬럼·기본 감사 반영 Profile',safe_json(export_profile(data,did)),'arc_attribute_profile.json','application/json',key=key+'_export')
    st.download_button('JSON Schema 다운로드',safe_json(profile_schema()),'arc_attribute_schema.json','application/json',key=key+'_schema')
    document=st.file_uploader('데이터 설명서 연결 (텍스트 / Markdown, 선택)',type=['txt','md'],key=key+'_doc')
    if document and st.button('설명서 연결',key=key+'_attach'):
        from core.index_interpretation import read_document
        data['readme']={'name':document.name,'text':read_document(document.getvalue())};st.success('연결했습니다. 외부 전달 여부는 별도로 선택하세요.')
    samples=st.checkbox('프롬프트에 샘플 5행 포함',False,key=key+'_samples')
    docs=st.checkbox('프롬프트에 연결 설명서 포함',False,key=key+'_docs')
    blind=st.checkbox('블라인드 분석: 고장 생성 규칙·정답 사용 금지',True,key=key+'_blind')
    if st.button('외부 AI 프롬프트 생성',key=key+'_prompt_generate'):
        st.session_state[key+'_prompt']=prompt_for(data,did,samples,docs,blind)
    if key+'_prompt' in st.session_state:
        # st.code provides the native copy action without custom JS or external transmission.
        st.code(st.session_state[key+'_prompt'],language='text')
        st.download_button('프롬프트 저장',st.session_state[key+'_prompt'],'arc_attribute_prompt.txt',key=key+'_prompt_download')
    upload=st.file_uploader('Attribute Profile JSON Import',type=['json'],key=key+'_import_file')
    text=st.text_area('또는 JSON 붙여넣기',key=key+'_import_text')
    if st.button('Import 검증 및 Preview',key=key+'_preview'):
        try:
            source=upload.getvalue().decode('utf-8-sig') if upload else text
            st.session_state[key+'_import_plan']=preview_import(source,data,did)
        except (ValueError,UnicodeError,TypeError,KeyError) as exc: st.session_state.pop(key+'_import_plan',None);st.error(str(exc))
    plan=st.session_state.get(key+'_import_plan')
    if plan:
        st.dataframe(pd.DataFrame(plan['changes']),hide_index=True,alt='Attribute import change preview and conflicts')
        for warning in plan['warnings']: st.warning(warning)
        approved=st.checkbox('변경 및 충돌 내용을 검토하고 Import를 승인합니다',key=key+'_approve_'+plan['token'])
        if st.button('승인한 Profile 적용',key=key+'_apply',disabled=not approved):
            try: apply_import(data,did,plan,approved);st.session_state.pop(key+'_import_plan',None);st.rerun()
            except ValueError as exc: st.error(str(exc))


def preparation(data,pid,did,purpose,key):
    st.subheader('Data Preparation')
    st.caption('Raw는 변경하지 않습니다. Preview → 승인 → Working 변경 → 이력·버전 → 재감사 순서로 적용합니다. 탐지 후보는 자동 삭제하지 않습니다.')
    kinds=['exclude_rows','exclude_columns','rename_column','convert_dtype','drop_missing','fill_missing','drop_duplicates','convert_unit','set_value']
    kind=st.selectbox('작업',kinds,key=key+'_kind')
    columns=st.multiselect('대상 컬럼',list(current_frame(data)),key=key+'_columns')
    params={};op={'type':kind,'columns':columns,'parameters':params}
    if kind in {'exclude_rows','set_value'}:
        use_view=st.checkbox('Data Explorer의 현재 조회 결과 전체를 대상 행으로 사용',False,key=key+'_use_view')
        if use_view:
            saved=data.get('view_selection',{})
            if saved.get('identity')!=identity(data): st.warning('최신 Data Explorer 조회 결과가 필요합니다.');return
            op['row_ids']=saved['row_ids']
        else:
            values=st.text_input('원본 레코드 번호 (1부터, 쉼표 구분; Explorer 선택 행을 기본 사용)',
                value=','.join(str(x+1) for x in data.get('selected_source_rows',[])),key=key+'_row_ids')
            try: op['row_ids']=[int(x.strip())-1 for x in values.split(',') if x.strip()]
            except ValueError: st.error('행 번호는 정수로 입력하세요.');return
            if st.checkbox('조건 기반 대상 선택',False,key=key+'_use_conditions'):
                cond,combine=conditions_ui(current_frame(data),key+'_conditions')
                if not cond: st.warning('한 개 이상의 조건을 입력하세요.');return
                op.pop('row_ids',None);op.update(conditions=cond,combine=combine)
    if kind=='rename_column': params['name']=st.text_input('새 컬럼명',key=key+'_name')
    elif kind=='convert_dtype':
        params['dtype']=st.selectbox('변환 자료형',['Float64','Int64','string','boolean','datetime'],key=key+'_dtype')
        params['invalid_to_missing']=st.checkbox('변환 실패를 결측으로 바꾸는 것을 Preview에 포함',False,key=key+'_invalid')
    elif kind=='fill_missing':
        params['method']=st.selectbox('대체 방법',['value','mean','median'],key=key+'_method')
        if params['method']=='value': params['value']=st.text_input('대체값',key=key+'_fill')
    elif kind=='convert_unit':
        from data_engine.preprocessing import UNITS
        params['source_unit']=st.selectbox('현재 단위',list(UNITS),key=key+'_from')
        params['target_unit']=st.selectbox('변환 단위',list(UNITS),key=key+'_to')
        st.warning('현재 단위를 근거로 확인한 후 선택하세요. 물리량이 다른 단위끼리는 적용하지 않습니다.')
    elif kind=='set_value':
        value=st.text_input('지정값 (null이면 결측)',key=key+'_set');params['value']=None if value=='null' else value
    reason=st.text_input('변경 이유',key=key+'_reason')
    if st.button('변경 Preview',key=key+'_preview',type='primary'):
        try: st.session_state[key+'_plan']=preview(data,op)
        except (ValueError,TypeError,KeyError) as exc: st.session_state.pop(key+'_plan',None);st.error(str(exc))
    plan=st.session_state.get(key+'_plan')
    if plan:
        st.dataframe(pd.DataFrame([{'단계':'Before',**plan['before']},{'단계':'After',**plan['after']}]).drop(columns=['numeric','dtypes']),hide_index=True,alt='Preparation before and after counts')
        with st.expander('변경 전후 통계 및 미리보기',expanded=False):
            st.json({'before':plan['before'],'after':plan['after']},expanded=False)
            st.dataframe(plan['frame'].head(30),alt='Working dataset preview before approval')
        for warning in plan['warnings']: st.warning(warning)
        approved=st.checkbox('이 Preview의 작업 사본 변경을 승인합니다',key=key+'_approve_'+plan['created_at'])
        if st.button('승인한 변경 적용',key=key+'_apply',disabled=not approved):
            try:
                commit(data,plan,approved,reason);ensure_audit(data,pid,did,purpose);st.session_state.pop(key+'_plan',None);st.rerun()
            except (ValueError,TypeError,KeyError) as exc: st.error(str(exc))
    st.download_button('Working Dataset CSV Export',current_frame(data).to_csv(index=False).encode('utf-8-sig'),'arc_working.csv','text/csv',key=key+'_working_export')


def history(data,pid,did,purpose,key):
    st.subheader('Operation & Attribute History')
    st.dataframe(pd.DataFrame([{k:v for k,v in x.items() if k not in {'before','after'}} for x in data.get('operation_history',[])]),hide_index=True,alt='Data operation history with versions, reasons, targets and status')
    with st.expander('속성 변경 이력',expanded=False):
        st.json(data.get('attribute_history',[]),expanded=False)
    approved=st.checkbox('Undo / 원본 복원으로 작업 사본이 바뀌는 것을 승인합니다',key=key+'_approve')
    a,b=st.columns(2)
    if a.button('Undo',key=key+'_undo',disabled=not approved or not data.get('undo_stack')):
        undo(data,True);ensure_audit(data,pid,did,purpose);st.rerun()
    if b.button('원본 복원',key=key+'_restore',disabled=not approved or not data.get('raw')):
        restore_raw(data,True);ensure_audit(data,pid,did,purpose);st.rerun()
    if st.button('속성 Undo',key=key+'_attribute_undo',disabled=not approved or not data.get('attribute_undo_stack')):
        undo_attribute(data,True);ensure_audit(data,pid,did,purpose);st.rerun()
    st.download_button('데이터·속성 이력 JSON',safe_json({'operations':data.get('operation_history',[]),'attributes':data.get('attribute_history',[])}),'arc_history.json','application/json',key=key+'_export')
    st.caption('데이터 Undo 최근 10개, 같은 데이터 버전에서 속성 Undo 최근 20개를 지원하며 이력은 남습니다. Mapping에서 기존 claim을 검토·다시 선택하거나 UNKNOWN으로 초기화할 수도 있습니다. 왼쪽 “프로젝트 상태 저장”은 작업 사본과 속성·Undo·이력을 저장합니다. 원본은 등록 시 저장을 선택한 경우에만 별도 보관합니다.')


def render(data,pid,did,purpose):
    if not data: st.info('먼저 Data Manager에 CSV를 등록하세요.');return
    if not data.get('raw') and not data.get('working'): st.info('CSV를 다시 연결하면 조회·속성·전처리를 사용할 수 있습니다.');return
    ensure_workspace(data);ensure_profile(data,did);ensure_audit(data,pid,did,purpose)
    key='inspect_'+pid+'_'+did
    st.header('Data Inspection & Attribute Management')
    st.caption('ARCTURUS · Raw / Working / Filtered View / Derived Dataset · v0.1.2')
    page=st.segmented_control('Inspection workspace',['Data Quality','Data Explorer','Attribute Mapping','AI Profile','Data Preparation','Operation History'],default='Data Quality',key=key+'_page',required=True,width='stretch')
    try:
        if page=='Data Quality': quality(data,key+'_quality')
        elif page=='Data Explorer': explorer(data,key+'_explore_'+str(data['working']['version']))
        elif page=='Attribute Mapping': mapping(data,did,key+'_mapping_'+str(data['working']['version']))
        elif page=='AI Profile': ai_profile(data,did,key+'_ai')
        elif page=='Data Preparation': preparation(data,pid,did,purpose,key+'_prep_'+str(data['working']['version']))
        elif page=='Operation History': history(data,pid,did,purpose,key+'_history')
    except (ValueError,KeyError,TypeError,OverflowError) as exc: st.error(str(exc))
    with st.expander('General EDA / Decision Engine 전달 계약',expanded=False):
        st.download_button('분석 전달 JSON',safe_json(analysis_contract(data,did)),'arc_analysis_contract.json','application/json',key=key+'_contract')
