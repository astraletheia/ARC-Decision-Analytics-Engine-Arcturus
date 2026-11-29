import base64
from pathlib import Path

import streamlit as st
import hashlib
import json
import pandas as pd
import altair as alt
from core.registry_loader import version
from legacy.builder import build_html
from data_engine.loader import read_csv
from data_engine.workspace import current_frame
from data_engine.audit import infer_roles
from core.serialization import safe_json
from data_engine.schema import ROLES,DATASET_ROLES
from core.project_manager import save_project,load_project,persist_raw,safe_id
from app.reports import markdown
from data_engine.automatic_audit import ensure_audit,register_and_audit,compute_profile

def navigate(page):
    st.session_state['next_page']=page

def apply_roles(data, edited):
    roles=dict(zip(edited['column'],edited['role']))
    if roles!=data['roles']:
        data['roles']=roles
        if data.get('index_spec'): data['index_spec']['status']='stale'
    if 'confirmed' in edited:
        confirmations=dict(zip(edited['column'],edited['confirmed'].astype(bool)))
        data['role_confirmations']=confirmations
    if data.get('attribute_profile'):
        from core.attributes import record_attribute
        for c,r in roles.items():
            record_attribute(data,data['working']['column_ids'][c],'column_role',r,
                'USER_CONFIRMED' if data.get('role_confirmations',{}).get(c) else 'AUTO_CANDIDATE',
                'Manual mapping table',resolve=True)

@st.cache_data(show_spinner=False,max_entries=8)
def compute(raw,metadata,roles,config,project_id,dataset_id,code_version):
    return compute_profile(raw,metadata,roles,config,project_id,dataset_id)

def apply_brand_theme():
    logo_path=Path(__file__).parent.parent/'brand'/'ARC_Brand.svg'
    logo=base64.b64encode(logo_path.read_bytes()).decode('ascii')
    st.markdown(f"""
<style>
.stApp {{
  background-color: #101216;
  background-image: linear-gradient(rgba(16,18,22,.80),rgba(16,18,22,.80)), url("data:image/svg+xml;base64,{logo}");
  background-repeat: no-repeat;
  background-position: calc(50% + 9.5vw) calc(50% + 157px);
  background-size: cover;
  background-attachment: fixed;
}}
[data-testid="stAppViewContainer"] {{ background: transparent; }}
[data-testid="stHeader"] {{ background: rgba(16,18,22,.88); }}
[data-testid="stAlertContainer"] {{
  background-color: rgba(213,183,126,.14) !important;
  border: 1px solid rgba(213,183,126,.48) !important;
}}
[data-testid^="stAlertContent"] {{ color: #E6D6B6 !important; }}
[data-testid="stBaseButton-primary"] {{
  background-color: #D5B77E;
  border-color: #D5B77E;
  color: #171717;
}}
[data-testid="stBaseButton-primary"]:hover {{
  background-color: #E4C998;
  border-color: #E4C998;
}}
:focus-visible {{ outline-color: #D5B77E; }}
</style>
""",unsafe_allow_html=True)

