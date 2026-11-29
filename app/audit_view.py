"""Results-first automatic audit screen."""
import pandas as pd
import streamlit as st
from data_engine.loader import read_csv
from data_engine.workspace import current_frame
from data_engine.automatic_audit import ensure_audit,default_config
from app.semantic_controls import controls

def render(data,pid,did,purpose,detail_renderer):
    if not data:
        st.info('Data Manager에서 CSV를 등록하면 기본 감사가 자동 실행됩니다.');return
    st.header('자동 감사 결과')
    profile=data.get('profile');state=data.get('audit_state',{})
    if profile:
        cols=st.columns(4)
        cols[0].metric('행 수',profile['row_count']);cols[1].metric('열 수',profile['column_count'])
        cols[2].metric('구조 후보',profile.get('data_structure',{}).get('name','미확인'))
        cols[3].metric('확인 필요',len(state.get('questions',[])))
        if state.get('status') not in {'failed','saved_result','source_required'}:
            st.success('기본 감사 완료. 의미가 미확인인 항목도 나머지 검사를 막지 않습니다.')
        st.caption('마지막 감사: '+profile['created_at']+' · 메뉴 이동으로 다시 계산하지 않습니다.')
        quality=[{'항목':'결측 셀','개수':sum(c['missing_count'] for c in profile['columns'])},
            {'항목':'중복 행','개수':profile['duplicate_rows']},
            {'항목':'무한대 셀','개수':sum(c['inf_count'] for c in profile['columns'])}]
        st.dataframe(pd.DataFrame(quality),hide_index=True,alt='Automatic quality summary')
        if profile.get('review_items'):
            st.dataframe(pd.DataFrame(profile['review_items']),hide_index=True,alt='Review and unknown items independent of quality errors')
        if profile.get('attribute_summary',{}).get('unknown_count'):
            st.info('미확인 속성 '+str(profile['attribute_summary']['unknown_count'])+'개 — 필요한 항목만 확인해도 검사를 계속할 수 있습니다.')
        st.button('원본 위치 조회 · 속성 · 전처리',on_click=lambda:st.session_state.update(next_page='Data Inspection'))
        label=profile.get('label_audit',{})
        if label.get('target'):
            st.write('목표 라벨 후보: '+label['target'])
            rows=[{'값':v,'행 수':count,'비율':count/profile['row_count']} for entry in label['distributions'] if entry['column']==label['target'] for v,count in entry['counts'].items()]
            st.dataframe(pd.DataFrame(rows),hide_index=True,alt='Automatically audited target distribution')
            disagreement=label.get('disagreement',{})
            if disagreement.get('status')=='computed': st.write('목표와 보조 라벨 OR 불일치: '+str(disagreement['count'])+'행 · 원본 수정 없음')
        st.write('다음 작업: '+' / '.join(profile.get('data_structure',{}).get('recommended_review',[])))
        pending=state.get('questions',[])
        if pending:
            st.markdown('**확인이 필요한 항목**')
            for question in pending: st.markdown('- '+question['text'])
        st.button('다음 단계: Decision Engine',on_click=lambda:st.session_state.update(next_page='Decision Engine'),type='primary',disabled=state.get('status') in {'failed','saved_result'})
        st.button('보고서 보기',on_click=lambda:st.session_state.update(next_page='Reports'))
    if not data.get('raw') and not data.get('working'):
        st.info('보관된 결과를 볼 수 있습니다. 설정을 바꾸려면 원본 CSV를 다시 등록하세요.');return
    frame=current_frame(data)
    cfg=default_config(data,purpose)
    if data.get('working'):
        revision=(data['working']['version'],data.get('attribute_profile',{}).get('version',0))
        marker='inspection_controls_revision_'+pid+'_'+did
        if st.session_state.get(marker)!=revision:
            # A previous widget value must not silently undo a reviewed profile or unit conversion.
            for prefix in ['structure_','target_label_','aux_','normal_values_','abnormal_values_','label_meanings_','label_trust_']:
                st.session_state.pop(prefix+pid+'_'+did,None)
            st.session_state['tc_'+did]=cfg['timestamp_column'] or '없음'
            st.session_state['unit_'+did]=cfg['timestamp_unit']
            for prefix in ['mode_','split_','gap_','abs_','jitter_','target_','boundaries_']:
                st.session_state.pop(prefix+did,None)
            st.session_state[marker]=revision
    controls(data,frame,pid+'_'+did)
    with st.expander('시간축·Gap 상세 설정',expanded=False):
        options=['없음']+list(frame.columns)
        revision=(data.get('index_spec') or {}).get('provenance',{}).get('applied_at')
        marker='ai_defaults_'+pid+'_'+did
        if revision and st.session_state.get(marker)!=revision:
            st.session_state['tc_'+did]=cfg['timestamp_column'] or '없음'
            st.session_state['unit_'+did]=cfg['timestamp_unit']
            st.session_state[marker]=revision
        st.session_state.setdefault('tc_'+did,cfg['timestamp_column'] or '없음')
        tc=st.selectbox('Timestamp 컬럼',options,key='tc_'+did,persist_state='session')
        settings={'timestamp_column':None if tc=='없음' else tc}
        if tc!='없음':
            st.session_state.setdefault('unit_'+did,cfg['timestamp_unit'])
            settings['timestamp_unit']=st.selectbox('숫자 Timestamp 단위',['unknown','s','ms','us','ns'],key='unit_'+did,persist_state='session')
            settings['timestamp_mode']=st.selectbox('시간 표현',['datetime','elapsed','unix'],index=['datetime','elapsed','unix'].index(cfg['timestamp_mode']),key='mode_'+did,persist_state='session')
            split=st.selectbox('별도 시간 컬럼 (날짜/시간 분리형)',options,index=options.index(cfg['time_column']) if cfg['time_column'] in options else 0,key='split_'+did,persist_state='session')
            settings['time_column']=None if split=='없음' else split
            settings['gap_multiplier']=st.number_input('Gap 배율 (프로젝트 탐색 설정)',min_value=1.01,value=cfg['gap_multiplier'],key='gap_'+did,persist_state='session')
            absolute=st.number_input('절대 Gap 초 (0이면 배율 사용)',min_value=0.,value=cfg['gap_seconds'] or 0.,key='abs_'+did,persist_state='session')
            settings['gap_seconds']=absolute or None
            settings['jitter_ratio']=st.number_input('Jitter 허용 비율',min_value=0.,max_value=1.,value=cfg['jitter_ratio'],key='jitter_'+did,persist_state='session')
            target=st.number_input('목표 주파수 Hz (0이면 미지정)',min_value=0.,value=cfg['target_hz'] or 0.,key='target_'+did,persist_state='session')
            settings['target_hz']=target or None
            settings['boundary_columns']=st.multiselect('추가 Segment 경계 컬럼',list(frame.columns),default=cfg['boundary_columns'],key='boundaries_'+did,persist_state='session')
        else: st.caption('시간 없음: 시간 간격·fs를 추정하지 않고 정형 데이터 감사를 완료합니다.')
    data.setdefault('audit_settings',{}).update(settings)
    if ensure_audit(data,pid,did,purpose): st.rerun()
    if st.checkbox('상세 통계·그래프 표시',False,key='audit_details_'+did):
        if data.get('profile'): detail_renderer(data['profile'],data)
    with st.expander('검사 다시 실행',expanded=False):
        st.caption('일반적인 설정 변경은 자동 반영됩니다. 아래 버튼은 전체 감사를 명시적으로 다시 실행할 때만 사용하세요.')
        if st.button('기본 감사 다시 실행',key='audit_force_'+did):
            ensure_audit(data,pid,did,purpose,force=True);st.rerun()
