"""Explicit row semantics and label confirmation; no model training."""
import streamlit as st
from data_engine.semantics import STRUCTURES,LABELS,token

def controls(data,frame,key):
    settings=data.get('semantic_settings',{})
    with st.expander('확인 필요 항목 수정 · 관측 단위와 라벨',expanded=False):
        kind=st.selectbox('데이터 구조',['auto']+list(STRUCTURES),format_func=lambda x:'자동 후보' if x=='auto' else STRUCTURES[x],
            index=(['auto']+list(STRUCTURES)).index(settings.get('data_structure','auto')),key='structure_'+key,persist_state='session')
        labels=[c for c in frame if data['roles'][c] in LABELS]
        candidates=[c for c in labels if data['roles'][c]=='Target Label']
        initial=settings.get('target_label',candidates[0] if len(candidates)==1 else labels[0] if len(labels)==1 else None)
        options=['없음']+labels
        target=st.selectbox('목표 라벨',options,index=options.index(initial) if initial in options else 0,key='target_label_'+key,persist_state='session')
        auxiliary=st.multiselect('보조 고장 라벨 (입력 Feature에서 제외)',[c for c in labels if c!=target],
            default=[c for c in settings.get('auxiliary_labels',labels) if c!=target and c in labels],key='aux_'+key,persist_state='session')
        values=list(dict.fromkeys(frame[target].map(token))) if target!='없음' else []
        normal=st.multiselect('정상으로 해석할 값',values,default=[v for v in settings.get('normal_label_values',[]) if v in values],key='normal_values_'+key,persist_state='session')
        abnormal=st.multiselect('고장/이상으로 해석할 값',values,default=[v for v in settings.get('abnormal_label_values',[]) if v in values],key='abnormal_values_'+key,persist_state='session')
        confirmed=st.checkbox('위 정상·고장 값의 의미를 문서/사용자로 확인함',value=settings.get('label_meanings_confirmed',False),key='label_meanings_'+key,persist_state='session')
        trusted=st.checkbox('라벨 출처와 신뢰성을 확인함',value=settings.get('label_trusted',False),key='label_trust_'+key,persist_state='session')
        st.caption('이진값만으로 센서·라벨을 확정하지 않습니다. 불일치는 수정하지 않으며, 자동 Dataset 역할은 의미·신뢰성 확인 후에만 확정합니다.')
    selected_target=None if target=='없음' else target
    source='user' if confirmed or selected_target!=initial else settings.get('target_label_source','candidate')
    result={'data_structure':kind,'target_label':selected_target,'target_label_source':source,'auxiliary_labels':auxiliary,
        'normal_label_values':normal,'abnormal_label_values':abnormal,'label_meanings_confirmed':confirmed,'label_trusted':trusted,
        'role_confirmations':data.get('role_confirmations',{})}
    if settings!=result and data.get('attribute_profile'):
        from core.attributes import capture_legacy_semantics
        capture_legacy_semantics(data,result)
    data['semantic_settings']=result
    return result