def run():
    st.set_page_config(page_title='ARC — Analysis Routing Core',layout='wide')
    apply_brand_theme()
    st.title('ARC — Analysis Routing Core')
    st.subheader('공대생의 데이터분석 의사결정을 도와주는 아크투러스 분석 엔진')
    st.caption('v'+version()+' · 아크투러스 · 분석 경로 결정 엔진 · 개발 중 (정식 릴리스 전)')
    st.session_state.setdefault('projects',{})
    if 'next_page' in st.session_state:
        st.session_state['menu']=st.session_state.pop('next_page')
    if 'registration_notice' in st.session_state:
        st.success(st.session_state.pop('registration_notice'))
    for error in st.session_state.pop('registration_errors',[]): st.error(error)
    pid=st.sidebar.text_input('Project ID','LOCAL',key='pid',persist_state='session')
    try: safe_id(pid)
    except ValueError as exc: st.error(str(exc));return
    projects=st.session_state.projects
    if pid not in projects: projects[pid]={'purpose':'explore','datasets':{}}
    state=projects[pid]
    state['purpose']=st.sidebar.selectbox('분석 목적',['explore','detect','diagnose','quality','forecast','improve','modal'],index=['explore','detect','diagnose','quality','forecast','improve','modal'].index(state['purpose']),key='purpose_'+pid)
    if st.sidebar.button('프로젝트 상태 저장'):
        st.sidebar.success('Run '+save_project(pid,state))
    if st.sidebar.button('저장 상태 복원'):
        try: projects[pid]=load_project(pid);st.rerun()
        except (OSError,ValueError) as exc: st.sidebar.error(str(exc))
    st.session_state.setdefault('menu','Overview')
    page=st.segmented_control(
        'Workspace',
        ['Overview','Data Manager','Data Inspection','AI Index','Data Audit','General EDA','Physical Features','Analysis Evidence','Deep Routing','Decision Engine','Knowledge','Reports'],
        key='menu',required=True,width='stretch',wrap=False,
    ) or 'Overview'
    datasets=state['datasets']
    selection_key='selected_dataset_'+pid
    pending=st.session_state.pop('pending_dataset',None)
    if pending and pending[0]==pid and pending[1] in datasets:
        st.session_state[selection_key]=pending[1]
    if datasets and st.session_state.get(selection_key) not in datasets:
        st.session_state[selection_key]=next(iter(datasets))
    did=st.sidebar.selectbox('Dataset',list(datasets),format_func=lambda x:datasets[x]['metadata']['filename'],key=selection_key) if datasets else None
    data=datasets.get(did)
    if data:
        ensure_audit(data,pid,did,state['purpose'])
        audit_state=data.get('audit_state',{})
        if audit_state.get('status')=='failed': st.error(audit_state.get('message','')+' '+audit_state.get('error',''))
        elif audit_state.get('status') in ['saved_result','source_required']: st.info(audit_state.get('message',''))
    profile=data.get('profile') if data else None
    if page=='Overview':
        a,b,c=st.columns(3)
        a.metric('프로젝트',pid);b.metric('등록 Dataset',len(datasets));c.metric('현재 단계','감사 완료' if profile else 'CSV 등록 / 감사')
        st.write('분석 목적: '+state['purpose'])
        st.write('마지막 감사: '+(profile['created_at'] if profile else '없음'))
        st.subheader('ARC-EXP-001 실행 결과')
        exp001_result=Path(__file__).parent.parent/'docs'/'experiments'/'ARC-EXP-001'/'RESULT.md'
        if exp001_result.is_file():
            st.markdown(exp001_result.read_text(encoding='utf-8'))
        st.info('다음 작업: '+('관측 단위·변수 의미·라벨 신뢰성을 검토하고 Decision Engine에서 전제를 확인하세요.' if profile else 'Data Manager에서 CSV를 등록하고 Data Audit를 실행하세요.'))
        if profile:
            st.write('해결할 데이터 문제');st.json(profile['quality_issues'],expanded=False)
            st.caption('고급 분석 후보는 Decision Engine에서 전제 조건을 충족한 뒤 검토합니다.')
    elif page=='Data Manager':
        st.header('CSV 등록')
        st.caption('파일당 50 MB, 분석 메모리 512 MB / 200만 행 제한. 파일은 자동 결합하지 않습니다.')
        enc=st.selectbox('Encoding',['auto','utf-8-sig','cp949','utf-16'])
        sep=st.selectbox('Separator',['auto',',',';','\t','|'])
        role=st.selectbox('Dataset 역할',DATASET_ROLES,index=DATASET_ROLES.index('Unknown'))
        uploads=st.file_uploader('CSV 파일',type=['csv'],accept_multiple_files=True)
        st.caption('파일 등록 → 기본 감사 자동 실행 → 결과 확인. README와 AI 연결은 선택 사항입니다.')
        save=st.checkbox('등록할 원본 CSV를 프로젝트 폴더에 저장',False)
        if st.button('등록 및 자동 감사',disabled=not bool(uploads),type='primary'):
            selected=None
            statuses=[]
            errors=[]
            for f in uploads or []:
                try:
                    raw=f.getvalue()
                    with st.spinner(f.name+' 기본 감사 중…'):
                        selected,status=register_and_audit(datasets,f.name,raw,pid,state['purpose'],role,enc,sep)
                    if save: persist_raw(pid,selected,raw)
                    statuses.append(f.name+': '+{'registered':'등록 완료','duplicate':'기존 Dataset 선택','reattached':'원본 재연결 완료'}[status])
                except (ValueError,KeyError) as exc:
                    errors.append(f.name+': '+str(exc));st.error(errors[-1])
            if selected is not None:
                # This selector already rendered; queue its value for the next rerun.
                st.session_state['pending_dataset']=(pid,selected)
                st.session_state['registration_notice']=' / '.join(statuses)+' — 기본 감사 결과를 확인하세요.'
                navigate('Data Audit')
                st.session_state['registration_errors']=errors
                st.rerun()
        if data:
            st.json(data['metadata'])
            selected_role=st.selectbox('선택 Dataset 역할',DATASET_ROLES,index=DATASET_ROLES.index(data['metadata'].get('role','Unknown')),key='role_'+did)
            if selected_role!=data['metadata'].get('role'):
                data['metadata'].update(role=selected_role,role_source='user' if selected_role!='Unknown' else 'unknown')
                ensure_audit(data,pid,did,state['purpose'])
            if st.button('선택한 Dataset 역할을 사용자 설정으로 확인',key='confirm_dataset_role_'+did):
                data['metadata'].update(role=selected_role,role_source='user' if selected_role!='Unknown' else 'unknown')
                ensure_audit(data,pid,did,state['purpose']);st.success('Dataset 역할을 반영했습니다.')
            if data.get('raw'):
                df=current_frame(data)
                st.dataframe(df.head(100),alt='CSV first 100 rows')
                st.button('README 연결 및 AI 인덱스 해석',on_click=navigate,args=('AI Index',),key='go_ai_'+did)
                from data_engine.semantics import role_proposals
                proposals=role_proposals(df)
                if data.get('role_inference_version')!='arc-0.0.1':
                    st.info('이 Dataset은 이전 분류 규칙으로 등록됐습니다. 최신 자동 후보를 적용한 뒤 역할을 검토하세요.')
                    if st.button('현재 기준의 자동 역할 후보로 갱신',key='refresh_roles_'+did):
                        data['roles']=infer_roles(df);data['role_confirmations']={};data['role_inference_version']='arc-0.0.1'
                        if data.get('index_spec'): data['index_spec']['status']='stale'
                        ensure_audit(data,pid,did,state['purpose'])
                        st.rerun()
                mapping=pd.DataFrame([{'column':c,'role':r,'confirmed':data.get('role_confirmations',{}).get(c,False),
                    'automatic_candidate':proposals[c]['role'],'basis':' / '.join(proposals[c]['basis']),
                    'uncertainty':proposals[c]['uncertainty']} for c,r in data['roles'].items()])
                editor_revision=hashlib.sha256(json.dumps(data['roles'],sort_keys=True).encode()).hexdigest()[:12]
                edited=st.data_editor(mapping,disabled=['column','automatic_candidate','basis','uncertainty'],column_config={'role':st.column_config.SelectboxColumn(options=ROLES)},hide_index=True,key='roles_'+did+'_'+editor_revision)
                if st.button('컬럼 역할 적용'):
                    apply_roles(data,edited);ensure_audit(data,pid,did,state['purpose']);st.success('컬럼 역할과 감사 결과를 갱신했습니다.')
                if st.button('다음 단계: 컬럼 역할 적용 후 Data Audit',type='primary'):
                    apply_roles(data,edited);ensure_audit(data,pid,did,state['purpose']);navigate('Data Audit');st.rerun()
                st.caption('역할은 후보입니다. 센서 단위·설치 위치·라벨 신뢰성은 UNKNOWN입니다.')
            else: st.info('복원한 감사 결과를 볼 수 있습니다. 재분석하려면 원본 CSV를 재등록하세요.')
    elif page=='AI Index':
        from app.ai_index import render
        render(data,did,pid,state['purpose'])
    elif page=='Data Inspection':
        from app.inspection_workspace import render
        render(data,pid,did,state['purpose'])
    elif page=='Data Audit':
        from app.audit_view import render
        render(data,pid,did,state['purpose'],render_profile)
    elif page=='General EDA':
        from app.exp001 import render_general_eda
        render_general_eda(data,pid,did)
    elif page=='Physical Features':
        from app.exp001 import render_physical_features
        render_physical_features(data,did)
    elif page=='Analysis Evidence':
        st.header('Analysis Evidence')
        if not data:
            st.info('Dataset을 먼저 등록하세요.')
        else:
            evidence=data.get('evidence_registry',[])
            st.metric('Evidence',len(evidence))
            if evidence: st.json(evidence)
            else: st.info('아직 생성된 Evidence가 없습니다.')
    elif page=='Deep Routing':
        from app.exp001 import render_routing
        render_routing(data,state['purpose'],did)
    elif page=='Decision Engine':
        if data and data.get('audit_state',{}).get('status') in {'failed','saved_result','source_required'}:
            st.info('최신 입력에 대한 감사가 준비되지 않았습니다. Data Audit에서 설정 또는 원본 연결을 확인하세요.');return
        st.caption('감사 결과는 신규 Dataset으로 주입합니다. 수동 상태는 이 브라우저 탭에 임시 보관합니다. 영구 보관은 iframe의 JSON 저장 버튼을 사용하세요.')
        st.iframe(build_html(profile,context_key=pid+'/'+str(did)),height=1200)
    elif page=='Knowledge':
        from core.registry_loader import load_registry
        kb=load_registry();st.metric('Methods',len(kb['methods']));st.metric('Conditions',len(kb['conditions']))
        term=st.text_input('지식 검색')
        st.dataframe(pd.DataFrame([{'id':m['id'],'name':m['name']} for m in kb['methods'] if term.lower() in (m['id']+m['name']).lower()]),alt='Knowledge methods')
        st.divider()
        from app.expert_system import render
        render()
    elif page=='Reports':
        if not profile: st.info('감사를 먼저 실행하세요.');return
        st.download_button('JSON 보고서',safe_json(profile),'audit.json','application/json')
        st.download_button('CSV 요약',pd.DataFrame(profile['columns']).to_csv(index=False).encode('utf-8-sig'),'audit_summary.csv','text/csv')
        st.download_button('Markdown 보고서',markdown(profile),'audit.md','text/markdown')
        st.markdown(markdown(profile))

