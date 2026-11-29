"""Human-readable audit summary. Full details remain in the separate JSON export."""
import math

def cell(value):
    if value is None: return '미확인'
    if isinstance(value,bool): return '예' if value else '아니오'
    if isinstance(value,float): value=f'{value:.6g}' if math.isfinite(value) else '미확인'
    return str(value).replace('|','\\|').replace('\r',' ').replace('\n',' / ').replace('<','&lt;').replace('>','&gt;')

def table(headers,rows):
    return '\n'.join(['| '+' | '.join(map(cell,headers))+' |','| '+' | '.join(['---']*len(headers))+' |']+
        ['| '+' | '.join(map(cell,row))+' |' for row in rows])

def markdown(p):
    s=p.get('data_structure',{});l=p.get('label_audit',{});temporal=s.get('time_based',bool(p['timestamp_column']))
    role=p.get('dataset_role',{});d=l.get('disagreement',{})
    parts=['# ARC Data Audit Report',f"ARC **{p['app_version']}** · {cell(p['created_at'])}",'## 핵심 결과',
        table(['항목','결과'],[
            ['파일',p['source_file']],['프로젝트 / Dataset',p['project_id']+' / '+p['dataset_id']],
            ['행 / 열',f"{p['row_count']:,} / {p['column_count']}"],['구조',s.get('name','미확인')],
            ['Dataset 역할',role.get('effective_value',p['file_metadata'].get('role','Unknown'))],
            ['역할 출처',role.get('effective_source','미확인')],['사용자 / 자동 역할',str(role.get('user_value','Unknown'))+' / '+str(role.get('automatic_value','Unknown'))],
            ['역할 충돌',role.get('conflict',False)],['목표 라벨',l.get('target',p['label_column'])],
            ['라벨 의미 / 신뢰성','확인' if l.get('label_trusted') else '미확인'],
            ['전체 행 중복',p['duplicate_rows']],['결측 셀',sum(c['missing_count'] for c in p['columns'])],
            ['무한대 셀',sum(c['inf_count'] for c in p['columns'])],
            ['라벨 OR 불일치',d.get('count') if d.get('status')=='computed' else '적용 불가' if not l.get('target') else '정보 미확인']]),
        '## 데이터 구조와 실행 범위',
        table(['구분','내용'],[['구조 판단 출처',s.get('source','미확인')],['근거',s.get('basis','미확인')],
            ['현재 실행 가능',' / '.join(s.get('available_now',['품질·기술통계 감사']))],
            ['다음 검토',' / '.join(s.get('recommended_review',[]))],
            ['후속 버전 구현',' / '.join(s.get('future_implementation',['머신러닝·DSP']))]]),
        '## 컬럼 역할 및 품질',
        table(['컬럼','선택 역할','상태','타입','고유값','결측','결측률','Inf','수치변환 실패','근거 / 불확실성'],[
            [c['column'],c['role'],c.get('role_status','candidate'),c['dtype'],c['unique'],c['missing_count'],c['missing_ratio'],c['inf_count'],
             c['numeric_conversion_failures'] if c['role']=='Numeric Signal' else '적용 불가',' / '.join(c.get('role_basis',[]))+' / '+c.get('role_uncertainty','')] for c in p['columns']]),
        '자동 후보는 확정된 의미가 아닙니다. ID 및 모든 목표·보조 라벨은 일반 입력 Feature에서 제외합니다.',
        '## 입력 Feature 및 누수 검토',
        table(['항목','컬럼'],[['입력 후보',', '.join(p.get('feature_columns',p['signal_columns']))],['제외',', '.join(p.get('excluded_features',[]))]]),
        '목표/보조 라벨을 설명변수로 재사용하지 않습니다. 제품·설비·Lot·반복 측정의 그룹 누수와 관측 시점은 추가 확인이 필요합니다.',
        '## Label Audit']
    if l.get('distributions'):
        parts.append(table(['컬럼','용도','값','행 수','비율'],[
            [entry['column'],entry['usage'],value,count,count/p['row_count']] for entry in l['distributions'] for value,count in entry['counts'].items()]))
        parts.append(table(['라벨','소수 클래스 비율','다수/소수 비','불균형 후보'],[
            [x['column'],x['minority_ratio'],x['majority_to_minority_ratio'],x['imbalance_candidate']] for x in l['distributions']]))
        parts.append(f"불균형 후보 기준: 소수 클래스 비율 < {p['audit_config'].get('imbalance_ratio',.1):g} (프로젝트 탐색 설정, 보편적 표준 아님).")
        parts.append(table(['항목','결과'],[['정상 행 (의미 확인 후)',l['normal_rows']],['고장 행 (의미 확인 후)',l['abnormal_rows']],
            ['의미 미매핑 행',l['unmapped_rows']],['복수 보조 라벨이 1인 행',l['multi_label_rows']],
            ['목표 ≠ OR(보조) 행',d.get('count')],['비교에서 결측 제외',d.get('excluded_missing_rows')]]))
        if d.get('status')=='computed':
            parts.append(table(['불일치 방향','행 수'],[['목표=1, 보조 모두=0',d['target_one_without_auxiliary']],['목표=0, 보조 하나 이상=1',d['auxiliary_one_without_target']]]))
            parts.append('불일치 행 위치 (0부터, 최대 30개): '+', '.join(map(str,d['rows'][:30])))
        if l['overlap']: parts.append(table(['보조 라벨 A','보조 라벨 B','둘 다 1인 행'],[[x['label_a'],x['label_b'],x['both_one_count']] for x in l['overlap']]))
        parts.append('1값 비교는 이진 구조 검사입니다. 정상·고장 의미 또는 라벨 신뢰성을 자동 확정하거나 불일치를 수정하지 않습니다.')
    else: parts.append('라벨 감사: **적용 불가 — 라벨로 지정된 컬럼 없음**. 지도학습 가능성은 미확인입니다.')
    parts.append('## 시간축 · 샘플링 · Segment')
    if s.get('time_status')=='unknown':
        parts.append('**정보 미확인:** 시간 기반 여부 또는 시간축·단위가 확인되지 않았습니다. 행 번호로 fs·시간 간격을 추정하지 않습니다.')
    elif not temporal:
        parts.append('**적용 불가:** 현재 관측 단위는 시간 기반 분석 경로가 아닙니다. 행 번호를 실제 시간 간격으로 간주하지 않습니다. fs·Nyquist·시간 Segment를 계산하지 않았습니다.')
    else:
        parts.append(table(['항목','결과'],[['시간 컬럼',p['timestamp_column']],['저장 fs (Hz)',p['stored_sampling_hz']],['센서 취득 fs (Hz)',p['sensor_sampling_hz']],
            ['시간 파싱 실패',p['timestamp'].get('unparseable')],['시간 역전',p['timestamp'].get('time_reversals')],
            ['시간 중복',p['timestamp'].get('duplicate_timestamp_rows')],['Gap 기준 초',p['sampling'].get('gap_threshold_sec')],
            ['Segment 수',p['segment_count']],['최대 연속 샘플',p['max_segment_samples']],['최대 Timestamp span 초',p['max_segment_span_sec']],
            ['Nyquist (수학적 상한 Hz)',p['analysis_limits']['nyquist_hz']],['최대 구간 DFT grid Hz',p['analysis_limits']['dft_grid_max_segment_hz']]]))
        parts.append('미확인 값은 0이 아닙니다. Timestamp span과 N/fs는 다릅니다. 저장 fs로 센서 취득주파수·물리 대역·FFT 가능성을 확정하지 않습니다.')
        if p['segments']:
            parts.append(table(['Segment','시작 행','샘플 수','Timestamp span 초','N/fs 초'],[[x['segment_id'],x['start_row'],x['samples'],x['timestamp_span_sec'],x['dft_record_sec']] for x in p['segments'][:30]]))
            parts.append('Segment 표는 최대 30개만 표시하며 전체 목록은 JSON에 포함합니다.')
    parts+=['## 수치 변수 기술통계',table(['컬럼','유효 수','평균','중앙값','표본 표준편차','최소','최대','Q1','Q3','RMS','AC RMS'],[
        [name,v['count'],v['mean'],v['median'],v['std_sample_ddof1'],v['min'],v['max'],v['q1'],v['q3'],v['rms'],v['ac_rms']] for name,v in p['descriptive'].items()]),
        '표본 표준편차/분산: ddof=1. 모집단 표준편차: ddof=0. AC RMS는 평균 제거 RMS입니다. 비시계열의 RMS를 진동 세기나 주파수 분석 결과로 해석하지 않습니다.',
        '## 정보 미확인 및 처리 제안','\n'.join('- '+cell(x) for x in p['unknown_information']),
        '- 결측·극단값 원인을 확인한 후 별도 사본에서 처리합니다. 자동 삭제·보간·정렬·라벨 수정은 수행하지 않았습니다.',
        '## 설정 및 출처',table(['항목','값'],[['원본 SHA-256',p['source_sha256']],['인코딩',p['file_metadata'].get('encoding')],
            ['구분자',repr(p['file_metadata'].get('separator'))],['전체 데이터 메모리 bytes',p['memory_bytes']],['감사 방법',p['evidence']['method']],['버전',p['app_version']]])]
    interpretation=p.get('index_interpretation')
    automatic=p.get('automatic_audit')
    if automatic:
        parts+=['## 자동 감사 상태',table(['항목','결과'],[['상태',automatic['status']],['실행 범위',automatic['mode']],['계산 시간 초',automatic['duration_seconds']]])]
        parts+=['\n'.join('- '+cell(q['text']) for q in automatic.get('questions',[])) or '추가 확인 질문 없음.']
    if interpretation: parts+=['## AI 데이터 해석 명세',table(['항목','내용'],[['상태',interpretation['status']],['물리 검증',interpretation.get('physical_verification','unknown')],['출처 모델',interpretation.get('provenance',{}).get('model')]])]
    if p.get('workspace_identity'):
        ident=p['workspace_identity']
        parts.insert(3,table(['현재 데이터 계층','데이터 버전','속성 버전','결과 상태'],[[
            'Working Dataset' if ident['data_version'] else '원본에서 읽은 작업 사본',ident['data_version'],ident['attribute_version'],p.get('result_status','unknown')]]))
    if p.get('checks'):
        parts+=['## 검사 상태 및 검토 사항',table(['검사','상태','컬럼','건수','비율','기준','다음 행동'],[
            [x['kind'],x['status'],x['column'],x['count'],x['ratio'],x['criterion'],x['next_action']] for x in p['checks']]),
            'REVIEW·INFO는 품질 오류와 다릅니다. Data Explorer에서 검사 항목을 선택하면 원본 레코드 ID와 현재 위치를 연결해 조회할 수 있습니다. JSON의 row_identity로 정렬·삭제 이후에도 원본 위치를 추적합니다.']
    parts.append('상세 통계·라벨 불일치 전체 위치·모든 Segment·분석 설정·출처 명세는 별도의 **JSON 보고서**로 저장할 수 있습니다.')
    return '\n\n'.join(parts)+'\n'