def render_profile(p,data):
    structure=p.get('data_structure',{})
    temporal=structure.get('time_based',bool(p['timestamp_column']))
    a,b,c=st.columns(3);a.metric('Rows',p['row_count']);b.metric('Columns',p['column_count']);c.metric('데이터 구조',structure.get('name','미확인'))
    if temporal:
        a,b=st.columns(2);a.metric('Stored fs Hz',p['stored_sampling_hz']);b.metric('Segments',p['segment_count'])
        st.warning('저장 주파수 ≠ 센서 취득주파수. 시간 단위·등간격·센서 대역을 별도로 확인하세요.')
    elif structure.get('time_status')=='unknown': st.info('시간 기반 여부 또는 시간축이 미확인입니다. 우선 품질·변수 분포·라벨 감사를 진행합니다.')
    else: st.info('정형 데이터 경로: 결측·중복·변수 분포·라벨 감사. fs·Nyquist·시간 Segment는 적용하지 않습니다.')
    lab=p.get('label_audit',{})
    if lab:
        st.write('Dataset 역할: '+p['dataset_role']['effective_value']+' / 출처: '+p['dataset_role']['effective_source'])
        if p['dataset_role'].get('conflict'): st.warning('사용자 Dataset 역할과 확인된 라벨 분포가 다릅니다. 자동 수정하지 않았으므로 역할을 검토하세요.')
        st.write('목표 라벨: '+str(lab['target'] or '미확인')+' · 라벨 신뢰성: '+('사용자 확인' if lab['label_trusted'] else '미확인'))
        distribution=[{'column':r['column'],'usage':r['usage'],'value':v,'count':count,'ratio':count/p['row_count']} for r in lab['distributions'] for v,count in r['counts'].items()]
        if distribution: st.dataframe(pd.DataFrame(distribution),alt='Target and auxiliary label distributions')
        if lab['disagreement']['status']=='computed':
            st.write('전체 라벨과 보조 라벨 OR 불일치: '+str(lab['disagreement']['count'])+'행 (원본 수정 없음)')
            st.write('보조 라벨 중복 발생: '+str(lab['multi_label_rows'])+'행')
        st.caption('일반 입력 Feature에서 제외: '+', '.join(p.get('excluded_features',[])))
    if structure:
        st.write('현재 실행 가능: '+' / '.join(structure['available_now']))
        st.write('다음 검토: '+' / '.join(structure['recommended_review']))
        st.caption('후속 구현: '+' / '.join(structure['future_implementation']))
    table=pd.DataFrame(p['columns']);st.dataframe(table,alt='Column quality and types')
    st.bar_chart(table.set_index('column')['missing_ratio'],alt='Missing ratio by column')
    if temporal:
        st.json(p['sampling'],expanded=False);st.json(p['timestamp'],expanded=False)
    hist=p['sampling'].get('dt_histogram',{})
    if hist.get('counts'):
        st.bar_chart(pd.DataFrame({'dt_sec':hist['edges'][:-1],'count':hist['counts']}),x='dt_sec',y='count',alt='Positive timestamp interval histogram')
    if p['segments']:
        seg=pd.DataFrame(p['segments']);st.dataframe(seg,alt='Continuous segments')
        st.bar_chart(seg.set_index('segment_id')['samples'],alt='Segment sample counts')
        if p['sampling']['gap_locations']: st.scatter_chart(pd.DataFrame(p['sampling']['gap_locations']),x='row',y='duration_sec',alt='Gap locations and duration')
    st.dataframe(pd.DataFrame(p['descriptive']).T,alt='Sensor descriptive statistics')
    st.caption('표본 표준편차·분산 ddof=1; 모집단 ddof=0. AC RMS는 평균 제거 RMS. 극단값은 오류·고장 확정이 아닙니다.')
    if not data.get('raw'): return
    df=current_frame(data)
    signals=p['signal_columns']
    if signals:
        sensor=st.selectbox('수치 변수 보기',signals)
        numeric=pd.to_numeric(df[sensor],errors='coerce').replace([float('inf'),float('-inf')],float('nan'))
        # Display only: original audit always uses all rows; each segment has its own line.
        points=[]
        for seg in p['segments'] or [{'start_row':0,'samples':len(df),'segment_id':0}]:
            start=seg['start_row'];stop=start+seg['samples'];step=max(1,(stop-start)//2000)
            points.extend({'row':i,'value':numeric.iloc[i],'segment':str(seg['segment_id'])} for i in range(start,stop,step))
        display=pd.DataFrame(points)
        if temporal and p['segments']:
            st.altair_chart(alt.Chart(display).mark_line().encode(x='row:Q',y='value:Q',detail='segment:N'),alt='Trend split at segment boundaries')
        else:
            st.altair_chart(alt.Chart(display).mark_point().encode(x=alt.X('row:Q',title='행 번호 (시간 아님)'),y='value:Q'),alt='Values by row position, not a time series')
        hist=pd.DataFrame({'value':numeric.dropna().iloc[::max(1,len(numeric)//10000)]})
        st.altair_chart(alt.Chart(hist).mark_bar().encode(x=alt.X('value:Q',bin=alt.Bin(maxbins=40)),y='count()'),alt='Display sample histogram')
        st.altair_chart(alt.Chart(hist).mark_boxplot().encode(y='value:Q'),alt='Display sample boxplot')
        st.caption('그래프만 표시용 샘플링; 감사 계산은 전체 행 사용. 상관관계는 인과관계가 아닙니다.')
        st.dataframe(df[signals].apply(pd.to_numeric,errors='coerce').corr(),alt='Sensor correlation matrix')
