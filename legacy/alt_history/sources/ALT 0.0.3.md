# 제조데이터 의사결정 시스템

> **질문에 답하면 선택된 경로와 지금 할 작업 하나가 나타납니다.** 처음에는 새 프로젝트 또는 현재 KAMP 자료로 시작하세요.
> 작업·검증·조치는 **세부 조건 선택·체크·확인된 숫자**로 기록합니다. 직접 서술은 선택입니다.
> 전체 117개 방법·공통 조건·계산기는 아래 **전문가 보기**에 있습니다.
> Obsidian에서 **Dataview → Enable JavaScript Queries**를 켜세요. 이 노트 하나로 실행됩니다.
> 입력과 진행 기록은 메모리에만 있습니다. **노트 재열기·Dataview 재실행 시 초기화될 수 있으므로 JSON을 직접 복사해 보관**하세요.
> CSV 자동 분석 도구가 아닌 **분석 설계·판단 도구**입니다. KAMP 초기값은 첨부 파일을 별도로 재계산해 넣었습니다.

```dataviewjs
// EDSS 1.2.1 · offline, in-memory only. No vault writes.
const KB = /* EDSS_KB_BEGIN */ {
  "schemaVersion": 1,
  "version": "1.2.1",
  "created": "2026-11-28",
  "config": {
    "defaultPreset": "kamp",
    "pageSize": 20,
    "defaultGate": "G02",
    "noteLinks": {
      "S05": "FFT",
      "S07": "PSD",
      "S03": "ACF",
      "V01": "강제진동",
      "V04": "모드해석",
      "Q02": "I-MR 관리도",
      "Q06": "EWMA",
      "T02": "가설검정",
      "I01": "DMAIC"
    },
    "statusLabels": {
      "ready": "적용 가능",
      "conditional": "조건부 적용",
      "unknown": "추가 정보 필요",
      "blocked": "적용 불가",
      "na": "해당 없음"
    },
    "compatibleVersions": [
      "1.0.0",
      "1.1.0",
      "1.2.0"
    ],
    "defaultView": "guided",
    "recordMode": "structured"
  },
  "groups": [
    {
      "id": "project",
      "name": "프로젝트 기본 정보"
    },
    {
      "id": "problem",
      "name": "문제 정의"
    },
    {
      "id": "data",
      "name": "데이터 구조"
    },
    {
      "id": "quality",
      "name": "데이터 품질"
    },
    {
      "id": "physical",
      "name": "물리적 조건"
    },
    {
      "id": "model",
      "name": "구조 모델"
    },
    {
      "id": "excitation",
      "name": "가진 조건"
    },
    {
      "id": "measurement",
      "name": "측정 조건"
    },
    {
      "id": "dsp",
      "name": "DSP 분석 조건"
    },
    {
      "id": "stats",
      "name": "통계적 조건"
    },
    {
      "id": "sqc",
      "name": "SQC 및 6시그마 조건"
    },
    {
      "id": "validation",
      "name": "모델 검증 조건"
    },
    {
      "id": "calc_dsp",
      "name": "계산기 · DSP"
    },
    {
      "id": "calc_vib",
      "name": "계산기 · 진동"
    },
    {
      "id": "calc_stats",
      "name": "계산기 · 통계"
    },
    {
      "id": "calc_sqc",
      "name": "계산기 · SQC"
    },
    {
      "id": "calc_perf",
      "name": "계산기 · 성능"
    }
  ],
  "conditions": [
    {
      "id": "project_name",
      "name": "프로젝트명",
      "domain": "project",
      "inputType": "text",
      "description": "예: 펌프 운전상태 감시",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "asset",
      "name": "설비·공정 대상",
      "domain": "project",
      "inputType": "text",
      "description": "예: 유압식 파인블랭킹 프레스",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "goal",
      "name": "주된 분석 목적",
      "domain": "problem",
      "inputType": "select",
      "description": "우선순위와 목적별 해당 여부에 반영.",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "choices": [
        [
          "explore",
          "탐색·데이터 이해"
        ],
        [
          "detect",
          "이상탐지"
        ],
        [
          "diagnose",
          "고장진단"
        ],
        [
          "forecast",
          "미래 예측"
        ],
        [
          "quality",
          "제품 품질관리"
        ],
        [
          "improve",
          "공정 개선"
        ],
        [
          "modal",
          "진동·모드 특성"
        ]
      ]
    },
    {
      "id": "unit",
      "name": "분석·평가 단위",
      "domain": "problem",
      "inputType": "select",
      "description": "",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "choices": [
        [
          "row",
          "행"
        ],
        [
          "window",
          "윈도우"
        ],
        [
          "cycle",
          "사이클"
        ],
        [
          "segment",
          "Segment"
        ],
        [
          "event",
          "사건"
        ],
        [
          "lot",
          "Lot"
        ],
        [
          "asset",
          "설비"
        ]
      ]
    },
    {
      "id": "target_metric",
      "name": "목표 성능·비용",
      "domain": "problem",
      "inputType": "text",
      "description": "예: 시간당 오경보 1회 이하, 사건 검출 지연 2초",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "objective",
      "name": "목적·산출물 정의",
      "domain": "problem",
      "inputType": "tri",
      "description": "현상 탐색 / 고장 검증 / 제품 불량 예측의 경계",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "predict_future",
      "name": "미래 상태 예측 필요",
      "domain": "problem",
      "inputType": "tri",
      "description": "다음 구간 트렌드 예측",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "quality_goal",
      "name": "제품 품질 결론 필요",
      "domain": "problem",
      "inputType": "tri",
      "description": "제품 치수·불량률에 대한 결론",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "optimization",
      "name": "공정 최적화 필요",
      "domain": "problem",
      "inputType": "tri",
      "description": "제어변수 조정으로 CTQ 개선",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "rows",
      "name": "전체 행 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "normal_rows",
      "name": "정상 행 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "abnormal_rows",
      "name": "이상 행 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "normal_segments",
      "name": "정상 Segment 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "abnormal_segments",
      "name": "이상 Segment 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "assets",
      "name": "독립 설비 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "events",
      "name": "독립 고장 사건 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "channels",
      "name": "센서 채널 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "variables",
      "name": "전체 변수 수",
      "domain": "data",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "data_present",
      "name": "데이터 또는 조사자료 확보",
      "domain": "data",
      "inputType": "tri",
      "description": "값을 볼 수 있는 원본이 존재",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "numeric",
      "name": "수치형 측정값 존재",
      "domain": "data",
      "inputType": "tri",
      "description": "진동·전류·온도·치수",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "time_series",
      "name": "시간 의존 데이터",
      "domain": "data",
      "inputType": "tri",
      "description": "같은 설비의 반복 측정",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "multivariate",
      "name": "다변량 관측",
      "domain": "data",
      "inputType": "tri",
      "description": "같은 분석 단위에 둘 이상 수치 변수",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "periodic",
      "name": "반복구조 후보 존재",
      "domain": "data",
      "inputType": "tri",
      "description": "ACF·피크 간격에서 반복 후보 발견",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "labels",
      "name": "정상·이상 라벨 존재",
      "domain": "data",
      "inputType": "tri",
      "description": "CSV 상태 코드가 있으나 의미 검증은 별도",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "true_fault",
      "name": "실제 고장 유형·사건 라벨",
      "domain": "data",
      "inputType": "tri",
      "description": "정비기록과 연결해 고장 시각/유형 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "groups",
      "name": "시간·Lot·설비 그룹 식별",
      "domain": "data",
      "inputType": "tri",
      "description": "같은 그룹을 분할 양쪽에 섞지 않을 수 있음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "events_log",
      "name": "이벤트 로그 확보",
      "domain": "data",
      "inputType": "tri",
      "description": "알람 시작·복구·운전모드 전환",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "rul_history",
      "name": "수명·중도절단 이력 확보",
      "domain": "data",
      "inputType": "tri",
      "description": "고장까지의 추적 또는 검열 정보",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "enough_events",
      "name": "독립 사건이 목적에 충분",
      "domain": "data",
      "inputType": "tri",
      "description": "목표 CI·검정력·희귀 고장 대표성 검토; 보편적 고정 수 없음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "timestamps",
      "name": "Full Datetime 확인",
      "domain": "quality",
      "inputType": "tri",
      "description": "날짜까지 포함, 시각 역전·중복 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "uniform",
      "name": "Segment 내부 균일 저장간격",
      "domain": "quality",
      "inputType": "tri",
      "description": "정상 dt=0.1초, Gap은 별도 분리",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "scipy_signal"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "gaps",
      "name": "Gap 또는 시간 단절 존재",
      "domain": "quality",
      "inputType": "tri",
      "description": "dt > 기준, 날짜·운전이력 변경",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "segmented",
      "name": "Gap 경계 처리 완료",
      "domain": "quality",
      "inputType": "tri",
      "description": "Gap을 넘어 rolling·FFT·cycle 계산하지 않음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "missing_checked",
      "name": "결측·중복 검사 완료",
      "domain": "quality",
      "inputType": "tri",
      "description": "수치 결측과 복제행을 별도로 집계",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "label_trusted",
      "name": "라벨의 의미 검증",
      "domain": "quality",
      "inputType": "tri",
      "description": "상태=1이 실제 고장인지, 행·구간 라벨인지 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "representative",
      "name": "목표 운전영역 대표",
      "domain": "quality",
      "inputType": "tri",
      "description": "날짜·레시피·부하·설비 모집단 포함",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "saturation_checked",
      "name": "포화·분해능 점검",
      "domain": "quality",
      "inputType": "tri",
      "description": "클리핑·값 반복·ADC 해상도·flatline 검토",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "drift_checked",
      "name": "센서 Drift 검토",
      "domain": "quality",
      "inputType": "tri",
      "description": "기준편차와 공정변화를 구분",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "regime_known",
      "name": "운전조건 또는 Regime 식별",
      "domain": "quality",
      "inputType": "tri",
      "description": "레시피·속도·부하 또는 통계적 후보; 후보는 물리모드 확정 아님",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "equipment_known",
      "name": "설비 종류 확인",
      "domain": "physical",
      "inputType": "tri",
      "description": "유압 프레스라는 제공 맥락",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "process_known",
      "name": "실제 공정 단계·순서 확인",
      "domain": "physical",
      "inputType": "tri",
      "description": "PLC·램 위치와 연결된 공정 흐름",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "sensor_location",
      "name": "센서 부착 위치 확인",
      "domain": "physical",
      "inputType": "tri",
      "description": "AI0=상부로 임의 해석하지 않음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "sensor_direction",
      "name": "측정 방향 확인",
      "domain": "physical",
      "inputType": "tri",
      "description": "방사·축·수직방향",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "units_known",
      "name": "물리량·측정 단위 확인",
      "domain": "physical",
      "inputType": "tri",
      "description": "가속도 m/s² / 속도 mm/s / 전류 A",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "rpm_known",
      "name": "실제 회전속도 확인",
      "domain": "physical",
      "inputType": "tri",
      "description": "운전 로그 또는 Tachometer",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "speed_variable",
      "name": "회전속도 변동 존재",
      "domain": "physical",
      "inputType": "tri",
      "description": "운전 중 RPM 변화",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "bearing_geometry",
      "name": "베어링 형상·모델 확인",
      "domain": "physical",
      "inputType": "tri",
      "description": "전동체 개수·피치 직경·접촉각",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "gear_teeth",
      "name": "기어 잇수·치합 구조 확인",
      "domain": "physical",
      "inputType": "tri",
      "description": "잇수와 속도비",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "pressure_flow",
      "name": "압력·유량 또는 유체정보",
      "domain": "physical",
      "inputType": "tri",
      "description": "캐비테이션 검증에 압력·흡입 조건 등 필요",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "quality_data",
      "name": "제품 품질 데이터 연결",
      "domain": "physical",
      "inputType": "tri",
      "description": "같은 제품·Lot과 센서 구간 매칭",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "controls",
      "name": "제어변수·조건 정보",
      "domain": "physical",
      "inputType": "tri",
      "description": "전류·전력값이 조작변수인지도 구분",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "geometry",
      "name": "형상·CAD 확보",
      "domain": "model",
      "inputType": "tri",
      "description": "실제 구조 또는 FE mesh",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "mass_model",
      "name": "질량 모델 확보",
      "domain": "model",
      "inputType": "tri",
      "description": "밀도·분포 또는 질량행렬 M",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "stiffness",
      "name": "강성 모델 확보",
      "domain": "model",
      "inputType": "tri",
      "description": "재료·접합을 반영한 K",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "boundary",
      "name": "경계조건 확보",
      "domain": "model",
      "inputType": "tri",
      "description": "볼트·지지·구속 모델",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "damping",
      "name": "감쇠 모델 확보",
      "domain": "model",
      "inputType": "tri",
      "description": "C 또는 식별한 감쇠비",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "linear",
      "name": "선형 근사 타당",
      "domain": "model",
      "inputType": "tri",
      "description": "분석 진폭 범위에서 근사",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "oma"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "time_invariant",
      "name": "시불변 근사 타당",
      "domain": "model",
      "inputType": "tri",
      "description": "측정 중 경계·조건 변동 미미",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "oma"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "sdof",
      "name": "1자유도 근사 타당",
      "domain": "model",
      "inputType": "tri",
      "description": "관심 대역에 지배 모드 하나",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "response_vibration",
      "name": "진동 응답 신호 확인",
      "domain": "model",
      "inputType": "tri",
      "description": "센서명만이 아니라 실제 응답 종류 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "spatial",
      "name": "관심 모드의 공간 관측성 확보",
      "domain": "model",
      "inputType": "tri",
      "description": "비절점 방향·충분한 측점·기준센서; 특정 최소 채널 수 고정 안 함",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "oma"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "model_validated",
      "name": "구조 모델 검증",
      "domain": "model",
      "inputType": "tri",
      "description": "측정·mesh 수렴·경계 민감도 비교",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "force_measured",
      "name": "가진력 직접 측정",
      "domain": "excitation",
      "inputType": "tri",
      "description": "계측 해머 / 로드셀; 전류값은 힘과 다름",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "oma"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "force_direction",
      "name": "가진 위치·방향 확인",
      "domain": "excitation",
      "inputType": "tri",
      "description": "입력 위치와 응답 위치의 정의",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "excites_modes",
      "name": "관심 모드 충분히 가진",
      "domain": "excitation",
      "inputType": "tri",
      "description": "관심 대역 가진과 응답 SNR 확보",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "ambient",
      "name": "OMA 가진 가정 검토",
      "domain": "excitation",
      "inputType": "tri",
      "description": "광대역 확률 가진·모드 관측성; 결정론적 회전피크 분리",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "oma"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "free_decay",
      "name": "자유감쇠 구간 확보",
      "domain": "excitation",
      "inputType": "tri",
      "description": "가진 종료 후 자유응답",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "impulse",
      "name": "충격·과도응답 구간",
      "domain": "excitation",
      "inputType": "tri",
      "description": "충격 시각과 응답 기록",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "intervention",
      "name": "개입·제어 가능",
      "domain": "excitation",
      "inputType": "tri",
      "description": "조건 변경 실험 수행 가능",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "intervention_results",
      "name": "개입 전후 효과 검증자료",
      "domain": "excitation",
      "inputType": "tri",
      "description": "사전 계획·대조·교란 검토·반복 실험",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "cause_validated",
      "name": "경쟁 가설 반증·원인 검증",
      "domain": "excitation",
      "inputType": "tri",
      "description": "점검·재현·개입으로 원인을 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "raw_waveform",
      "name": "원시 파형임을 확인",
      "domain": "measurement",
      "inputType": "tri",
      "description": "내부 RMS·저역처리·트렌드 저장과 구분",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "scipy_signal"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "aggregate_known",
      "name": "내부 집계·필터 정의 확인",
      "domain": "measurement",
      "inputType": "tri",
      "description": "RMS window·decimation·집계 의미 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "anti_alias",
      "name": "Anti-aliasing 적정성 확인",
      "domain": "measurement",
      "inputType": "tri",
      "description": "취득·다운샘플 이전 대역 제한 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "scipy_signal"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "sync",
      "name": "채널 동기화 확인",
      "domain": "measurement",
      "inputType": "tri",
      "description": "지연·시계·집계창 정렬 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "calibrated",
      "name": "센서 Calibration 확인",
      "domain": "measurement",
      "inputType": "tri",
      "description": "영점·감도·단위 변환 근거",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "snr",
      "name": "목표 대역 SNR 충분",
      "domain": "measurement",
      "inputType": "tri",
      "description": "추정하려는 피크·감쇠를 신뢰할 수준",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "tach",
      "name": "동기 Tachometer 또는 각도정보",
      "domain": "measurement",
      "inputType": "tri",
      "description": "시간에 대응되는 RPM/회전각",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "band_isolated",
      "name": "관심 대역 분리 가능",
      "domain": "measurement",
      "inputType": "tri",
      "description": "Envelope의 공진 대역을 샘플링으로 관측",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "scipy_signal"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "ms_quality",
      "name": "측정시스템 사용 적합",
      "domain": "measurement",
      "inputType": "tri",
      "description": "측정 반복성·정확도·분해능 검토",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "sensor_fs",
      "name": "원 센서 취득주파수",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "Hz",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "fs",
      "name": "CSV 저장 주파수",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "Hz",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "dt",
      "name": "저장 간격",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "s",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "n_min",
      "name": "최소 연속 샘플 수",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "n",
      "name": "대표 연속 샘플 수",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "n_max",
      "name": "최대 연속 샘플 수",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "record_total",
      "name": "전체 관측시간(경계 제외 합)",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "s",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "fmin",
      "name": "분석 대상 최소 주파수",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "Hz",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "fmax",
      "name": "분석 대상 최대 주파수",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "Hz",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "df_target",
      "name": "목표 주파수 격자 간격",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "Hz",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "cycle_time",
      "name": "예상 반복주기",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "s",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "fn_expected",
      "name": "예상 고유진동수",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "Hz",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "rpm",
      "name": "회전속도",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "RPM",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "bandwidth",
      "name": "센서 유효 대역 상한",
      "domain": "dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "Hz",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0
    },
    {
      "id": "record_sufficient",
      "name": "기록길이가 분석 목적에 충분",
      "domain": "dsp",
      "inputType": "tri",
      "description": "주기 수·감쇠 길이·추정 불확실성으로 판단",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "scipy_signal"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "cycle_valid",
      "name": "반복 경계 검증 완료",
      "domain": "dsp",
      "inputType": "tri",
      "description": "외부 기준 또는 독립 검증; 실제 PLC 공정사이클 확정과 구분",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "full_cycle",
      "name": "Full Cycle 확보",
      "domain": "dsp",
      "inputType": "tri",
      "description": "같은 Segment 안에 시작·끝 경계 존재",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "partial_cycle",
      "name": "불완전·짧은 구간 존재",
      "domain": "dsp",
      "inputType": "tri",
      "description": "완전 사이클 밖의 행; 별도 분석 경로 유지",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "filter_valid",
      "name": "필터 사양·경계 영향 검토",
      "domain": "dsp",
      "inputType": "tri",
      "description": "차수·cutoff·과도응답·위상·양방향 처리",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "multi_windows",
      "name": "스펙트럼 평균화 가능",
      "domain": "dsp",
      "inputType": "tri",
      "description": "독립 또는 의존성을 검토한 여러 window; 한 window coherence 과신 금지",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "independent",
      "name": "분석 표본의 독립성",
      "domain": "stats",
      "inputType": "tri",
      "description": "인접 시계열 행을 독립으로 세지 않음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "nist"
      ],
      "evidenceLevel": "statistical_assumption"
    },
    {
      "id": "paired",
      "name": "정당한 대응 표본",
      "domain": "stats",
      "inputType": "tri",
      "description": "같은 부품·대상 전후 매칭",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "nist"
      ],
      "evidenceLevel": "statistical_assumption"
    },
    {
      "id": "normality",
      "name": "추론 대상의 정규 근사 타당",
      "domain": "stats",
      "inputType": "tri",
      "description": "원자료/잔차/평균 중 어떤 분포인지 명시",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "nist"
      ],
      "evidenceLevel": "statistical_assumption"
    },
    {
      "id": "equal_variance",
      "name": "등분산 가정 타당",
      "domain": "stats",
      "inputType": "tri",
      "description": "그룹 분산 확인; 불충족 시 Welch 후보",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "nist"
      ],
      "evidenceLevel": "statistical_assumption"
    },
    {
      "id": "stationary",
      "name": "국소 정상성 타당",
      "domain": "stats",
      "inputType": "tri",
      "description": "관심 구간의 평균·분산·관계 안정",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "nist"
      ],
      "evidenceLevel": "statistical_assumption"
    },
    {
      "id": "autocorrelation",
      "name": "자기상관 존재",
      "domain": "stats",
      "inputType": "tri",
      "description": "표본의 시계열 의존성",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "enough_samples",
      "name": "목표 정밀도·검정력 충족",
      "domain": "stats",
      "inputType": "tri",
      "description": "효과크기·분산·유효 n·모델 복잡도 검토",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "outliers_robust",
      "name": "강건성·영향점 검토",
      "domain": "stats",
      "inputType": "tri",
      "description": "센서 오류와 실제 이상을 구별",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "relation_linear",
      "name": "회귀의 함수형태 타당",
      "domain": "stats",
      "inputType": "tri",
      "description": "잔차·변수 변환·비선형 대체 비교",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "nist"
      ],
      "evidenceLevel": "statistical_assumption"
    },
    {
      "id": "cov_invertible",
      "name": "공분산 추정 안정",
      "domain": "stats",
      "inputType": "tri",
      "description": "차원·조건수·정규화·기준 표본 검토",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "confounders",
      "name": "교란·운전조건 검토",
      "domain": "stats",
      "inputType": "tri",
      "description": "날짜·부하·레시피의 공통 영향",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "effect_report",
      "name": "효과크기·불확실성 보고",
      "domain": "stats",
      "inputType": "tri",
      "description": "p값만으로 실무 중요성 판단하지 않음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "effective_n",
      "name": "유효 독립 표본 수",
      "domain": "stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "group_count",
      "name": "비교 집단 수",
      "domain": "stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "stable",
      "name": "공정 안정성 검증",
      "domain": "sqc",
      "inputType": "tri",
      "description": "동일 운전영역의 Phase I 검토",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "subgroups",
      "name": "합리적 부분군 존재",
      "domain": "sqc",
      "inputType": "tri",
      "description": "시간 근접·같은 조건의 부분군",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "specs",
      "name": "제품 규격 확보",
      "domain": "sqc",
      "inputType": "tri",
      "description": "고객·도면 한계; 관리한계와 구분",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "phase1",
      "name": "Phase I 기준자료 확보",
      "domain": "sqc",
      "inputType": "tri",
      "description": "기준 공정 추정과 특수원인 검토",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "counts_defective",
      "name": "불량품/검사수 데이터",
      "domain": "sqc",
      "inputType": "tri",
      "description": "제품 1개 불량 여부",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "counts_defects",
      "name": "결함/기회수 데이터",
      "domain": "sqc",
      "inputType": "tri",
      "description": "제품당 여러 결함 가능",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "poisson_ok",
      "name": "Poisson·노출 가정 검토",
      "domain": "sqc",
      "inputType": "tri",
      "description": "결함의 독립성·평균-분산·노출 단위",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "nist"
      ],
      "evidenceLevel": "statistical_assumption"
    },
    {
      "id": "repeated",
      "name": "동일 부품 반복측정",
      "domain": "sqc",
      "inputType": "tri",
      "description": "시간 샘플 수가 아니라 MSA 반복 설계",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "operators",
      "name": "측정자 식별",
      "domain": "sqc",
      "inputType": "tri",
      "description": "측정자·부품 교차 또는 nested 구조",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "doe_possible",
      "name": "실험 설계·실행 가능",
      "domain": "sqc",
      "inputType": "tri",
      "description": "무작위화·블록·실험범위·반복 계획",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "doe_data",
      "name": "설계대로 수행한 실험자료",
      "domain": "sqc",
      "inputType": "tri",
      "description": "관측자료를 DOE 완료로 처리하지 않음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "ctq",
      "name": "CTQ·요구사항 정의",
      "domain": "sqc",
      "inputType": "tri",
      "description": "개선할 품질 특성과 목표",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "risk_review",
      "name": "현장 위험·조치 기준 합의",
      "domain": "sqc",
      "inputType": "tri",
      "description": "오경보/미검출 비용·점검 책임·SOP",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "subgroup_n",
      "name": "부분군 크기",
      "domain": "sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "measured_input",
      "min": 0,
      "integer": true
    },
    {
      "id": "normal_train",
      "name": "정상 학습자료 확보",
      "domain": "validation",
      "inputType": "tri",
      "description": "오염·다양성·운전영역 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "validation_set",
      "name": "독립 Validation 확보",
      "domain": "validation",
      "inputType": "tri",
      "description": "모델·파라미터 선택용",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "calibration_set",
      "name": "별도 Calibration 확보",
      "domain": "validation",
      "inputType": "tri",
      "description": "임계값 설정용; 최종 Test와 구분",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "test_set",
      "name": "분리 보존한 Test 확보",
      "domain": "validation",
      "inputType": "tri",
      "description": "선택·보정에 미사용; 독립성 검토",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "temporal_split",
      "name": "시간 순서 보존",
      "domain": "validation",
      "inputType": "tri",
      "description": "미래 예측은 미래가 학습으로 들어가지 않음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "group_split",
      "name": "Group Split 가능",
      "domain": "validation",
      "inputType": "tri",
      "description": "같은 사건·Lot·날짜·설비 공유를 차단",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "leakage_checked",
      "name": "데이터 누수 검토",
      "domain": "validation",
      "inputType": "tri",
      "description": "전처리·특징 선택·임계값도 fit 범위 통제",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "threshold_fixed",
      "name": "평가 이전 임계값 고정",
      "domain": "validation",
      "inputType": "tri",
      "description": "비용·정상 calibration으로 고정 후 Test",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "regime_eval",
      "name": "운전상태별 성능 평가",
      "domain": "validation",
      "inputType": "tri",
      "description": "레시피·부하·시간별 오경보",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "abstain_policy",
      "name": "판정 불가 정책 정의",
      "domain": "validation",
      "inputType": "tri",
      "description": "abstain을 정상·미검출로 자동 처리하지 않음",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "online",
      "name": "실시간/온라인 운용 목표",
      "domain": "validation",
      "inputType": "tri",
      "description": "center rolling·filtfilt 미래 참조 금지",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "delay_measurable",
      "name": "발생 시각·지연 측정 가능",
      "domain": "validation",
      "inputType": "tri",
      "description": "고장 발생시각과 판정 로그 연결",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "reproducible",
      "name": "환경·데이터·시드 고정",
      "domain": "validation",
      "inputType": "tri",
      "description": "버전·해시·실행순서·결과 이력",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "external_validation",
      "name": "새 날짜·설비 검증",
      "domain": "validation",
      "inputType": "tri",
      "description": "개발 파일 밖의 운전자료",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "features_ready",
      "name": "특징 테이블 검증",
      "domain": "validation",
      "inputType": "tri",
      "description": "결측·스케일·단위·대상키·fit 범위 확인",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": "UNKNOWN",
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "nfft",
      "name": "Zero-padding NFFT",
      "domain": "calc_dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 1,
      "integer": true
    },
    {
      "id": "stft_n",
      "name": "STFT Window 길이",
      "domain": "calc_dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 1,
      "integer": true
    },
    {
      "id": "overlap",
      "name": "STFT 중첩 샘플",
      "domain": "calc_dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "harmonics",
      "name": "표시할 하모닉 수",
      "domain": "calc_dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 1,
      "max": 20,
      "integer": true
    },
    {
      "id": "order",
      "name": "관심 회전 Order",
      "domain": "calc_dsp",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "배",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "mass",
      "name": "1자유도 질량",
      "domain": "calc_vib",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "kg",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "k",
      "name": "1자유도 강성",
      "domain": "calc_vib",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "N/m",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "c",
      "name": "감쇠계수",
      "domain": "calc_vib",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "N·s/m",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "force_hz",
      "name": "가진주파수",
      "domain": "calc_vib",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "Hz",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "peak1",
      "name": "동일 방향 첫 진폭",
      "domain": "calc_vib",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "진폭",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "peak2",
      "name": "n주기 뒤 진폭",
      "domain": "calc_vib",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "진폭",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "decay_cycles",
      "name": "감쇠 진폭 사이 주기 수",
      "domain": "calc_vib",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "주기",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 1,
      "integer": true
    },
    {
      "id": "samples",
      "name": "통계용 수치 목록",
      "domain": "calc_stats",
      "inputType": "text",
      "description": "쉼표·공백으로 구분. 예: 1, 2, 3. 실제 프로젝트 데이터 자동 로드 아님.",
      "criteria": "직접 확인한 근거가 있으면 충족, 반증되면 미충족. 확인하지 않았으면 미확인 유지.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "mean",
      "name": "측정 평균",
      "domain": "calc_stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "sd",
      "name": "표본 전체 표준편차",
      "domain": "calc_stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "within_sd",
      "name": "부분군 내 표준편차",
      "domain": "calc_stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "mean2",
      "name": "비교집단 평균",
      "domain": "calc_stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "sd2",
      "name": "비교집단 표준편차",
      "domain": "calc_stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "n2",
      "name": "비교집단 독립 n",
      "domain": "calc_stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "rho1",
      "name": "AR(1) 근사 자기상관",
      "domain": "calc_stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": -0.999,
      "max": 0.999
    },
    {
      "id": "z_value",
      "name": "Z-score 계산할 값",
      "domain": "calc_stats",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "lsl",
      "name": "규격 하한 LSL",
      "domain": "calc_sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "usl",
      "name": "규격 상한 USL",
      "domain": "calc_sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "mrbar",
      "name": "이동범위 평균 MRbar",
      "domain": "calc_sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "lambda",
      "name": "EWMA λ",
      "domain": "calc_sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "max": 1
    },
    {
      "id": "limit_l",
      "name": "관리한계 배수 L",
      "domain": "calc_sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0
    },
    {
      "id": "ewma_t",
      "name": "EWMA 시점 t",
      "domain": "calc_sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 1,
      "integer": true
    },
    {
      "id": "defects",
      "name": "결함 수",
      "domain": "calc_sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "opportunities",
      "name": "총 결함 기회 수",
      "domain": "calc_sqc",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "tp",
      "name": "TP (판정 가능한 양성)",
      "domain": "calc_perf",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "fp",
      "name": "FP (판정 가능한 음성)",
      "domain": "calc_perf",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "tn",
      "name": "TN (판정 가능한 음성)",
      "domain": "calc_perf",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "fn",
      "name": "FN (판정 가능한 양성)",
      "domain": "calc_perf",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "abstain_pos",
      "name": "판정 불가 양성",
      "domain": "calc_perf",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "abstain_neg",
      "name": "판정 불가 음성",
      "domain": "calc_perf",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "cycle_covered",
      "name": "Full Cycle에 포함된 고유 행",
      "domain": "calc_perf",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "coverage_total",
      "name": "커버리지 분모의 전체 행",
      "domain": "calc_perf",
      "inputType": "number",
      "description": "",
      "criteria": "공란은 미확인. 단위·모집단·집계 범위를 일치시켜 입력.",
      "unit": "개",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting",
      "min": 0,
      "integer": true
    },
    {
      "id": "nyquist_ok",
      "name": "목표 대역 Nyquist 필요조건",
      "domain": "derived",
      "inputType": "derived",
      "description": "",
      "criteria": "저장 fs > 2×fmax; 등호는 통과시키지 않음",
      "unit": "",
      "defaultValue": null,
      "source": [
        "scipy_signal"
      ],
      "evidenceLevel": "mathematical"
    },
    {
      "id": "band_ok",
      "name": "센서 대역 조건",
      "domain": "derived",
      "inputType": "derived",
      "description": "",
      "criteria": "센서 대역 상한 ≥ fmax; 저역 cutoff는 별도 확인",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "resolution_ok",
      "name": "목표 DFT 격자 조건",
      "domain": "derived",
      "inputType": "derived",
      "description": "",
      "criteria": "fs/N ≤ 목표 격자; 실제 두 톤 분리능 보증 아님",
      "unit": "",
      "defaultValue": null,
      "source": [
        "scipy_signal"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "sampling_consistent",
      "name": "저장 fs·dt 일치",
      "domain": "derived",
      "inputType": "derived",
      "description": "",
      "criteria": "둘 다 있으면 fs×dt≈1; 상대오차 1%는 내부 입력 검사 정책",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "project_setting"
    },
    {
      "id": "spec_valid",
      "name": "규격 순서 유효",
      "domain": "derived",
      "inputType": "derived",
      "description": "",
      "criteria": "두 값 있으면 USL > LSL; 한쪽만 있으면 단측 규격",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "mathematical"
    },
    {
      "id": "positive_scale",
      "name": "통계 계산 분모 유효",
      "domain": "derived",
      "inputType": "derived",
      "description": "",
      "criteria": "표준편차 > 0; 공란은 미확인",
      "unit": "",
      "defaultValue": null,
      "source": [
        "design"
      ],
      "evidenceLevel": "mathematical"
    }
  ],
  "domains": [
    {
      "id": "data",
      "name": "데이터·공정 이해"
    },
    {
      "id": "dsp",
      "name": "DSP·시계열"
    },
    {
      "id": "vibration",
      "name": "기계진동·진단"
    },
    {
      "id": "stats",
      "name": "통계·관계"
    },
    {
      "id": "sqc",
      "name": "SQC·SPC"
    },
    {
      "id": "improve",
      "name": "6시그마·개선"
    },
    {
      "id": "ml",
      "name": "모델·이상탐지"
    },
    {
      "id": "validation",
      "name": "검증·조치"
    },
    {
      "id": "kamp",
      "name": "KAMP 전용"
    }
  ],
  "gates": [
    {
      "id": "G00",
      "name": "문제 정의",
      "entry": "분석 요청 또는 현장 문제",
      "completion": "목적·범위·단위·오류비용 합의",
      "output": "문제정의서·CTQ·평가지표",
      "onFailure": "모호한 목적은 탐색으로 한정; G05 결과로 재정의",
      "checks": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "methods": [
        "D01",
        "I01",
        "I02"
      ],
      "feedback": []
    },
    {
      "id": "G01",
      "name": "데이터 구조",
      "entry": "원본 또는 조사자료 확보",
      "completion": "행/사건/설비·라벨 의미·계층 기록",
      "output": "데이터 사전·원본 목록",
      "onFailure": "부족한 계층은 UNKNOWN; 진단·일반화만 제한",
      "checks": [
        {
          "op": "is",
          "id": "data_present",
          "value": "YES"
        }
      ],
      "methods": [
        "D02"
      ],
      "feedback": []
    },
    {
      "id": "G02",
      "name": "데이터 품질",
      "entry": "시간·변수 확인",
      "completion": "결측·복제·단절·누수 분할·센서 한계 기록",
      "output": "Segment·품질 보고서·분할 계획",
      "onFailure": "Gap을 분리하고 미평가를 유지; 해당 방법만 제한",
      "checks": [
        {
          "op": "is",
          "id": "missing_checked",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "methods": [
        "D03",
        "D04",
        "I05",
        "E01"
      ],
      "feedback": []
    },
    {
      "id": "G03",
      "name": "공정·물리 이해",
      "entry": "설비 맥락·센서 확인",
      "completion": "사실·가설·미확인 물리량 구분",
      "output": "관측 가능성 지도·가설 목록",
      "onFailure": "위치·단위 없으면 통계 패턴으로 해석 제한",
      "checks": [
        {
          "op": "is",
          "id": "equipment_known",
          "value": "YES"
        }
      ],
      "methods": [
        "D05",
        "D08",
        "V01"
      ],
      "feedback": []
    },
    {
      "id": "G04",
      "name": "분석 가능 영역",
      "entry": "데이터 품질과 관심 현상 정의",
      "completion": "시간/주파수/물리/품질/예측 가능 범위 결정",
      "output": "방법 적용성 표",
      "onFailure": "필수 미확인은 추가 조사; 대체 방법으로 분기",
      "checks": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "methods": [
        "S14",
        "S15"
      ],
      "feedback": []
    },
    {
      "id": "G05",
      "name": "EDA·Baseline",
      "entry": "품질 점검 및 탐색 단위 정의",
      "completion": "분포·반복·상태·간단 기준과 coverage 확인",
      "output": "EDA·Baseline·상태 후보",
      "onFailure": "정상 내부 차이는 G00/G03/G06으로 되돌림",
      "checks": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "methods": [
        "D06",
        "D07",
        "S02",
        "S03",
        "S04",
        "S05",
        "T10",
        "T17",
        "T18",
        "Q01",
        "K01"
      ],
      "feedback": [
        "G00",
        "G03",
        "G06"
      ]
    },
    {
      "id": "G06",
      "name": "가설·검증 설계",
      "entry": "패턴 또는 현장 가설 확보",
      "completion": "반증·교란·평가 단위·CI 계획 수립",
      "output": "가설·증거 수준·검증 설계",
      "onFailure": "단일 상관의 인과 확대 금지; 추가 측정 설계",
      "checks": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "methods": [
        "D09",
        "S09",
        "S10",
        "V03",
        "V11",
        "V12",
        "V13",
        "V14",
        "V15",
        "T01",
        "T02",
        "T03",
        "T04",
        "T05",
        "T06",
        "T09",
        "T11",
        "T13",
        "I03",
        "K02",
        "K03",
        "K11"
      ],
      "feedback": [
        "G03",
        "G05"
      ]
    },
    {
      "id": "G07",
      "name": "방법론 선정",
      "entry": "공통 조건·가설 입력",
      "completion": "선행조건·대안·비용·우선순위 검토",
      "output": "실행할 방법 목록",
      "onFailure": "전체 중단 없이 해당 분석만 보류",
      "checks": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "methods": [
        "S06",
        "S19",
        "V04",
        "V05",
        "V06",
        "V07"
      ],
      "feedback": []
    },
    {
      "id": "G08",
      "name": "Feature Engineering",
      "entry": "분할 계획과 분석 단위 확정",
      "completion": "특징 정의·스케일·학습범위·안정성 검토",
      "output": "특징 테이블·사전",
      "onFailure": "불안정 특징 제거; G05/G07 재검토",
      "checks": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "methods": [
        "S01",
        "S07",
        "S08",
        "S11",
        "S12",
        "S13",
        "S17",
        "S18",
        "V02",
        "V08",
        "V09",
        "V10",
        "T14",
        "T15",
        "M13",
        "K04",
        "K07",
        "K10"
      ],
      "feedback": []
    },
    {
      "id": "G09",
      "name": "모델링",
      "entry": "Baseline와 검증 특징 확보",
      "completion": "train fit·모델/threshold 선택 기록",
      "output": "모델·기준·분할",
      "onFailure": "baseline 대비 가치 없으면 단순 기준 유지",
      "checks": [
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "methods": [
        "T12",
        "T16",
        "Q02",
        "Q03",
        "Q04",
        "Q05",
        "Q06",
        "Q07",
        "Q08",
        "M01",
        "M02",
        "M03",
        "M04",
        "M05",
        "M06",
        "M07",
        "M08",
        "M09",
        "M11",
        "K05",
        "K06",
        "K08",
        "K09"
      ],
      "feedback": []
    },
    {
      "id": "G10",
      "name": "검증·강건성",
      "entry": "고정 기준·검증 자료 확보",
      "completion": "누수·미평가·조건별 성능·민감도·일반화 한계 보고",
      "output": "검증표·실패 사례·CI",
      "onFailure": "Test 없으면 개발 평가로 표시; G02/G08/G09 재검토",
      "checks": [
        {
          "op": "is",
          "id": "leakage_checked",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "abstain_policy",
          "value": "YES"
        }
      ],
      "methods": [
        "S16",
        "T07",
        "T08",
        "T19",
        "Q12",
        "E02",
        "E03",
        "E04",
        "E05",
        "E06",
        "K12"
      ],
      "feedback": [
        "G02",
        "G08",
        "G09"
      ]
    },
    {
      "id": "G11",
      "name": "엔지니어링 조치",
      "entry": "증거 수준·영향도·실패영역 확인",
      "completion": "조치·담당·기한·재점검 기준 명시",
      "output": "점검/개선 계획·판단 기록",
      "onFailure": "원인 미검증이면 후보·추가 점검으로 한정",
      "checks": [
        {
          "op": "is",
          "id": "risk_review",
          "value": "YES"
        }
      ],
      "methods": [
        "Q09",
        "Q10",
        "Q11",
        "Q13",
        "I04",
        "I06",
        "I07",
        "I08",
        "I09",
        "M10",
        "M12",
        "E07"
      ],
      "feedback": [
        "G03",
        "G06"
      ]
    },
    {
      "id": "G12",
      "name": "표준화·재현성",
      "entry": "결과와 한계·조치 합의",
      "completion": "데이터·환경·코드·입력·규칙·로그·결과 보존",
      "output": "재현 패키지·수동 저장 계획",
      "onFailure": "미검증과 후속 과제 남김; 변경 시 G02/G10 재평가",
      "checks": [
        {
          "op": "is",
          "id": "reproducible",
          "value": "YES"
        }
      ],
      "methods": [
        "E08"
      ],
      "feedback": [
        "G02",
        "G10"
      ]
    }
  ],
  "methods": [
    {
      "id": "D01",
      "name": "문제 정의 · CTQ·평가 단위",
      "englishName": "Problem definition and CTQ",
      "domain": "data",
      "subdomain": "data",
      "gate": "G00",
      "purpose": "무엇을 검출·예측하고 어떤 조치에 연결할지 정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [],
      "requiredRules": [],
      "recommendedRules": [],
      "dependencies": [],
      "alternatives": [],
      "principle": "목표 → 분석 단위 → 오경보·미검출 비용 → 산출물",
      "procedure": [
        "무엇을 검출·예측하고 어떤 조치에 연결할지 정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 0,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "dmaic",
        "design"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "문제 정의",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 문제 정의 · CTQ·평가 단위의 관측 가능 영역"
    },
    {
      "id": "D02",
      "name": "데이터 계층·라벨 감사",
      "englishName": "Data hierarchy and label audit",
      "domain": "data",
      "subdomain": "data",
      "gate": "G01",
      "purpose": "행·구간·사건·설비 수와 상태 라벨의 뜻을 분리한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "data_present"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "data_present",
          "value": "YES"
        }
      ],
      "recommendedRules": [],
      "dependencies": [
        "D01"
      ],
      "alternatives": [],
      "principle": "행·구간·사건·설비 수와 상태 라벨의 뜻을 분리한다.",
      "procedure": [
        "행·구간·사건·설비 수와 상태 라벨의 뜻을 분리한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 0,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "데이터 계층·라벨 감사",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 데이터 계층·라벨 감사의 관측 가능 영역"
    },
    {
      "id": "D03",
      "name": "Timestamp·Gap·Segment 감사",
      "englishName": "Timestamp and segmentation audit",
      "domain": "data",
      "subdomain": "data",
      "gate": "G02",
      "purpose": "날짜·중복·역전·단절을 점검하고 연속 구간을 정의한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "data_present",
        "time_series"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "data_present",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        }
      ],
      "recommendedRules": [],
      "dependencies": [
        "D02"
      ],
      "alternatives": [],
      "principle": "연속성 기준은 수집 사양 또는 dt 분포로 정의; 1.5×dt는 KAMP 정책",
      "procedure": [
        "날짜·중복·역전·단절을 점검하고 연속 구간을 정의한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Timestamp·Gap·Segment 감사",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Timestamp·Gap·Segment 감사의 관측 가능 영역"
    },
    {
      "id": "D04",
      "name": "결측·복제행·센서 포화 감사",
      "englishName": "Missingness duplication and saturation audit",
      "domain": "data",
      "subdomain": "data",
      "gate": "G02",
      "purpose": "결측·복제·flatline·클리핑을 따로 기록한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "data_present",
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "data_present",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [],
      "dependencies": [],
      "alternatives": [],
      "principle": "결측·복제·flatline·클리핑을 따로 기록한다.",
      "procedure": [
        "결측·복제·flatline·클리핑을 따로 기록한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "결측·복제행·센서 포화 감사",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 결측·복제행·센서 포화 감사의 관측 가능 영역"
    },
    {
      "id": "D05",
      "name": "측정체계·센서 의미 감사",
      "englishName": "Measurement-system audit",
      "domain": "data",
      "subdomain": "data",
      "gate": "G03",
      "purpose": "취득·저장주파수, 물리량, 단위, 부착 위치, 내부 처리를 확인한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "data_present"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "data_present",
          "value": "YES"
        }
      ],
      "recommendedRules": [],
      "dependencies": [],
      "alternatives": [],
      "principle": "취득·저장주파수, 물리량, 단위, 부착 위치, 내부 처리를 확인한다.",
      "procedure": [
        "취득·저장주파수, 물리량, 단위, 부착 위치, 내부 처리를 확인한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "센서 이름만으로 위치·단위·취득대역을 확정할 수 없다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "iso13373",
        "design"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "측정체계·센서 의미 감사",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 측정체계·센서 의미 감사의 관측 가능 영역"
    },
    {
      "id": "D06",
      "name": "기술통계·분포·효과 크기",
      "englishName": "Descriptive statistics",
      "domain": "data",
      "subdomain": "data",
      "gate": "G05",
      "purpose": "Mean·Median·SD·IQR·왜도·첨도와 차이의 크기를 요약한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "missing_checked",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D04"
      ],
      "alternatives": [],
      "principle": "단위·분모·ddof·첨도의 Fisher/Pearson 정의를 기록",
      "procedure": [
        "Mean·Median·SD·IQR·왜도·첨도와 차이의 크기를 요약한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "기술통계·분포·효과 크기",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 기술통계·분포·효과 크기의 관측 가능 영역"
    },
    {
      "id": "D07",
      "name": "운전 Regime·변화점 탐색",
      "englishName": "Operating regime and change point",
      "domain": "data",
      "subdomain": "data",
      "gate": "G05",
      "purpose": "시간·운전조건에 따른 분포·관계의 변화 후보를 찾는다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "controls",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D03"
      ],
      "alternatives": [],
      "principle": "시간·운전조건에 따른 분포·관계의 변화 후보를 찾는다.",
      "procedure": [
        "시간·운전조건에 따른 분포·관계의 변화 후보를 찾는다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "Segment 특징 + 변화점/군집; 정상 운전조건 변화와 고장 라벨을 대조",
      "knowledgeNote": "운전 Regime·변화점 탐색",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 운전 Regime·변화점 탐색의 관측 가능 영역"
    },
    {
      "id": "D08",
      "name": "SIPOC·Process Mapping",
      "englishName": "SIPOC and process mapping",
      "domain": "data",
      "subdomain": "data",
      "gate": "G03",
      "purpose": "공정 입력·출력·작업 단계와 센서 관측 범위를 연결한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "objective"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "process_known",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "공정 입력·출력·작업 단계와 센서 관측 범위를 연결한다.",
      "procedure": [
        "공정 입력·출력·작업 단계와 센서 관측 범위를 연결한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "dmaic"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "SIPOC·Process Mapping",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 SIPOC·Process Mapping의 관측 가능 영역"
    },
    {
      "id": "D09",
      "name": "물리 가설·반증 계획",
      "englishName": "Physical hypothesis and falsification",
      "domain": "data",
      "subdomain": "data",
      "gate": "G06",
      "purpose": "가진·응답·교란 후보와 확인·반증에 필요한 측정을 명시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "objective"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "sensor_location",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "units_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D05"
      ],
      "alternatives": [],
      "principle": "관측 사실 / 통계관계 / 물리 후보 / 검증된 원인을 분리",
      "procedure": [
        "가진·응답·교란 후보와 확인·반증에 필요한 측정을 명시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist",
        "kamp_report",
        "fbg_paper",
        "accumulator_paper"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "물리 가설·반증 계획",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "문제·데이터 사전·품질/물리 가설 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 물리 가설·반증 계획의 관측 가능 영역"
    },
    {
      "id": "S01",
      "name": "RMS·AC RMS·Peak·Crest Factor",
      "englishName": "RMS and time-domain features",
      "domain": "dsp",
      "subdomain": "시간영역·반복",
      "gate": "G08",
      "purpose": "진폭·변동·충격성 특징을 구분한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "units_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "saturation_checked",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "RMS=√mean(x²), AC RMS=√mean((x−mean x)²), CF=max|x|/RMS",
      "procedure": [
        "진폭·변동·충격성 특징을 구분한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "제곱합은 전압·전류·임의 신호에서 물리적 에너지와 같지 않다; 단위·모델 필요."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "numpy.mean/std; 0 RMS 분모·표본 첨도 불확실성 처리",
      "knowledgeNote": "RMS·AC RMS·Peak·Crest Factor",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 RMS·AC RMS·Peak·Crest Factor의 관측 가능 영역"
    },
    {
      "id": "S02",
      "name": "Rolling Statistics·RMS",
      "englishName": "Rolling statistics",
      "domain": "dsp",
      "subdomain": "시간영역·반복",
      "gate": "G05",
      "purpose": "구간 내 시간에 따른 수준·변동을 감시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "segmented"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D03"
      ],
      "alternatives": [],
      "principle": "Segment 내부 trailing window에서 계산; 시작 warm-up은 판정 불가",
      "procedure": [
        "구간 내 시간에 따른 수준·변동을 감시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "centered window는 미래를 참조하므로 온라인 운용에서 금지."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Rolling Statistics·RMS",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Rolling Statistics·RMS의 관측 가능 영역"
    },
    {
      "id": "S03",
      "name": "ACF·PACF 반복구조",
      "englishName": "ACF and PACF",
      "domain": "dsp",
      "subdomain": "시간영역·반복",
      "gate": "G05",
      "purpose": "반복 후보와 지연 의존성을 확인한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "stationary",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D03"
      ],
      "alternatives": [],
      "principle": "구간별 ACF를 계산; lag가 커질수록 유효 쌍 수 감소",
      "procedure": [
        "반복 후보와 지연 의존성을 확인한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "statsmodels acf/pacf 또는 numpy.correlate; 짧은 Segment의 편향 보고",
      "knowledgeNote": "ACF·PACF 반복구조",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 ACF·PACF 반복구조의 관측 가능 영역"
    },
    {
      "id": "S04",
      "name": "Peak-to-Peak 반복 경계",
      "englishName": "Peak-to-peak segmentation",
      "domain": "dsp",
      "subdomain": "시간영역·반복",
      "gate": "G05",
      "purpose": "시간 기준 후보를 추출한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "segmented"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "periodic",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D03"
      ],
      "alternatives": [],
      "principle": "smooth·distance·prominence를 변화시키고 경계 매칭을 비교",
      "procedure": [
        "시간 기준 후보를 추출한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "피크가 실제 스트로크 경계라는 보장은 없다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "peaks"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Peak-to-Peak 반복 경계",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Peak-to-Peak 반복 경계의 관측 가능 영역"
    },
    {
      "id": "S05",
      "name": "저장 신호 FFT·Periodogram",
      "englishName": "Stored-signal FFT and periodogram",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G05",
      "purpose": "저장된 수치열의 주파수 구조를 기술한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "anti_alias",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "resolution_ok",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D03"
      ],
      "alternatives": [
        "S03"
      ],
      "principle": "DFT 격자 Δf=fs/N; zero padding 격자=fs/NFFT",
      "procedure": [
        "저장된 수치열의 주파수 구조를 기술한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "원시 여부 미확인 시 저장 트렌드의 스펙트럼이다. 실제 기계진동 주파수·alias 없음은 보증하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "scipy.signal.periodogram(x,fs=fs,window=...); Segment별 수행",
      "knowledgeNote": "저장 신호 FFT·Periodogram",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 저장 신호 FFT·Periodogram의 관측 가능 영역"
    },
    {
      "id": "S06",
      "name": "물리 파형 FFT·대역 해석",
      "englishName": "Physical waveform spectral analysis",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G07",
      "purpose": "관측된 원시 파형의 물리적 주파수 성분을 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "anti_alias"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "anti_alias",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibrated",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "resolution_ok",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S05"
      ],
      "alternatives": [
        "S05",
        "S03"
      ],
      "principle": "fs > 2 fmax는 필요조건; 창·SNR·기록길이는 별도",
      "procedure": [
        "관측된 원시 파형의 물리적 주파수 성분을 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "Nyquist 통과만으로 센서·집계·alias 문제가 해결되지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "물리 파형 FFT·대역 해석",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 물리 파형 FFT·대역 해석의 관측 가능 영역"
    },
    {
      "id": "S07",
      "name": "Welch PSD",
      "englishName": "Welch PSD",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G08",
      "purpose": "창 평균으로 스펙트럼 추정 분산을 줄인다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "multi_windows"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multi_windows",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "stationary",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "resolution_ok",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S05"
      ],
      "alternatives": [],
      "principle": "창 길이별 분해능과 평균 횟수 trade-off; 겹친 창은 독립 표본 아님",
      "procedure": [
        "창 평균으로 스펙트럼 추정 분산을 줄인다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Welch PSD",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Welch PSD의 관측 가능 영역"
    },
    {
      "id": "S08",
      "name": "저차 Harmonic·대역 에너지",
      "englishName": "Harmonic and band analysis",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G08",
      "purpose": "기본주기와 대역별 상대 강도를 비교한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "periodic"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "periodic",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [
        "K07"
      ],
      "principle": "h×f0 < fs/2; 대역 제곱진폭은 정의한 스펙트럼 단위로 보고",
      "procedure": [
        "기본주기와 대역별 상대 강도를 비교한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "저차 Harmonic·대역 에너지",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 저차 Harmonic·대역 에너지의 관측 가능 영역"
    },
    {
      "id": "S09",
      "name": "Cross-correlation·지연 탐색",
      "englishName": "Cross-correlation",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G06",
      "purpose": "두 채널의 시간차 관계를 탐색한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "multivariate",
        "sync"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sync",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "stationary",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D05"
      ],
      "alternatives": [],
      "principle": "rxy(τ); 전처리·추세·공통 가진의 영향을 검토",
      "procedure": [
        "두 채널의 시간차 관계를 탐색한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "최대 상관 지연은 인과 방향 증명이 아니다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Cross-correlation·지연 탐색",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Cross-correlation·지연 탐색의 관측 가능 영역"
    },
    {
      "id": "S10",
      "name": "Cross PSD·Coherence·Phase",
      "englishName": "Cross-spectrum coherence and phase",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G06",
      "purpose": "주파수별 선형 연관성과 상대 위상을 확인한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "multivariate",
        "sync",
        "multi_windows"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sync",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multi_windows",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "anti_alias",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "stationary",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S07"
      ],
      "alternatives": [],
      "principle": "γ²=|Pxy|²/(Pxx Pyy)",
      "procedure": [
        "주파수별 선형 연관성과 상대 위상을 확인한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "단일 스펙트럼 구간에서 coherence≈1은 검증 근거가 약하다. 높은 coherence는 인과성·FRF 보증이 아니다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "coherence"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Cross PSD·Coherence·Phase",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Cross PSD·Coherence·Phase의 관측 가능 영역"
    },
    {
      "id": "S11",
      "name": "STFT·Spectrogram",
      "englishName": "STFT and spectrogram",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G08",
      "purpose": "시간에 따라 달라지는 관측 대역의 성분을 본다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "stft_n"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "stft_n",
          "value": 2
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "창 시간≈L/fs, 창 격자=fs/L; overlap은 독립 정보 생성 아님",
      "procedure": [
        "시간에 따라 달라지는 관측 대역의 성분을 본다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "scipy.signal.ShortTimeFFT; 구간별 패딩·경계 정책 고정",
      "knowledgeNote": "STFT·Spectrogram",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 STFT·Spectrogram의 관측 가능 영역"
    },
    {
      "id": "S12",
      "name": "CWT·DWT·Wavelet Packet",
      "englishName": "Wavelet analysis family",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G08",
      "purpose": "다중 해상도로 과도 신호·대역 변화를 분해한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "wavelet·scale·유효 대역·cone of influence를 선택",
      "procedure": [
        "다중 해상도로 과도 신호·대역 변화를 분해한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "Wavelet별 차이가 크므로 이 항목은 방법군 선택 단계; 상세 파라미터는 추가 검토."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "PyWavelets를 사용할 경우 별도 Python 환경에만 설치; Dashboard 의존성 아님",
      "knowledgeNote": "CWT·DWT·Wavelet Packet",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 CWT·DWT·Wavelet Packet의 관측 가능 영역"
    },
    {
      "id": "S13",
      "name": "Hilbert Envelope Analysis",
      "englishName": "Hilbert envelope",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G08",
      "purpose": "분리된 고주파 공진대역의 진폭 변조를 분석한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "band_isolated"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_isolated",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "rpm_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "snr",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [
        "S01"
      ],
      "principle": "대역통과 → analytic signal → abs → envelope spectrum",
      "procedure": [
        "분리된 고주파 공진대역의 진폭 변조를 분석한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "저속 저장 트렌드로 관측하지 못한 고주파 베어링 충격을 복원할 수 없다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Hilbert Envelope Analysis",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Hilbert Envelope Analysis의 관측 가능 영역"
    },
    {
      "id": "S14",
      "name": "FIR·IIR·Butterworth 필터",
      "englishName": "Digital filter design",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G04",
      "purpose": "목적 대역과 위상 요구에 맞는 필터를 설계한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "filter_valid"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "filter_valid",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "anti_alias",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D05"
      ],
      "alternatives": [],
      "principle": "통과/저지대역·차수·초기조건·지연 검토",
      "procedure": [
        "목적 대역과 위상 요구에 맞는 필터를 설계한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "사후 저역필터로 이미 alias된 성분을 원래 파형으로 복구할 수 없다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "FIR·IIR·Butterworth 필터",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 FIR·IIR·Butterworth 필터의 관측 가능 영역"
    },
    {
      "id": "S15",
      "name": "Detrending·Median·Savitzky–Golay",
      "englishName": "Detrending and smoothing",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G04",
      "purpose": "추세·단발 잡음과 보존할 변화 구조를 구분한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "segmented"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "filter_valid",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "원신호와 변환신호를 병행 보존; 변환은 결함 신호도 제거할 수 있음",
      "procedure": [
        "추세·단발 잡음과 보존할 변화 구조를 구분한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Detrending·Median·Savitzky–Golay",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Detrending·Median·Savitzky–Golay의 관측 가능 영역"
    },
    {
      "id": "S16",
      "name": "Zero-phase·온라인 지연 검토",
      "englishName": "Phase and online latency audit",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G10",
      "purpose": "filtfilt·center rolling의 미래 참조와 경계 영향을 검증한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "filter_valid",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "온라인이면 trailing·causal 처리로 재평가; 오프라인 무위상 결과와 비교",
      "procedure": [
        "filtfilt·center rolling의 미래 참조와 경계 영향을 검증한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal",
        "leakage"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Zero-phase·온라인 지연 검토",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Zero-phase·온라인 지연 검토의 관측 가능 영역"
    },
    {
      "id": "S17",
      "name": "위상 정규화·Template Matching",
      "englishName": "Phase normalization and template matching",
      "domain": "dsp",
      "subdomain": "시간영역·반복",
      "gate": "G08",
      "purpose": "주기 길이와 진폭을 분리해 파형 형태를 비교한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "full_cycle",
        "cycle_valid",
        "segmented"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "full_cycle",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cycle_valid",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S04"
      ],
      "alternatives": [],
      "principle": "공통 위상 격자 보간 → 크기 정규화 → RMSE·상관",
      "procedure": [
        "주기 길이와 진폭을 분리해 파형 형태를 비교한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "보간점 수를 원 샘플·독립 표본 수로 세지 않는다. 진폭 제거 시 별도 진폭 경로 필요."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "위상 정규화·Template Matching",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 위상 정규화·Template Matching의 관측 가능 영역"
    },
    {
      "id": "S18",
      "name": "DTW·Motif Discovery",
      "englishName": "DTW and motif discovery",
      "domain": "dsp",
      "subdomain": "시간영역·반복",
      "gate": "G08",
      "purpose": "비균일 시간 늘어짐 또는 반복 패턴을 탐색한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "segmented"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D03"
      ],
      "alternatives": [],
      "principle": "비균일 시간 늘어짐 또는 반복 패턴을 탐색한다.",
      "procedure": [
        "비균일 시간 늘어짐 또는 반복 패턴을 탐색한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "정렬 유연성이 실제 timing 이상을 지울 수 있다. warp 범위와 baseline을 고정한다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "DTW·Motif Discovery",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 DTW·Motif Discovery의 관측 가능 영역"
    },
    {
      "id": "S19",
      "name": "불규칙 샘플 Lomb–Scargle",
      "englishName": "Lomb-Scargle periodogram",
      "domain": "dsp",
      "subdomain": "주파수·필터",
      "gate": "G07",
      "purpose": "실제 시각을 사용하는 주기성 대안을 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "timestamps",
        "time_series"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "timestamps",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [
        "S03"
      ],
      "principle": "불규칙 시각에서 사인 적합; 시간창·관측 스펙트럼·검정 오류 검토",
      "procedure": [
        "실제 시각을 사용하는 주기성 대안을 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "긴 Gap을 FFT용 연속 신호처럼 연결하는 대안이 아니다. 고주파 정보 복원을 보장하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "scipy_signal"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "불규칙 샘플 Lomb–Scargle",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "modal"
      ],
      "outputs": [
        "시간·주파수·파형 특징과 설정·유효 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 불규칙 샘플 Lomb–Scargle의 관측 가능 영역"
    },
    {
      "id": "V01",
      "name": "1자유도 자유·강제진동 모델",
      "englishName": "SDOF vibration model",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G03",
      "purpose": "질량·강성·감쇠와 가진 응답 관계를 계산한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "sdof",
        "mass_model",
        "stiffness",
        "linear"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "sdof",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "mass_model",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "stiffness",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "linear",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "boundary",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "damping",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "m x¨+c x˙+k x=F(t); fn=√(k/m)/(2π)",
      "procedure": [
        "질량·강성·감쇠와 가진 응답 관계를 계산한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "가정한 모델 계산이며 실제 설비의 고유진동수 확인과 다르다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "1자유도 자유·강제진동 모델",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 1자유도 자유·강제진동 모델의 관측 가능 영역"
    },
    {
      "id": "V02",
      "name": "로그감쇠·감쇠비 추정",
      "englishName": "Logarithmic decrement",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G08",
      "purpose": "자유감쇠 포락선에서 감쇠비를 추정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "free_decay",
        "response_vibration",
        "sdof",
        "raw_waveform",
        "snr"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "free_decay",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "response_vibration",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sdof",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "snr",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "dependencies": [
        "V01"
      ],
      "alternatives": [],
      "principle": "δ=ln(x1/x(n+1))/n; ζ=δ/√(4π²+δ²)",
      "procedure": [
        "자유감쇠 포락선에서 감쇠비를 추정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "같은 방향 피크·선형 점성감쇠·지배 단일 모드 가정 필요."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "로그감쇠·감쇠비 추정",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 로그감쇠·감쇠비 추정의 관측 가능 영역"
    },
    {
      "id": "V03",
      "name": "공진·동적 확대·전달률",
      "englishName": "Resonance and transmissibility",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G06",
      "purpose": "가진 주파수와 구조 모드의 근접 및 응답을 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "sdof",
        "damping",
        "linear",
        "boundary"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "sdof",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "damping",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "linear",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "boundary",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "known",
          "id": "fn_expected"
        },
        {
          "op": "is",
          "id": "force_measured",
          "value": "YES"
        }
      ],
      "dependencies": [
        "V01"
      ],
      "alternatives": [],
      "principle": "r=f/fn; M=1/√((1−r²)²+(2ζr)²)",
      "procedure": [
        "가진 주파수와 구조 모드의 근접 및 응답을 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "피크 주파수 하나를 구조 고유진동수 또는 공진으로 확정하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "공진·동적 확대·전달률",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 공진·동적 확대·전달률의 관측 가능 영역"
    },
    {
      "id": "V04",
      "name": "FEM 고유치·Mode Shape",
      "englishName": "Finite-element modal analysis",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G07",
      "purpose": "구조 모델에서 모드와 경계 민감도를 계산한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "mass_model",
        "stiffness",
        "boundary",
        "linear"
      ],
      "requiredRules": [
        {
          "op": "or",
          "rules": [
            {
              "op": "is",
              "id": "geometry",
              "value": "YES"
            },
            {
              "op": "and",
              "rules": [
                {
                  "op": "is",
                  "id": "mass_model",
                  "value": "YES"
                },
                {
                  "op": "is",
                  "id": "stiffness",
                  "value": "YES"
                }
              ]
            }
          ]
        },
        {
          "op": "is",
          "id": "mass_model",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "stiffness",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "boundary",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "linear",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "model_validated",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [
        "V05",
        "V06"
      ],
      "principle": "(K−ω²M)φ=0; 감쇠 정보 없이 비감쇠 모드 계산 가능",
      "procedure": [
        "구조 모델에서 모드와 경계 민감도를 계산한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [
          "modal"
        ],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "scipy.linalg.eigh(K,M) 또는 FEM solver; mesh 수렴과 모델 검증",
      "knowledgeNote": "FEM 고유치·Mode Shape",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 FEM 고유치·Mode Shape의 관측 가능 영역"
    },
    {
      "id": "V05",
      "name": "EMA 주파수·감쇠 추정",
      "englishName": "Experimental modal parameter identification",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G07",
      "purpose": "측정된 가진과 응답으로 관측 모드를 식별한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "force_measured",
        "force_direction",
        "sync",
        "linear",
        "time_invariant",
        "excites_modes",
        "snr",
        "record_sufficient"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "force_measured",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "force_direction",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sync",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "linear",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_invariant",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "excites_modes",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "snr",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibrated",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [
        "V06"
      ],
      "principle": "FRF·안정화·곡선 적합으로 관측된 모드 파라미터 추정",
      "procedure": [
        "측정된 가진과 응답으로 관측 모드를 식별한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [
          "modal"
        ],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "ema",
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "EMA 주파수·감쇠 추정",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 EMA 주파수·감쇠 추정의 관측 가능 영역"
    },
    {
      "id": "V06",
      "name": "OMA 주파수·감쇠 후보",
      "englishName": "Operational modal parameter identification",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G07",
      "purpose": "가진을 직접 측정하지 않고 운전 응답의 모드를 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "ambient",
        "linear",
        "time_invariant",
        "response_vibration",
        "record_sufficient",
        "snr"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "ambient",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "linear",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_invariant",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "response_vibration",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "snr",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "excites_modes",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [
        "S05"
      ],
      "principle": "출력 공분산·FDD/SSI; 가진 스펙트럼과 구조 극점을 분리",
      "procedure": [
        "가진을 직접 측정하지 않고 운전 응답의 모드를 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "결정론적 운전 하모닉을 구조 고유모드로 오인할 수 있다. OMA는 백색잡음이라는 단어 하나로 통과시키지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [
          "modal"
        ],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "OMA 주파수·감쇠 후보",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 OMA 주파수·감쇠 후보의 관측 가능 영역"
    },
    {
      "id": "V07",
      "name": "EMA·OMA 전체 Mode Shape",
      "englishName": "Spatial mode-shape identification",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G07",
      "purpose": "공간적으로 식별 가능한 모드 형상을 구성한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "spatial",
        "sensor_location",
        "sensor_direction",
        "sync"
      ],
      "requiredRules": [
        {
          "op": "or",
          "rules": [
            {
              "op": "method",
              "id": "V05"
            },
            {
              "op": "method",
              "id": "V06"
            }
          ]
        },
        {
          "op": "is",
          "id": "spatial",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sensor_location",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sensor_direction",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sync",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "model_validated",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "참조 측점 유지·비절점 관측·모드 분리; 측점 수보다 관측성 기준",
      "procedure": [
        "공간적으로 식별 가능한 모드 형상을 구성한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [
          "modal"
        ],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "EMA·OMA 전체 Mode Shape",
      "maturity": "핵심 구현",
      "applicability": null,
      "dependencyAlternatives": [
        [
          "V05",
          "V06"
        ]
      ],
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 EMA·OMA 전체 Mode Shape의 관측 가능 영역"
    },
    {
      "id": "V08",
      "name": "FRF·동적 강성·임피던스",
      "englishName": "Mechanical frequency response function",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G08",
      "purpose": "정의된 기계적 입력과 응답의 주파수 관계를 추정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "force_measured",
        "units_known",
        "sync",
        "linear",
        "time_invariant",
        "multi_windows"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "force_measured",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "units_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sync",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "linear",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_invariant",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multi_windows",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibrated",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S10"
      ],
      "alternatives": [],
      "principle": "FRF=response/force, 동적 강성=force/displacement",
      "procedure": [
        "정의된 기계적 입력과 응답의 주파수 관계를 추정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "전류/진동의 통계적 비율은 기계적 FRF와 다르다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "FRF·동적 강성·임피던스",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 FRF·동적 강성·임피던스의 관측 가능 영역"
    },
    {
      "id": "V09",
      "name": "ODS·운전 변형 형상",
      "englishName": "Operational deflection shape",
      "domain": "vibration",
      "subdomain": "모드·구조 동역학",
      "gate": "G08",
      "purpose": "특정 운전 주파수에서 공간적 응답을 시각화한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "spatial",
        "sensor_location",
        "sensor_direction",
        "sync"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "spatial",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sensor_location",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sensor_direction",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sync",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibrated",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "특정 운전 주파수에서 공간적 응답을 시각화한다.",
      "procedure": [
        "특정 운전 주파수에서 공간적 응답을 시각화한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "ODS는 해당 운전 가진에 대한 응답 형상이며 고유 Mode Shape와 다르다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "ODS·운전 변형 형상",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 ODS·운전 변형 형상의 관측 가능 영역"
    },
    {
      "id": "V10",
      "name": "회전 Order Tracking",
      "englishName": "Order tracking",
      "domain": "vibration",
      "subdomain": "회전·유체 진단 후보",
      "gate": "G08",
      "purpose": "속도 변동에 맞춰 회전 동기 성분을 추적한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "rpm_known",
        "rpm"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "rpm_known",
          "value": "YES"
        },
        {
          "op": "gt",
          "id": "rpm",
          "value": 0
        },
        {
          "op": "if",
          "when": {
            "op": "is",
            "id": "speed_variable",
            "value": "YES"
          },
          "then": {
            "op": "is",
            "id": "tach",
            "value": "YES"
          },
          "else": {
            "op": "const",
            "value": "YES"
          }
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "tach",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "f_order=order×RPM/60; 변속 시 각도 재표본화",
      "procedure": [
        "속도 변동에 맞춰 회전 동기 성분을 추적한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "평균 RPM만으로 변속 중 정밀 Order를 복원하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [
          "diagnose"
        ],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "회전 Order Tracking",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 회전 Order Tracking의 관측 가능 영역"
    },
    {
      "id": "V11",
      "name": "불평형·축 휨 후보",
      "englishName": "Unbalance and bent-shaft hypotheses",
      "domain": "vibration",
      "subdomain": "회전·유체 진단 후보",
      "gate": "G06",
      "purpose": "1×회전 응답과 위상·축 거동을 점검한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "rpm_known",
        "rpm",
        "sensor_location",
        "sensor_direction"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "rpm_known",
          "value": "YES"
        },
        {
          "op": "gt",
          "id": "rpm",
          "value": 0
        },
        {
          "op": "is",
          "id": "sensor_location",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sensor_direction",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "true_fault",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "1×성분·부하·속도 의존성·위상·축 runout 비교",
      "procedure": [
        "1×회전 응답과 위상·축 거동을 점검한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "1×피크만으로 불평형과 축 휨을 구별하거나 확정할 수 없다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "iso13373",
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "불평형·축 휨 후보",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 불평형·축 휨 후보의 관측 가능 영역"
    },
    {
      "id": "V12",
      "name": "축정렬·이완·마찰 후보",
      "englishName": "Misalignment looseness and rubbing hypotheses",
      "domain": "vibration",
      "subdomain": "회전·유체 진단 후보",
      "gate": "G06",
      "purpose": "방향별 저차 하모닉·비선형 응답과 현장 조건을 대조한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "rpm_known",
        "rpm",
        "sensor_direction",
        "sensor_location"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "rpm_known",
          "value": "YES"
        },
        {
          "op": "gt",
          "id": "rpm",
          "value": 0
        },
        {
          "op": "is",
          "id": "sensor_direction",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sensor_location",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "true_fault",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "축/방사 응답·하모닉·위상·체결·정렬 측정 결합",
      "procedure": [
        "방향별 저차 하모닉·비선형 응답과 현장 조건을 대조한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "2×피크 하나로 정렬 불량을 확정하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "iso13373",
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "축정렬·이완·마찰 후보",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 축정렬·이완·마찰 후보의 관측 가능 영역"
    },
    {
      "id": "V13",
      "name": "베어링 결함 후보",
      "englishName": "Bearing defect hypotheses",
      "domain": "vibration",
      "subdomain": "회전·유체 진단 후보",
      "gate": "G06",
      "purpose": "결함주파수·변조·충격을 독립 점검과 대조한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "rpm_known",
        "rpm",
        "bearing_geometry",
        "band_isolated"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "rpm_known",
          "value": "YES"
        },
        {
          "op": "gt",
          "id": "rpm",
          "value": 0
        },
        {
          "op": "is",
          "id": "bearing_geometry",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_isolated",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "true_fault",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "형상·RPM의 결함주파수와 Envelope·Sideband 대조",
      "procedure": [
        "결함주파수·변조·충격을 독립 점검과 대조한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "하모닉·슬립·부하·다른 충격원 때문에 스펙트럼만으로 확정하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "iso13373",
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "베어링 결함 후보",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 베어링 결함 후보의 관측 가능 영역"
    },
    {
      "id": "V14",
      "name": "기어 결함·Sideband 후보",
      "englishName": "Gear-mesh and sideband hypotheses",
      "domain": "vibration",
      "subdomain": "회전·유체 진단 후보",
      "gate": "G06",
      "purpose": "치합·측대역과 속도·부하 변화를 확인한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "rpm_known",
        "rpm",
        "gear_teeth"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "rpm_known",
          "value": "YES"
        },
        {
          "op": "gt",
          "id": "rpm",
          "value": 0
        },
        {
          "op": "is",
          "id": "gear_teeth",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "true_fault",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "치합 주파수=회전 Hz×잇수; sideband 간격을 대조",
      "procedure": [
        "치합·측대역과 속도·부하 변화를 확인한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "치합피크 증가는 결함의 충분조건이 아니다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "iso13373",
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "기어 결함·Sideband 후보",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 기어 결함·Sideband 후보의 관측 가능 영역"
    },
    {
      "id": "V15",
      "name": "펌프 맥동·캐비테이션 후보",
      "englishName": "Hydraulic pulsation and cavitation hypotheses",
      "domain": "vibration",
      "subdomain": "회전·유체 진단 후보",
      "gate": "G06",
      "purpose": "유체 가진과 운전영역의 영향을 후보로 평가한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "uniform",
        "segmented",
        "n",
        "fs",
        "sampling_consistent",
        "raw_waveform",
        "nyquist_ok",
        "band_ok",
        "pressure_flow",
        "sensor_location"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "n",
          "value": 2
        },
        {
          "op": "gt",
          "id": "fs",
          "value": 0
        },
        {
          "op": "is",
          "id": "sampling_consistent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "raw_waveform",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "nyquist_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "band_ok",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "pressure_flow",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sensor_location",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "true_fault",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S06"
      ],
      "alternatives": [],
      "principle": "압력·유량·흡입조건·온도와 진동·음향 동시 비교",
      "procedure": [
        "유체 가진과 운전영역의 영향을 후보로 평가한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "전류·진동 두 신호만으로 유압 압력·캐비테이션을 확정하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "iso13373",
        "oma"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "펌프 맥동·캐비테이션 후보",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "diagnose",
        "modal"
      ],
      "outputs": [
        "모델·계측 가정과 동특성 추정 또는 진단 후보"
      ],
      "analysisTarget": "공통 프로젝트 대상과 펌프 맥동·캐비테이션 후보의 관측 가능 영역"
    },
    {
      "id": "T01",
      "name": "표본 구조·유효 n·검정력",
      "englishName": "Sampling structure and effective sample size",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G06",
      "purpose": "독립·대응·군집·시간 의존성을 정하고 정밀도를 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "독립 사건 수 ≠ 행 수; AR(1) 유효 n 근사는 모델 가정 아래만 사용",
      "procedure": [
        "독립·대응·군집·시간 의존성을 정하고 정밀도를 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "표본 구조·유효 n·검정력",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 표본 구조·유효 n·검정력의 관측 가능 영역"
    },
    {
      "id": "T02",
      "name": "Welch t-test",
      "englishName": "Welch t-test",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G06",
      "purpose": "분산이 다른 두 독립집단의 평균 차이를 검정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "independent",
        "group_count",
        "enough_samples",
        "normality"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        },
        {
          "op": "eq",
          "id": "group_count",
          "value": 2
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normality",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "effect_report",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T01"
      ],
      "alternatives": [
        "T05",
        "T07"
      ],
      "principle": "평균 차이 / √(s1²/n1+s2²/n2); Welch–Satterthwaite 자유도",
      "procedure": [
        "분산이 다른 두 독립집단의 평균 차이를 검정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "stats"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Welch t-test",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Welch t-test의 관측 가능 영역"
    },
    {
      "id": "T03",
      "name": "Student t-test",
      "englishName": "Student t-test",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G06",
      "purpose": "등분산인 두 독립집단의 평균 차이를 검정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "independent",
        "group_count",
        "normality",
        "equal_variance",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        },
        {
          "op": "eq",
          "id": "group_count",
          "value": 2
        },
        {
          "op": "is",
          "id": "normality",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "equal_variance",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "effect_report",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T01"
      ],
      "alternatives": [
        "T02"
      ],
      "principle": "등분산인 두 독립집단의 평균 차이를 검정한다.",
      "procedure": [
        "등분산인 두 독립집단의 평균 차이를 검정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "stats"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Student t-test",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Student t-test의 관측 가능 영역"
    },
    {
      "id": "T04",
      "name": "대응 t-test·Wilcoxon",
      "englishName": "Paired tests",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G06",
      "purpose": "정당하게 매칭된 전후 차이를 분석한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "paired",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "paired",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "effect_report",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T01"
      ],
      "alternatives": [],
      "principle": "차이값에 t-test; 대칭·연속 차이와 서열 목적이면 signed-rank 검토",
      "procedure": [
        "정당하게 매칭된 전후 차이를 분석한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "대응 구조가 없는 행을 임의 매칭하지 않는다. t와 Wilcoxon의 가정·귀무가설을 구별한다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "대응 t-test·Wilcoxon",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 대응 t-test·Wilcoxon의 관측 가능 영역"
    },
    {
      "id": "T05",
      "name": "Mann–Whitney U",
      "englishName": "Mann-Whitney U",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G06",
      "purpose": "독립집단의 확률적 순서·분포 차이를 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "independent",
        "group_count",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        },
        {
          "op": "eq",
          "id": "group_count",
          "value": 2
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "effect_report",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T01"
      ],
      "alternatives": [
        "T07"
      ],
      "principle": "순위 U; 중앙값 차이 해석에는 형태·스케일 가정 추가",
      "procedure": [
        "독립집단의 확률적 순서·분포 차이를 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "비모수라고 시계열 의존성이 사라지지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Mann–Whitney U",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Mann–Whitney U의 관측 가능 영역"
    },
    {
      "id": "T06",
      "name": "ANOVA·Welch ANOVA·Kruskal",
      "englishName": "Multi-group tests",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G06",
      "purpose": "여러 집단 차이를 가정에 맞춰 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "independent",
        "group_count",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "group_count",
          "value": 3
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "effect_report",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T01"
      ],
      "alternatives": [],
      "principle": "정규·등분산이면 ANOVA, 이분산이면 Welch, 순위 목적이면 Kruskal; 사후 다중비교",
      "procedure": [
        "여러 집단 차이를 가정에 맞춰 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "ANOVA·Welch ANOVA·Kruskal",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 ANOVA·Welch ANOVA·Kruskal의 관측 가능 영역"
    },
    {
      "id": "T07",
      "name": "Block Bootstrap·제약 Permutation",
      "englishName": "Block bootstrap and restricted permutation",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G10",
      "purpose": "시계열·군집 의존성을 보존해 불확실성을 평가한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "or",
          "rules": [
            {
              "op": "is",
              "id": "time_series",
              "value": "YES"
            },
            {
              "op": "is",
              "id": "groups",
              "value": "YES"
            }
          ]
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "stationary",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T01"
      ],
      "alternatives": [],
      "principle": "block 또는 사건·설비 cluster 단위 재표집; exchangeability에 맞는 permutation",
      "procedure": [
        "시계열·군집 의존성을 보존해 불확실성을 평가한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "블록 길이·그룹 정의·유효 블록 수를 민감도 검토. 일반 iid bootstrap을 그대로 대입하지 않음."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "bootstrap",
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Block Bootstrap·제약 Permutation",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Block Bootstrap·제약 Permutation의 관측 가능 영역"
    },
    {
      "id": "T08",
      "name": "독립 Bootstrap·신뢰구간",
      "englishName": "Independent bootstrap",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G10",
      "purpose": "독립 분석단위의 통계량 신뢰구간을 추정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "independent",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "representative",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T01"
      ],
      "alternatives": [
        "T07"
      ],
      "principle": "독립 분석단위를 복원추출; CI 방식·횟수·seed 기록",
      "procedure": [
        "독립 분석단위의 통계량 신뢰구간을 추정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "bootstrap"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "독립 Bootstrap·신뢰구간",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 독립 Bootstrap·신뢰구간의 관측 가능 영역"
    },
    {
      "id": "T09",
      "name": "카이제곱·비율 검정",
      "englishName": "Categorical and proportion inference",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G06",
      "purpose": "범주별 빈도·불량률의 차이를 분석한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "independent",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        },
        {
          "op": "or",
          "rules": [
            {
              "op": "is",
              "id": "counts_defective",
              "value": "YES"
            },
            {
              "op": "is",
              "id": "labels",
              "value": "YES"
            }
          ]
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "effect_report",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T01"
      ],
      "alternatives": [],
      "principle": "기대빈도 부족 시 exact 또는 적절한 Monte Carlo 대안",
      "procedure": [
        "범주별 빈도·불량률의 차이를 분석한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "카이제곱·비율 검정",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 카이제곱·비율 검정의 관측 가능 영역"
    },
    {
      "id": "T10",
      "name": "Pearson·Spearman·Kendall",
      "englishName": "Correlation family",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G05",
      "purpose": "동시 관측 변수의 선형·단조 관계를 탐색한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "multivariate"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "outliers_robust",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "상관계수와 산점도; 시계열 p값·CI는 의존성 보정",
      "procedure": [
        "동시 관측 변수의 선형·단조 관계를 탐색한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "동일 시간 동기성이 불명확하면 행 수준 동시 관계도 조건부 해석한다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Pearson·Spearman·Kendall",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Pearson·Spearman·Kendall의 관측 가능 영역"
    },
    {
      "id": "T11",
      "name": "부분상관·교란·교호작용",
      "englishName": "Partial relation and confounding",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G06",
      "purpose": "운전조건을 통제한 조건부 관계를 비교한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "multivariate",
        "controls"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "controls",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T10"
      ],
      "alternatives": [],
      "principle": "공변량 통제·층화·상호작용; 미측정 교란은 남음",
      "procedure": [
        "운전조건을 통제한 조건부 관계를 비교한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "부분상관·교란·교호작용",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 부분상관·교란·교호작용의 관측 가능 영역"
    },
    {
      "id": "T12",
      "name": "선형·다중·Polynomial 회귀",
      "englishName": "Regression family",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G09",
      "purpose": "설명변수로 응답의 조건부 평균을 모델링한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "multivariate",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "relation_linear",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T10"
      ],
      "alternatives": [],
      "principle": "y=f(X)+e; polynomial도 계수에 선형인 회귀",
      "procedure": [
        "설명변수로 응답의 조건부 평균을 모델링한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "예측 가능성과 인과성은 분리. 오차 독립·정규 가정은 주로 추론에 영향."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "sklearn Pipeline + LinearRegression/Ridge + PolynomialFeatures; train fit",
      "knowledgeNote": "선형·다중·Polynomial 회귀",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 선형·다중·Polynomial 회귀의 관측 가능 영역"
    },
    {
      "id": "T13",
      "name": "Robust Regression·잔차 진단",
      "englishName": "Robust regression and residual diagnostics",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G06",
      "purpose": "영향점·이분산·자기상관·비선형 잔차를 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "multivariate"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T12"
      ],
      "alternatives": [],
      "principle": "Huber/RANSAC·잔차 plot·구간별 편향 비교; 강건회귀가 원인 식별은 아님",
      "procedure": [
        "영향점·이분산·자기상관·비선형 잔차를 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Robust Regression·잔차 진단",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Robust Regression·잔차 진단의 관측 가능 영역"
    },
    {
      "id": "T14",
      "name": "VIF·특징 중복·공선성",
      "englishName": "Collinearity and redundancy",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G08",
      "purpose": "특징 간 중복과 회귀계수 불안정을 확인한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "multivariate",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "VIF=1/(1−Rj²); 임의 절대 cutoff 대신 목적별 민감도",
      "procedure": [
        "특징 간 중복과 회귀계수 불안정을 확인한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "VIF·특징 중복·공선성",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 VIF·특징 중복·공선성의 관측 가능 영역"
    },
    {
      "id": "T15",
      "name": "PCA·SVD 특징 추출",
      "englishName": "PCA and SVD",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G08",
      "purpose": "상관된 다변량 관측을 저차 구조로 요약한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "multivariate",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "train scaling → SVD/PCA; 분산 설명률은 고장 설명률과 다름",
      "procedure": [
        "상관된 다변량 관측을 저차 구조로 요약한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "PCA·SVD 특징 추출",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 PCA·SVD 특징 추출의 관측 가능 영역"
    },
    {
      "id": "T16",
      "name": "Mahalanobis Distance",
      "englishName": "Mahalanobis distance",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G09",
      "purpose": "기준 공분산을 고려한 다변량 거리를 계산한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "multivariate",
        "normal_train",
        "cov_invertible"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cov_invertible",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T15"
      ],
      "alternatives": [
        "M02"
      ],
      "principle": "D²=(x−μ)ᵀΣ⁻¹(x−μ); robust/shrinkage 공분산 대안",
      "procedure": [
        "기준 공분산을 고려한 다변량 거리를 계산한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Mahalanobis Distance",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Mahalanobis Distance의 관측 가능 영역"
    },
    {
      "id": "T17",
      "name": "K-means·GMM·계층 군집",
      "englishName": "Centroid distribution and hierarchical clustering",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G05",
      "purpose": "운전조건·분포의 군집 후보를 탐색한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "multivariate",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "거리/분포 가정·군집 수·seed·상태별 안정성 비교",
      "procedure": [
        "운전조건·분포의 군집 후보를 탐색한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "군집 ID를 실제 고장·공정 단계로 자동 명명하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "K-means·GMM·계층 군집",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 K-means·GMM·계층 군집의 관측 가능 영역"
    },
    {
      "id": "T18",
      "name": "DBSCAN·밀도 군집",
      "englishName": "DBSCAN",
      "domain": "stats",
      "subdomain": "관계·다변량",
      "gate": "G05",
      "purpose": "밀도 기반 군집과 외곽 관측을 탐색한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "multivariate"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "스케일·eps·min_samples 민감도; 고차원 거리 집중 검토",
      "procedure": [
        "밀도 기반 군집과 외곽 관측을 탐색한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "DBSCAN·밀도 군집",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 DBSCAN·밀도 군집의 관측 가능 영역"
    },
    {
      "id": "T19",
      "name": "다중검정·효과크기·CI",
      "englishName": "Multiplicity effect sizes and intervals",
      "domain": "stats",
      "subdomain": "추론·표본",
      "gate": "G10",
      "purpose": "여러 특징·가설의 탐색에서 과도한 유의성 해석을 줄인다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "effect_report",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "검정군 정의 → Holm/FDR 등 목적별 조정; 효과와 CI 병기",
      "procedure": [
        "여러 특징·가설의 탐색에서 과도한 유의성 해석을 줄인다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "nist"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "다중검정·효과크기·CI",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "forecast",
        "quality",
        "improve"
      ],
      "outputs": [
        "추정·효과크기·가정·적절한 불확실성 평가"
      ],
      "analysisTarget": "공통 프로젝트 대상과 다중검정·효과크기·CI의 관측 가능 영역"
    },
    {
      "id": "Q01",
      "name": "Phase I 안정성·합리적 부분군",
      "englishName": "Phase I stability",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G05",
      "purpose": "기준 공정의 특수원인·표본구조를 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "subgroups",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "관리상태와 규격 충족은 별도 판단",
      "procedure": [
        "기준 공정의 특수원인·표본구조를 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Phase I 안정성·합리적 부분군",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Phase I 안정성·합리적 부분군의 관측 가능 영역"
    },
    {
      "id": "Q02",
      "name": "I-MR 관리도",
      "englishName": "Individuals and moving range",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G09",
      "purpose": "개별 관측의 수준·연속차 변동을 감시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "phase1",
        "regime_known",
        "independent"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "phase1",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "normality",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [
        "Q08"
      ],
      "principle": "σwithin≈MRbar/1.128 (MR 길이2); I 한계=μ±3σ, MR UCL=3.267 MRbar",
      "procedure": [
        "개별 관측의 수준·연속차 변동을 감시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "I-MR 관리도",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 I-MR 관리도의 관측 가능 영역"
    },
    {
      "id": "Q03",
      "name": "Xbar-R·Xbar-S 관리도",
      "englishName": "Subgroup control charts",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G09",
      "purpose": "부분군 평균과 산포를 함께 감시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "phase1",
        "regime_known",
        "subgroups",
        "subgroup_n",
        "independent"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "phase1",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "subgroups",
          "value": "YES"
        },
        {
          "op": "gte",
          "id": "subgroup_n",
          "value": 2
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "normality",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [],
      "principle": "부분군 크기·변동에 맞는 상수 사용; n 범위는 설계 시 검토",
      "procedure": [
        "부분군 평균과 산포를 함께 감시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Xbar-R·Xbar-S 관리도",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Xbar-R·Xbar-S 관리도의 관측 가능 영역"
    },
    {
      "id": "Q04",
      "name": "p·np 불량품 관리도",
      "englishName": "p and np charts",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G09",
      "purpose": "검사수에 대한 불량품 비율·개수를 감시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "counts_defective",
        "phase1",
        "independent"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "counts_defective",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "phase1",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [],
      "principle": "p는 가변 검사수, np는 고정 검사수; 이항 가정·과산포 점검",
      "procedure": [
        "검사수에 대한 불량품 비율·개수를 감시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "p·np 불량품 관리도",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 p·np 불량품 관리도의 관측 가능 영역"
    },
    {
      "id": "Q05",
      "name": "c·u 결함 관리도",
      "englishName": "c and u charts",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G09",
      "purpose": "기회·노출 단위당 결함 수를 감시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "counts_defects",
        "phase1",
        "poisson_ok"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "counts_defects",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "phase1",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "poisson_ok",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [],
      "principle": "c는 동일 기회, u는 가변 기회/노출; 과산포 시 대안 검토",
      "procedure": [
        "기회·노출 단위당 결함 수를 감시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "c·u 결함 관리도",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 c·u 결함 관리도의 관측 가능 영역"
    },
    {
      "id": "Q06",
      "name": "EWMA·CUSUM",
      "englishName": "EWMA and CUSUM",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G09",
      "purpose": "작고 지속되는 평균 변화를 감시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "phase1",
        "regime_known",
        "independent"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "phase1",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "normality",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [
        "Q08"
      ],
      "principle": "EWMA zt=λxt+(1−λ)zt−1; λ·L / CUSUM k·h는 ARL로 검증",
      "procedure": [
        "작고 지속되는 평균 변화를 감시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "ewma",
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "EWMA·CUSUM",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 EWMA·CUSUM의 관측 가능 영역"
    },
    {
      "id": "Q07",
      "name": "Hotelling T²·PCA SPE/Q",
      "englishName": "Multivariate SPC",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G09",
      "purpose": "다변량 기준공간 내·외 이탈을 구분한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "phase1",
        "regime_known",
        "multivariate",
        "cov_invertible",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "phase1",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cov_invertible",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T15",
        "Q01"
      ],
      "alternatives": [],
      "principle": "T²는 모델 공간, Q/SPE는 재구성 잔차. 한계의 표본·분포 가정 검토",
      "procedure": [
        "다변량 기준공간 내·외 이탈을 구분한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Hotelling T²·PCA SPE/Q",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Hotelling T²·PCA SPE/Q의 관측 가능 영역"
    },
    {
      "id": "Q08",
      "name": "잔차·상태별 관리도",
      "englishName": "Residual and regime-specific control",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G09",
      "purpose": "운전조건·자기상관을 모델링한 후 이탈을 감시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "phase1",
        "regime_known",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "phase1",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "stationary",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "threshold_fixed",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T13",
        "Q01"
      ],
      "alternatives": [],
      "principle": "원자료가 아닌 적합한 잔차에 관리도; 잔차 의존성·조건별 FPR 검증",
      "procedure": [
        "운전조건·자기상관을 모델링한 후 이탈을 감시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "잔차·상태별 관리도",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 잔차·상태별 관리도의 관측 가능 영역"
    },
    {
      "id": "Q09",
      "name": "Cp·Cpk 안정 공정능력",
      "englishName": "Process capability indices",
      "domain": "sqc",
      "subdomain": "공정능력·성능",
      "gate": "G11",
      "purpose": "안정된 동일 공정의 규격 대비 단기 변동을 평가한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "quality_data",
        "specs",
        "spec_valid",
        "stable",
        "ms_quality",
        "independent",
        "normality",
        "within_sd"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "quality_data",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "specs",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "spec_valid",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "stable",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "ms_quality",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "independent",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normality",
          "value": "YES"
        },
        {
          "op": "gt",
          "id": "within_sd",
          "value": 0
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [
        "Q11"
      ],
      "principle": "Cp=(USL−LSL)/(6σwithin); Cpk=min(Cpu,Cpl); 단측이면 해당 지수만",
      "procedure": [
        "안정된 동일 공정의 규격 대비 단기 변동을 평가한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "불안정·이질 운전조건·단위 불일치에서 안정 공정능력 결론 금지."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "capability"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Cp·Cpk 안정 공정능력",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Cp·Cpk 안정 공정능력의 관측 가능 영역"
    },
    {
      "id": "Q10",
      "name": "Pp·Ppk 관측 공정성능",
      "englishName": "Observed process performance indices",
      "domain": "sqc",
      "subdomain": "공정능력·성능",
      "gate": "G11",
      "purpose": "정의한 기간의 전체 변동 대비 규격 성능을 기술한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "quality_data",
        "specs",
        "spec_valid",
        "sd"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "quality_data",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "specs",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "spec_valid",
          "value": "YES"
        },
        {
          "op": "gt",
          "id": "sd",
          "value": 0
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "stable",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normality",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "representative",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [],
      "principle": "Pp/Ppk는 전체 SD 사용; 불안정 시 관측 기간 기술치만",
      "procedure": [
        "정의한 기간의 전체 변동 대비 규격 성능을 기술한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "불안정 공정의 미래 품질 보증으로 사용할 수 없다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "capability",
        "design"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Pp·Ppk 관측 공정성능",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Pp·Ppk 관측 공정성능의 관측 가능 영역"
    },
    {
      "id": "Q11",
      "name": "비정규·분위수 공정능력",
      "englishName": "Non-normal capability",
      "domain": "sqc",
      "subdomain": "공정능력·성능",
      "gate": "G11",
      "purpose": "비정규 품질 분포에 맞는 규격 충족 확률을 추정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "quality_data",
        "specs",
        "spec_valid",
        "stable",
        "ms_quality",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "quality_data",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "specs",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "spec_valid",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "stable",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "ms_quality",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "representative",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [],
      "principle": "적합 분포·변환·비모수 분위수 비교; 꼬리 추정 CI 필수",
      "procedure": [
        "비정규 품질 분포에 맞는 규격 충족 확률을 추정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "비정규·분위수 공정능력",
      "maturity": "추가 검토",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 비정규·분위수 공정능력의 관측 가능 영역"
    },
    {
      "id": "Q12",
      "name": "ARL·오경보·검출지연 설계",
      "englishName": "ARL false alarms and detection delay",
      "domain": "sqc",
      "subdomain": "관리도·안정성",
      "gate": "G10",
      "purpose": "실제 의존성과 상태 구성에서 관리도 성능을 검증한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "phase1"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "phase1",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "regime_eval",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "delay_measurable",
          "value": "YES"
        }
      ],
      "dependencies": [
        "Q01"
      ],
      "alternatives": [],
      "principle": "기준기간 FPR + shift 시뮬레이션/실제 사건 지연; ARL 단위 명시",
      "procedure": [
        "실제 의존성과 상태 구성에서 관리도 성능을 검증한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "ARL·오경보·검출지연 설계",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 ARL·오경보·검출지연 설계의 관측 가능 영역"
    },
    {
      "id": "Q13",
      "name": "DPMO·기회 정의",
      "englishName": "Defects per million opportunities",
      "domain": "sqc",
      "subdomain": "공정능력·성능",
      "gate": "G11",
      "purpose": "단위당 결함 기회 기준으로 관측 결함 수준을 정리한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "counts_defects",
        "opportunities",
        "defects"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "counts_defects",
          "value": "YES"
        },
        {
          "op": "gt",
          "id": "opportunities",
          "value": 0
        },
        {
          "op": "known",
          "id": "defects"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "representative",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "DPMO=결함 수/총 기회 수×10⁶; 임의 1.5σ shift 미적용",
      "procedure": [
        "단위당 결함 기회 기준으로 관측 결함 수준을 정리한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "Sigma Level 환산은 단측/양측·shift 관례에 따라 달라져 자동 환산하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [
          "quality",
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "control"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "DPMO·기회 정의",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "quality",
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "quality",
        "improve"
      ],
      "outputs": [
        "기준 공정·관리통계·규격성능과 적용 범위"
      ],
      "analysisTarget": "공통 프로젝트 대상과 DPMO·기회 정의의 관측 가능 영역"
    },
    {
      "id": "I01",
      "name": "DMAIC·Control Plan",
      "englishName": "DMAIC and control plan",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G00",
      "purpose": "문제 정의부터 측정·분석·개선·관리의 증거를 연결한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "objective"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "ctq",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "각 단계의 산출물·담당·조치·재검증 조건 정의",
      "procedure": [
        "문제 정의부터 측정·분석·개선·관리의 증거를 연결한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [
          "improve",
          "quality"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "dmaic"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "DMAIC·Control Plan",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "improve",
          "quality"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve",
        "quality"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 DMAIC·Control Plan의 관측 가능 영역"
    },
    {
      "id": "I02",
      "name": "DMADV 설계 검토",
      "englishName": "DMADV",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G00",
      "purpose": "신규 공정·측정체계 설계 대안을 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "objective"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "ctq",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "Define–Measure–Analyze–Design–Verify; 기존 공정 개선 DMAIC와 목적 구분",
      "procedure": [
        "신규 공정·측정체계 설계 대안을 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [
          "improve"
        ],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "dmaic"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "DMADV 설계 검토",
      "maturity": "추가 검토",
      "applicability": {
        "op": "goal",
        "values": [
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 DMADV 설계 검토의 관측 가능 영역"
    },
    {
      "id": "I03",
      "name": "Pareto·Fishbone·5 Why",
      "englishName": "Pareto fishbone and 5 Why",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G06",
      "purpose": "손실·빈도 우선순위와 원인 후보를 구조화한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "objective"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "events_log",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "process_known",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "빈도·비용 Pareto → 원인 후보 → 검증할 증거",
      "procedure": [
        "손실·빈도 우선순위와 원인 후보를 구조화한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "아이디어·회고만으로 근본원인 검증 완료로 처리하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "improve",
          "diagnose",
          "quality"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "dmaic"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Pareto·Fishbone·5 Why",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "improve",
          "diagnose",
          "quality"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve",
        "diagnose",
        "quality"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Pareto·Fishbone·5 Why의 관측 가능 영역"
    },
    {
      "id": "I04",
      "name": "FMEA·조치 위험도",
      "englishName": "Failure mode and effects analysis",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G11",
      "purpose": "고장모드별 영향·탐지·예방 조치를 정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "objective"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "process_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "risk_review",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "고장모드별 영향·탐지·예방 조치를 정한다.",
      "procedure": [
        "고장모드별 영향·탐지·예방 조치를 정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "RPN 숫자만으로 모든 위험 우선순위를 자동 결정하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "improve",
          "diagnose",
          "quality"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "fmea"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "FMEA·조치 위험도",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "improve",
          "diagnose",
          "quality"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve",
        "diagnose",
        "quality"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 FMEA·조치 위험도의 관측 가능 영역"
    },
    {
      "id": "I05",
      "name": "MSA·Gage R&R",
      "englishName": "Measurement system analysis",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G02",
      "purpose": "측정 반복성과 측정자·부품 변동을 분해한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "repeated",
        "operators",
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "repeated",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "operators",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "ms_quality",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "crossed/nested 설계에 맞는 분산성분; 편향·선형성·안정성은 별도",
      "procedure": [
        "측정 반복성과 측정자·부품 변동을 분해한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "improve",
          "quality"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "msa"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "MSA·Gage R&R",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "improve",
          "quality"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve",
        "quality"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 MSA·Gage R&R의 관측 가능 영역"
    },
    {
      "id": "I06",
      "name": "DOE·Factorial Design",
      "englishName": "Factorial experimental design",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G11",
      "purpose": "제어변수의 효과와 교호작용을 실험으로 평가한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "doe_possible",
        "intervention",
        "controls",
        "ctq",
        "ms_quality"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "doe_possible",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "intervention",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "controls",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "ctq",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "ms_quality",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "stable",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D09"
      ],
      "alternatives": [],
      "principle": "인자·수준·반복·무작위화·블록·확인실험 계획",
      "procedure": [
        "제어변수의 효과와 교호작용을 실험으로 평가한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "설계 가능 판정은 실제 DOE 수행 완료가 아니다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "doe"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "DOE·Factorial Design",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 DOE·Factorial Design의 관측 가능 영역"
    },
    {
      "id": "I07",
      "name": "Response Surface 최적화",
      "englishName": "Response surface methodology",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G11",
      "purpose": "실험영역 안에서 응답곡면·제약 최적점을 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "doe_data",
        "controls",
        "quality_data",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "doe_data",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "controls",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "quality_data",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        }
      ],
      "dependencies": [
        "I06"
      ],
      "alternatives": [],
      "principle": "2차 응답면·적합결여·경계·확인 실험; 영역 밖 외삽 제한",
      "procedure": [
        "실험영역 안에서 응답곡면·제약 최적점을 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [
          "improve"
        ],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "doe"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Response Surface 최적화",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Response Surface 최적화의 관측 가능 영역"
    },
    {
      "id": "I08",
      "name": "원인 재현·Root Cause 검증",
      "englishName": "Root-cause validation",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G11",
      "purpose": "경쟁 가설을 점검·재현하고 실제 원인을 검증한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "true_fault",
        "cause_validated",
        "confounders"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "true_fault",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cause_validated",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "intervention_results",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D09"
      ],
      "alternatives": [],
      "principle": "검증한 원인·반증한 대안·조건 범위를 증거로 기록",
      "procedure": [
        "경쟁 가설을 점검·재현하고 실제 원인을 검증한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "improve",
          "diagnose"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 4,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "dmaic"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "원인 재현·Root Cause 검증",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "improve",
          "diagnose"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve",
        "diagnose"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 원인 재현·Root Cause 검증의 관측 가능 영역"
    },
    {
      "id": "I09",
      "name": "개입·개선 효과 검증",
      "englishName": "Intervention effect validation",
      "domain": "improve",
      "subdomain": "improve",
      "gate": "G11",
      "purpose": "실제 조치가 CTQ·가동 안정성을 개선했는지 평가한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "intervention_results",
        "ctq",
        "confounders",
        "ms_quality"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "intervention_results",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "ctq",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "confounders",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "ms_quality",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "external_validation",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "representative",
          "value": "YES"
        }
      ],
      "dependencies": [
        "I06"
      ],
      "alternatives": [],
      "principle": "대조·반복·사전 계획·불확실성·부작용·조건별 결과 확인",
      "procedure": [
        "실제 조치가 CTQ·가동 안정성을 개선했는지 평가한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [
          "improve"
        ],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 5,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "doe",
        "dmaic"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "개입·개선 효과 검증",
      "maturity": "핵심 구현",
      "applicability": {
        "op": "goal",
        "values": [
          "improve"
        ]
      },
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "improve"
      ],
      "outputs": [
        "설계/점검/조치 계획과 검증 증거"
      ],
      "analysisTarget": "공통 프로젝트 대상과 개입·개선 효과 검증의 관측 가능 영역"
    },
    {
      "id": "M01",
      "name": "정상 기준 Robust Baseline",
      "englishName": "Robust normal baseline",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "정상 분포의 분위수·MAD·IQR로 단순 기준을 만든다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "normal_train"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D06"
      ],
      "alternatives": [],
      "principle": "각 채널 AND/OR 합성의 FPR를 calibration에서 보정",
      "procedure": [
        "정상 분포의 분위수·MAD·IQR로 단순 기준을 만든다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "정상 기준 Robust Baseline",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 정상 기준 Robust Baseline의 관측 가능 영역"
    },
    {
      "id": "M02",
      "name": "Isolation Forest",
      "englishName": "Isolation Forest",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "격리하기 쉬운 다변량 관측에 이상 점수를 준다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "normal_train"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M01"
      ],
      "alternatives": [],
      "principle": "격리하기 쉬운 다변량 관측에 이상 점수를 준다.",
      "procedure": [
        "격리하기 쉬운 다변량 관측에 이상 점수를 준다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "IsolationForest; contamination은 실제 고장률로 간주하지 않음",
      "knowledgeNote": "Isolation Forest",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Isolation Forest의 관측 가능 영역"
    },
    {
      "id": "M03",
      "name": "One-Class SVM",
      "englishName": "One-Class SVM",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "정상 특징공간의 지지영역을 추정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "normal_train"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M01"
      ],
      "alternatives": [],
      "principle": "정상 특징공간의 지지영역을 추정한다.",
      "procedure": [
        "정상 특징공간의 지지영역을 추정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "Pipeline(StandardScaler, OneClassSVM); kernel·ν 민감도",
      "knowledgeNote": "One-Class SVM",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 One-Class SVM의 관측 가능 영역"
    },
    {
      "id": "M04",
      "name": "LOF·KNN 거리 이상탐지",
      "englishName": "Local density and neighbor scoring",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "국소 밀도·이웃 거리에 따른 이상 점수를 만든다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "normal_train"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M01"
      ],
      "alternatives": [],
      "principle": "국소 밀도·이웃 거리에 따른 이상 점수를 만든다.",
      "procedure": [
        "국소 밀도·이웃 거리에 따른 이상 점수를 만든다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "신규 관측이면 LOF novelty=True; 이웃 수·스케일 train 선택",
      "knowledgeNote": "LOF·KNN 거리 이상탐지",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 LOF·KNN 거리 이상탐지의 관측 가능 영역"
    },
    {
      "id": "M05",
      "name": "PCA 재구성·T² 이상탐지",
      "englishName": "PCA anomaly detection",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "기준 저차 공간과 잔차의 이탈을 감시한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "normal_train",
        "multivariate"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "cov_invertible",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "T15",
        "M01"
      ],
      "alternatives": [],
      "principle": "훈련 스케일·성분 수 고정 → T²·SPE → 별도 threshold 보정",
      "procedure": [
        "기준 저차 공간과 잔차의 이탈을 감시한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "PCA 재구성·T² 이상탐지",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 PCA 재구성·T² 이상탐지의 관측 가능 영역"
    },
    {
      "id": "M06",
      "name": "Logistic·Tree·Random Forest 분류",
      "englishName": "Supervised baseline classification",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "라벨에 대응하는 정상·이상 또는 고장유형을 학습한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "labels",
        "label_trusted",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "labels",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "label_trusted",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_events",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "validation_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M01"
      ],
      "alternatives": [],
      "principle": "목표 라벨·class weight·그룹 분할; 단순 모델부터 비교",
      "procedure": [
        "라벨에 대응하는 정상·이상 또는 고장유형을 학습한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "LogisticRegression/DecisionTreeClassifier/RandomForestClassifier + train-only preprocessing",
      "knowledgeNote": "Logistic·Tree·Random Forest 분류",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Logistic·Tree·Random Forest 분류의 관측 가능 영역"
    },
    {
      "id": "M07",
      "name": "Gradient Boosting·XGBoost·SVM",
      "englishName": "Nonlinear supervised modeling",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "비선형 분류·회귀 후보를 baseline과 비교한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "labels",
        "label_trusted",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "labels",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "label_trusted",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "validation_set",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_events",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M06"
      ],
      "alternatives": [],
      "principle": "비선형 분류·회귀 후보를 baseline과 비교한다.",
      "procedure": [
        "비선형 분류·회귀 후보를 baseline과 비교한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "HistGradientBoosting 또는 XGBoost/SVC; nested/group tuning",
      "knowledgeNote": "Gradient Boosting·XGBoost·SVM",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Gradient Boosting·XGBoost·SVM의 관측 가능 영역"
    },
    {
      "id": "M08",
      "name": "Autoencoder",
      "englishName": "Autoencoder",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "정상 재구성 오차를 이용한 이상 점수를 검토한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "normal_train",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "external_validation",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M01"
      ],
      "alternatives": [],
      "principle": "정상 재구성 오차를 이용한 이상 점수를 검토한다.",
      "procedure": [
        "정상 재구성 오차를 이용한 이상 점수를 검토한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "행 수보다 독립 운전영역·모델 용량·새 이상 일반화가 중요하다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Autoencoder",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Autoencoder의 관측 가능 영역"
    },
    {
      "id": "M09",
      "name": "시계열 예측·LSTM 잔차",
      "englishName": "Forecast residual and LSTM",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "미래 상태를 예측하고 예측 오차 이탈을 평가한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "time_series",
        "segmented",
        "temporal_split",
        "enough_samples"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "temporal_split",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_samples",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "validation_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M01"
      ],
      "alternatives": [],
      "principle": "naive/AR baseline → 비선형·LSTM; horizon·gap·recipe 경계 고정",
      "procedure": [
        "미래 상태를 예측하고 예측 오차 이탈을 평가한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "시계열 예측·LSTM 잔차",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 시계열 예측·LSTM 잔차의 관측 가능 영역"
    },
    {
      "id": "M10",
      "name": "Fault Isolation·Diagnosis",
      "englishName": "Fault isolation and diagnosis",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G11",
      "purpose": "어떤 고장 유형 또는 부위에 해당하는지 구분한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "true_fault",
        "label_trusted",
        "enough_events"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "true_fault",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "label_trusted",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_events",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "sensor_location",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "controls",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M06"
      ],
      "alternatives": [],
      "principle": "어떤 고장 유형 또는 부위에 해당하는지 구분한다.",
      "procedure": [
        "어떤 고장 유형 또는 부위에 해당하는지 구분한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "정상/이상 이진 라벨만으로 실제 부위·원인 진단은 불가."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Fault Isolation·Diagnosis",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Fault Isolation·Diagnosis의 관측 가능 영역"
    },
    {
      "id": "M11",
      "name": "RUL·생존분석",
      "englishName": "Remaining useful life and survival",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G09",
      "purpose": "고장·중도절단 이력으로 수명 불확실성을 예측한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "rul_history",
        "enough_events",
        "temporal_split",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "rul_history",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "enough_events",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "temporal_split",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "external_validation",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "censoring·정비 정책·열화 경로·시간 의존 공변량 고려",
      "procedure": [
        "고장·중도절단 이력으로 수명 불확실성을 예측한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "정상·이상 두 CSV만으로 잔여수명을 학습할 수 없다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "RUL·생존분석",
      "maturity": "추가 검토",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 RUL·생존분석의 관측 가능 영역"
    },
    {
      "id": "M12",
      "name": "OOD·Operating Support·Abstain",
      "englishName": "Operating support OOD and abstention",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G11",
      "purpose": "학습 범위를 벗어난 관측과 미평가를 구분해 조치한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "normal_train",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "abstain_policy",
          "value": "YES"
        }
      ],
      "dependencies": [
        "M01"
      ],
      "alternatives": [],
      "principle": "지원영역 밖 → 새 조건/추가 점검; 정상·고장으로 자동 치환하지 않음",
      "procedure": [
        "학습 범위를 벗어난 관측과 미평가를 구분해 조치한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "outliers"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "OOD·Operating Support·Abstain",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 OOD·Operating Support·Abstain의 관측 가능 영역"
    },
    {
      "id": "M13",
      "name": "Feature Selection·Stability",
      "englishName": "Feature selection and stability",
      "domain": "ml",
      "subdomain": "ml",
      "gate": "G08",
      "purpose": "중복·불안정 특징을 줄이고 운전영역별 성능을 비교한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "validation_set",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_eval",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D06"
      ],
      "alternatives": [],
      "principle": "선택·스케일·PCA·임퓨팅을 train/inner fold 안에서만 fit",
      "procedure": [
        "중복·불안정 특징을 줄이고 운전영역별 성능을 비교한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "leakage",
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Feature Selection·Stability",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "detect",
        "diagnose",
        "forecast",
        "quality"
      ],
      "outputs": [
        "모델·예측/이상 점수·운전 지원영역"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Feature Selection·Stability의 관측 가능 영역"
    },
    {
      "id": "E01",
      "name": "시간·그룹·누수 분할 설계",
      "englishName": "Temporal and grouped split design",
      "domain": "validation",
      "subdomain": "validation",
      "gate": "G02",
      "purpose": "Train·선택 Validation·Calibration·최종 Test를 분리한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "data_present"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "data_present",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "groups",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "temporal_split",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "동일 사건·중첩 window·cycle·인접 의존구간은 분할 양쪽 공유 금지",
      "procedure": [
        "Train·선택 Validation·Calibration·최종 Test를 분리한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "leakage",
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "시간·그룹·누수 분할 설계",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "분할·성능·미평가·강건성·조치·재현성 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 시간·그룹·누수 분할 설계의 관측 가능 영역"
    },
    {
      "id": "E02",
      "name": "고정 Test 검출 성능 평가",
      "englishName": "Fixed test evaluation",
      "domain": "validation",
      "subdomain": "validation",
      "gate": "G10",
      "purpose": "독립 Test에서 오경보·미검출·PR-AUC·ROC-AUC를 평가한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "test_set",
        "labels",
        "label_trusted",
        "leakage_checked",
        "threshold_fixed",
        "abstain_policy"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "test_set",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "labels",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "label_trusted",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "leakage_checked",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "threshold_fixed",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "abstain_policy",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "enough_events",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_eval",
          "value": "YES"
        }
      ],
      "dependencies": [
        "E01"
      ],
      "alternatives": [],
      "principle": "판정 가능 기준 혼동행렬 + 사건/시간별 경보 + CI; 양/음성 둘 다 있어야 일부 지표 정의",
      "procedure": [
        "독립 Test에서 오경보·미검출·PR-AUC·ROC-AUC를 평가한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "Calibration에 threshold를 맞춘 뒤 같은 자료의 FPR는 독립 Test 성능이 아니다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "고정 Test 검출 성능 평가",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "분할·성능·미평가·강건성·조치·재현성 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 고정 Test 검출 성능 평가의 관측 가능 영역"
    },
    {
      "id": "E03",
      "name": "Coverage·미평가·검출 수율",
      "englishName": "Detection coverage and abstention",
      "domain": "validation",
      "subdomain": "validation",
      "gate": "G10",
      "purpose": "대상 전체 중 실제 판정 가능한 비율과 제외 이유를 보고한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "data_present"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "data_present",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "abstain_policy",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "Coverage=판정가능/전체; 조건부 검출률=TP/(TP+FN); 전체 양성 확인 수율=TP/전체양성",
      "procedure": [
        "대상 전체 중 실제 판정 가능한 비율과 제외 이유를 보고한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "미평가 양성을 FN으로 자동 치환하지 않는다. 수율은 모델 recall과 다르다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Coverage·미평가·검출 수율",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "분할·성능·미평가·강건성·조치·재현성 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Coverage·미평가·검출 수율의 관측 가능 영역"
    },
    {
      "id": "E04",
      "name": "사건 검출·지연·알람 정책",
      "englishName": "Event detection and delay",
      "domain": "validation",
      "subdomain": "validation",
      "gate": "G10",
      "purpose": "경보 지속·hysteresis·reset과 사건 단위 검출 지연을 검증한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "events_log",
        "delay_measurable"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "events_log",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "delay_measurable",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "threshold_fixed",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "risk_review",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "시간당 경보·사건별 지연·미관측 사건 분리; 연속 행 경보를 독립 사건으로 세지 않음",
      "procedure": [
        "경보 지속·hysteresis·reset과 사건 단위 검출 지연을 검증한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "사건 검출·지연·알람 정책",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "분할·성능·미평가·강건성·조치·재현성 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 사건 검출·지연·알람 정책의 관측 가능 영역"
    },
    {
      "id": "E05",
      "name": "파라미터·Gap·Boundary 민감도",
      "englishName": "Sensitivity and robustness",
      "domain": "validation",
      "subdomain": "validation",
      "gate": "G10",
      "purpose": "분할·피크·필터·윈도우·경계 설정의 영향을 비교한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "고정 표본·canonical interval 매칭 + coverage 병기; 유리한 설정만 선택하지 않음",
      "procedure": [
        "분할·피크·필터·윈도우·경계 설정의 영향을 비교한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "cv"
      ],
      "kampExample": "기존 27개 설정의 검출된 이상 cycle은 모두 형태 이탈이나, canonical 8개 매칭률은 37.5–100%. 표본 선택 안정성과 조건부 검출률을 분리.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "파라미터·Gap·Boundary 민감도",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "분할·성능·미평가·강건성·조치·재현성 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 파라미터·Gap·Boundary 민감도의 관측 가능 영역"
    },
    {
      "id": "E06",
      "name": "Ablation·해석·외부 검증",
      "englishName": "Ablation interpretation and external validation",
      "domain": "validation",
      "subdomain": "validation",
      "gate": "G10",
      "purpose": "특징·모델의 추가 가치와 새 날짜·설비 일반화를 평가한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "features_ready",
        "validation_set"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "validation_set",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "external_validation",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_eval",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "baseline 대비 독립 단위 성능 변화·CI·조건별 실패 분석; SHAP는 인과 아님",
      "procedure": [
        "특징·모델의 추가 가치와 새 날짜·설비 일반화를 평가한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Ablation·해석·외부 검증",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "분할·성능·미평가·강건성·조치·재현성 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Ablation·해석·외부 검증의 관측 가능 영역"
    },
    {
      "id": "E07",
      "name": "점검·조치·재검증 의사결정",
      "englishName": "Engineering action and verification",
      "domain": "validation",
      "subdomain": "validation",
      "gate": "G11",
      "purpose": "데이터 오류·새 운전조건·이상 패턴·원인 검증 상태별 조치를 정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "objective"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "objective",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "risk_review",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "true_fault",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cause_validated",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "증거 수준 + 운전 지원영역 + 영향도 + 추가 점검 → 담당·기한·재검증",
      "procedure": [
        "데이터 오류·새 운전조건·이상 패턴·원인 검증 상태별 조치를 정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "자동 설비 정지·PLC 제어·원인 확정은 수행하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 3,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "점검·조치·재검증 의사결정",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "분할·성능·미평가·강건성·조치·재현성 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 점검·조치·재검증 의사결정의 관측 가능 영역"
    },
    {
      "id": "E08",
      "name": "환경·버전·판단 기록",
      "englishName": "Reproducibility and decision log",
      "domain": "validation",
      "subdomain": "validation",
      "gate": "G12",
      "purpose": "입력·규칙·데이터 버전·결과·미검증 사항을 재현 가능하게 남긴다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "data_present"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "data_present",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "reproducible",
          "value": "YES"
        }
      ],
      "dependencies": [],
      "alternatives": [],
      "principle": "설정 JSON + 계획 Markdown을 수동 저장; 데이터 해시·코드·seed·실행 순서 기록",
      "procedure": [
        "입력·규칙·데이터 버전·결과·미검증 사항을 재현 가능하게 남긴다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "cv"
      ],
      "kampExample": "KAMP에서는 현재 공통 조건을 먼저 확인하고 적용 여부를 판단한다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "환경·버전·판단 기록",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "candidate",
        "evidence": "추가 검토 후보. KAMP에서 실제 수행했다는 의미가 아님"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose",
        "forecast",
        "quality",
        "improve",
        "modal"
      ],
      "outputs": [
        "분할·성능·미평가·강건성·조치·재현성 기록"
      ],
      "analysisTarget": "공통 프로젝트 대상과 환경·버전·판단 기록의 관측 가능 영역"
    },
    {
      "id": "K01",
      "name": "KAMP Rolling RMS-IQR·Missed",
      "englishName": "KAMP RMS-IQR and missed analysis",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G05",
      "purpose": "10행 RMS와 정상 IQR fences를 검토하고 미평가를 분리한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "time_series",
        "segmented",
        "normal_train"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S02"
      ],
      "alternatives": [],
      "principle": "채널별 Q1−1.5IQR, Q3+1.5IQR; OR 결합; 10행 미만은 abstain",
      "procedure": [
        "10행 RMS와 정상 IQR fences를 검토하고 미평가를 분리한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "기존 전체 정상 threshold는 Holdout 오경보 평가에 누수. 1.5는 프로젝트 선택값이다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "현재 전체 정상 기준: 이상 235 검출 / 193 missed / 172 not_evaluable. 초기 341/259와 정의가 다르다.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "KAMP Rolling RMS-IQR·Missed",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 KAMP Rolling RMS-IQR·Missed의 관측 가능 영역"
    },
    {
      "id": "K02",
      "name": "AI2 Anchor·Cycle 검증",
      "englishName": "AI2 anchor and cycle validation",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G06",
      "purpose": "AI2 반복구조 후보를 외부 기준·민감도로 검증한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "periodic",
        "segmented"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "periodic",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "process_known",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S03",
        "S04"
      ],
      "alternatives": [],
      "principle": "median3·distance12·prominence0.5 SD는 기존 설정. Peak·ACF·PSD·복귀오차로 대조",
      "procedure": [
        "AI2 반복구조 후보를 외부 기준·민감도로 검증한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "정상 후보 475개, 중앙값 1.7초; 이상 후보 8개. 실제 스트로크 확정 아님.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "AI2 Anchor·Cycle 검증",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 AI2 Anchor·Cycle 검증의 관측 가능 영역"
    },
    {
      "id": "K03",
      "name": "Return-to-start Error",
      "englishName": "Return-to-start error",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G06",
      "purpose": "특정 lag 뒤 값이 얼마나 원 수준으로 돌아오는지 비교한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "numeric",
        "segmented",
        "uniform"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "uniform",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "record_sufficient",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S03"
      ],
      "alternatives": [],
      "principle": "기존 구현: |x[17]−x[0]|/ptp(segment) 및 lag=5·8·10·17·20의 구간 내 쌍별 복귀오차. 유효 쌍 수·정규화 정의를 함께 기록.",
      "procedure": [
        "특정 lag 뒤 값이 얼마나 원 수준으로 돌아오는지 비교한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "기존 02_Cycle_Validation에서 lag=5·8·10·17·20 비교. 단일 lag 유리성만으로 실제 Cycle 단정 금지.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Return-to-start Error",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Return-to-start Error의 관측 가능 영역"
    },
    {
      "id": "K04",
      "name": "Cycle Timing Deviation·Support",
      "englishName": "Timing deviation and operating support",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G08",
      "purpose": "반복 시간과 전류 수준의 정상 지원영역을 분리한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "full_cycle",
        "cycle_valid",
        "normal_train"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "full_cycle",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cycle_valid",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "K02"
      ],
      "alternatives": [],
      "principle": "DT=|T−Tref|/Tref; T·I의 0.5–99.5% 분위수 IN/OUT",
      "procedure": [
        "반복 시간과 전류 수준의 정상 지원영역을 분리한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "이상 8개에서 Timing IN + Current IN=0. 따라서 timing에 독립인 응답 이탈 성능은 미검증.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Cycle Timing Deviation·Support",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Cycle Timing Deviation·Support의 관측 가능 영역"
    },
    {
      "id": "K05",
      "name": "PORD · 프로젝트 정의 지표",
      "englishName": "PORD project-defined metric",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G09",
      "purpose": "전류 RMS에 조건부인 진동 RMS의 회귀 잔차 이탈을 측정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "full_cycle",
        "normal_train",
        "features_ready",
        "multivariate"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "full_cycle",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "multivariate",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cycle_valid",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sync",
          "value": "YES"
        }
      ],
      "dependencies": [
        "K04",
        "T12"
      ],
      "alternatives": [],
      "principle": "zj=(Vj−Vhatj−잔차평균)/잔차SD; PORD=max|zj|; train I 범위 밖은 미평가",
      "procedure": [
        "전류 RMS에 조건부인 진동 RMS의 회귀 잔차 이탈을 측정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "프로젝트 명칭 Pump는 센서가 펌프에 붙었다는 근거가 아니다. 압력·힘·인과·물리 전달함수 지표가 아니다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "재실행: 330 train / 145 holdout. 이상 8개 중 I in-range 3개가 3개 검출, 5개 OOD. strict T/I IN 표본 0.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "PORD",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 PORD · 프로젝트 정의 지표의 관측 가능 영역"
    },
    {
      "id": "K06",
      "name": "CNVG · 프로젝트 정의 지표",
      "englishName": "CNVG project-defined metric",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G09",
      "purpose": "기준 중앙값으로 정규화한 진동/전류 비율 이탈을 본다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "full_cycle",
        "features_ready",
        "normal_train"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "full_cycle",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cycle_valid",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        }
      ],
      "dependencies": [
        "K04"
      ],
      "alternatives": [],
      "principle": "Gj=(Vj/median Vj)/(I/median I); CNVG=max|ln(Gj/median Gj)|",
      "procedure": [
        "기준 중앙값으로 정규화한 진동/전류 비율 이탈을 본다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "전류 분모가 작을 때 불안정. 전류 정규화로 조건 의존성이 제거되었다고 단정하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "현재 I in-range 이상 3/3 검출; Holdout FPR=3/145. Current–CNVG rho=−0.3843.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "CNVG",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 CNVG · 프로젝트 정의 지표의 관측 가능 영역"
    },
    {
      "id": "K07",
      "name": "Cycle Harmonic Share",
      "englishName": "Cycle harmonic share",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G08",
      "purpose": "위상 정규화 파형의 저차 DFT 성분 비율을 비교한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "full_cycle",
        "cycle_valid"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "full_cycle",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cycle_valid",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S17"
      ],
      "alternatives": [],
      "principle": "32점 보간 파형 rFFT의 DC 제외 제곱진폭 비율. endpoint·Nyquist 가중 정의 고정",
      "procedure": [
        "위상 정규화 파형의 저차 DFT 성분 비율을 비교한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "원 고주파 대역의 진동 에너지나 32개 독립 측정값이 아니다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 2,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "관측·계산 근거는 KAMP 감사 보고서를 확인. 적용 가능은 현재 데이터에서의 가설 검토 허용 범위.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Cycle Harmonic Share",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Cycle Harmonic Share의 관측 가능 영역"
    },
    {
      "id": "K08",
      "name": "Cycle Template RMSE·Correlation",
      "englishName": "Cycle template deviation",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G09",
      "purpose": "정상 위상 파형과의 형태 차이를 측정한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "full_cycle",
        "cycle_valid",
        "normal_train"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "full_cycle",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cycle_valid",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cycle_valid",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S17"
      ],
      "alternatives": [],
      "principle": "train 평균 template, 위상·z 정규화 후 RMSE와 corr",
      "procedure": [
        "정상 위상 파형과의 형태 차이를 측정한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "같은 z정규화 조건에서 RMSE와 corr는 수학적으로 강하게 연결된다. 독립 증거 두 개로 세지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "현재 train 99% threshold 0.1895, holdout 1/145 경보, 이상 8/8 형태 이탈. 전체 이상 행 coverage 21%.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Cycle Template RMSE·Correlation",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Cycle Template RMSE·Correlation의 관측 가능 영역"
    },
    {
      "id": "K09",
      "name": "OCVT · 프로젝트 정의 지표",
      "englishName": "OCVT project-defined metric",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G09",
      "purpose": "사이클 기본파의 진동/전류 복소비와 상대 위상 이탈을 본다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "full_cycle",
        "normal_train",
        "sync",
        "features_ready"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "full_cycle",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "sync",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "features_ready",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "cycle_valid",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "calibration_set",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "regime_known",
          "value": "YES"
        }
      ],
      "dependencies": [
        "K04"
      ],
      "alternatives": [],
      "principle": "Hj=Vj,1/(I1+ε); 로그 크기·원형 위상 편차를 train 99%값으로 정규화 후 최대",
      "procedure": [
        "사이클 기본파의 진동/전류 복소비와 상대 위상 이탈을 본다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "전류=가진력 입증이 없으므로 기계 FRF가 아니다. ε는 작은 분모를 통계적으로 신뢰 가능하게 만들지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 3,
        "goals": [],
        "cost": 3,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": false
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "재실행 Holdout 4/145 경보, 이상 6/8. ensemble harmonic coherence는 일반 Welch coherence와 구별.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "OCVT",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 OCVT · 프로젝트 정의 지표의 관측 가능 영역"
    },
    {
      "id": "K10",
      "name": "Partial Cycle·국소 패턴 경로",
      "englishName": "Partial-cycle analysis",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G08",
      "purpose": "완전 Cycle 밖의 짧은 구간을 별도 분석한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "partial_cycle",
        "segmented",
        "numeric"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "partial_cycle",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "validation_set",
          "value": "YES"
        }
      ],
      "dependencies": [
        "S02"
      ],
      "alternatives": [],
      "principle": "Segment 특징·짧은 trailing window·phase-unknown 국소 template; 경계·OOD abstain",
      "procedure": [
        "완전 Cycle 밖의 짧은 구간을 별도 분석한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "국소 5행을 가상의 완전 Cycle로 간주하지 않으며 실제 성능은 새 분할로 평가해야 한다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "이상 474/600행이 full-cycle 범위 밖. 04_current_vibration의 국소 window·진행 순서 분석을 개선 후보로 유지.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Partial Cycle·국소 패턴 경로",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Partial Cycle·국소 패턴 경로의 관측 가능 영역"
    },
    {
      "id": "K11",
      "name": "Low-RMS Regime·Coupling",
      "englishName": "Low-RMS regime and coupling",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G06",
      "purpose": "낮은 RMS 정상 상태에서도 관계·주기·형태가 유지되는지 본다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "normal_train",
        "numeric",
        "time_series"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "normal_train",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "numeric",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "controls",
          "value": "YES"
        }
      ],
      "dependencies": [
        "D07",
        "T10"
      ],
      "alternatives": [],
      "principle": "기존 elapsed 3600–4300초는 탐색 구간; 다른 날짜에는 재사용하지 않음",
      "procedure": [
        "낮은 RMS 정상 상태에서도 관계·주기·형태가 유지되는지 본다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 1,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 2,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp",
        "kamp_report",
        "fbg_paper",
        "accumulator_paper"
      ],
      "kampExample": "기존 03/04에서 amplitude 변화와 상대 파형 변화, 회귀 slope·잔차를 대조.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Low-RMS Regime·Coupling",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Low-RMS Regime·Coupling의 관측 가능 영역"
    },
    {
      "id": "K12",
      "name": "Full Cycle·Gap Coverage 감사",
      "englishName": "Full-cycle and gap coverage",
      "domain": "kamp",
      "subdomain": "kamp",
      "gate": "G10",
      "purpose": "완전 경계·부분 구간·짧은 Segment·지원영역 밖의 분모를 분리한다.",
      "analysisUnit": "공통 입력의 분석·평가 단위; 방법 설명의 요구 단위 우선",
      "inputs": [
        "time_series",
        "segmented"
      ],
      "requiredRules": [
        {
          "op": "is",
          "id": "time_series",
          "value": "YES"
        },
        {
          "op": "is",
          "id": "segmented",
          "value": "YES"
        }
      ],
      "recommendedRules": [
        {
          "op": "is",
          "id": "abstain_policy",
          "value": "YES"
        }
      ],
      "dependencies": [
        "E03",
        "K02"
      ],
      "alternatives": [],
      "principle": "겹친 cycle endpoint는 고유 행 합집합으로 계산; gap 시간은 관측시간에 포함하지 않음",
      "procedure": [
        "완전 경계·부분 구간·짧은 Segment·지원영역 밖의 분모를 분리한다.",
        "해당 분석 단위를 고정하고 전제 조건 및 결측 정책을 확인한다.",
        "학습·보정·검증 범위를 기록하고 결과와 미평가 범위를 함께 남긴다."
      ],
      "limitations": [
        "현재 자료의 관측 범위에 한정한다. 방법 적용 가능은 수행 완료나 원인 검증을 뜻하지 않는다."
      ],
      "wrongInterpretation": "이 결과만으로 고장 원인·제품 불량·개선 효과까지 확정하는 해석은 허용되지 않는다.",
      "priorityRules": {
        "base": 0,
        "goals": [],
        "cost": 1,
        "explainability": "물리·통계적 근거를 상세에서 확인",
        "baseline": true
      },
      "interpretationLevel": {
        "ceiling": 1,
        "nextEvidence": "L3 이상은 위치·단위·운전조건·경쟁 가설 검토, L4는 원인 재현, L5는 개입 효과 검증 필요."
      },
      "references": [
        "kamp"
      ],
      "kampExample": "정상 8258/19999행=41.29%; 이상 126/600행=21.00%.",
      "pythonDirection": "선택한 분석 단위로 특징 테이블을 만들고 fit 범위를 명시한 함수로 구현.",
      "knowledgeNote": "Full Cycle·Gap Coverage 감사",
      "maturity": "핵심 구현",
      "applicability": null,
      "kampUsage": {
        "implementation": "existing",
        "evidence": "첨부 코드 및 재실행 결과; 세부 정의는 감사 보고서"
      },
      "purposeTags": [
        "explore",
        "detect",
        "diagnose"
      ],
      "outputs": [
        "프로젝트 정의 특징·경계·지원영역·미평가 집계"
      ],
      "analysisTarget": "공통 프로젝트 대상과 Full Cycle·Gap Coverage 감사의 관측 가능 영역"
    }
  ],
  "presets": [
    {
      "id": "blank",
      "name": "Blank Project",
      "notice": "모든 입력은 미확인·빈 값. 다시 열면 선택한 기본 Preset으로 초기화될 수 있습니다.",
      "values": {}
    },
    {
      "id": "kamp",
      "name": "KAMP · 현재 첨부 파일",
      "notice": "실제 CSV·코드 재계산(2026-11-28). 원 취득주파수·센서 단위/위치·독립 고장사건 수는 미확인. 아래 계산기는 RMS 평가를 기본 표시하며 cycle coverage는 다른 분모입니다.",
      "values": {
        "project_name": "KAMP · 유압식 파인블랭킹 프레스",
        "asset": "제공 맥락: 유압식 파인블랭킹 프레스",
        "goal": "detect",
        "unit": "segment",
        "target_metric": "사건별 검출·오경보·지연·Coverage; 독립 고장 사건 수 미확인",
        "objective": "YES",
        "data_present": "YES",
        "numeric": "YES",
        "time_series": "YES",
        "multivariate": "YES",
        "labels": "YES",
        "periodic": "YES",
        "rows": 20599,
        "normal_rows": 19999,
        "abnormal_rows": 600,
        "normal_segments": 599,
        "abnormal_segments": 21,
        "channels": 3,
        "timestamps": "YES",
        "uniform": "YES",
        "gaps": "YES",
        "segmented": "YES",
        "missing_checked": "YES",
        "equipment_known": "YES",
        "normal_train": "YES",
        "groups": "YES",
        "group_split": "YES",
        "fs": 10,
        "dt": 0.1,
        "n_min": 1,
        "n": 37,
        "n_max": 50,
        "record_total": 1997.9,
        "cycle_time": 1.7,
        "full_cycle": "YES",
        "partial_cycle": "YES",
        "abstain_policy": "YES",
        "test_set": "NO",
        "external_validation": "NO",
        "quality_data": "NO",
        "specs": "NO",
        "true_fault": "UNKNOWN",
        "features_ready": "YES",
        "regime_known": "UNKNOWN",
        "cycle_valid": "UNKNOWN",
        "fmax": null,
        "df_target": null,
        "cycle_covered": 126,
        "coverage_total": 600,
        "tp": 235,
        "fn": 193,
        "fp": 75,
        "tn": 14796,
        "abstain_pos": 172,
        "abstain_neg": 5128
      }
    },
    {
      "id": "rotating",
      "name": "가상 · 고속 회전기계",
      "notice": "모든 수치는 설명용 가상 예시. 실제 설비 사양 아님.",
      "values": {
        "objective": "YES",
        "data_present": "YES",
        "numeric": "YES",
        "time_series": "YES",
        "uniform": "YES",
        "segmented": "YES",
        "groups": "YES",
        "group_split": "YES",
        "missing_checked": "YES",
        "normal_train": "YES",
        "features_ready": "YES",
        "regime_known": "YES",
        "abstain_policy": "YES",
        "project_name": "가상 예시 · 고속 회전기계",
        "asset": "예시 펌프·모터",
        "goal": "diagnose",
        "unit": "window",
        "fs": 25600,
        "dt": 3.90625e-05,
        "n": 256000,
        "n_max": 256000,
        "raw_waveform": "YES",
        "anti_alias": "YES",
        "bandwidth": 10000,
        "fmax": 5000,
        "df_target": 1,
        "rpm": 1800,
        "rpm_known": "YES",
        "speed_variable": "NO",
        "tach": "YES",
        "response_vibration": "YES",
        "sensor_location": "YES",
        "sensor_direction": "YES",
        "units_known": "YES",
        "sync": "YES",
        "calibrated": "YES",
        "snr": "YES",
        "record_sufficient": "YES",
        "multi_windows": "YES",
        "linear": "YES",
        "time_invariant": "YES",
        "force_measured": "NO",
        "ambient": "UNKNOWN",
        "bearing_geometry": "UNKNOWN",
        "gear_teeth": "UNKNOWN",
        "stft_n": 2048,
        "overlap": 1024,
        "nfft": 256000,
        "full_cycle": "NO",
        "partial_cycle": "NO",
        "quality_data": "NO",
        "specs": "NO"
      }
    },
    {
      "id": "semiconductor",
      "name": "가상 · 반도체 저속 Trend",
      "notice": "모든 수치는 설명용 가상 예시. 특정 회사 또는 설비 사양 아님.",
      "values": {
        "objective": "YES",
        "data_present": "YES",
        "numeric": "YES",
        "time_series": "YES",
        "uniform": "YES",
        "segmented": "YES",
        "groups": "YES",
        "group_split": "YES",
        "missing_checked": "YES",
        "normal_train": "YES",
        "features_ready": "YES",
        "regime_known": "YES",
        "abstain_policy": "YES",
        "project_name": "가상 예시 · 반도체 저속 Trend",
        "asset": "회사·설비와 무관한 설명용 Trend",
        "goal": "detect",
        "unit": "event",
        "fs": 1,
        "dt": 1,
        "n": 3600,
        "n_max": 3600,
        "raw_waveform": "NO",
        "aggregate_known": "YES",
        "events_log": "YES",
        "controls": "YES",
        "labels": "YES",
        "label_trusted": "YES",
        "sync": "YES",
        "events": 6,
        "enough_events": "UNKNOWN",
        "test_set": "NO",
        "quality_data": "NO",
        "specs": "NO",
        "delay_measurable": "YES",
        "online": "YES",
        "fmax": 0.1,
        "df_target": 0.01
      }
    },
    {
      "id": "quality",
      "name": "가상 · 제조 품질관리",
      "notice": "모든 수치는 설명용 가상 예시. 실제 제품 규격 아님.",
      "values": {
        "objective": "YES",
        "data_present": "YES",
        "numeric": "YES",
        "time_series": "YES",
        "uniform": "YES",
        "segmented": "YES",
        "groups": "YES",
        "group_split": "YES",
        "missing_checked": "YES",
        "normal_train": "YES",
        "features_ready": "YES",
        "regime_known": "YES",
        "abstain_policy": "YES",
        "project_name": "가상 예시 · 제조 품질관리",
        "asset": "설명용 제품 치수 공정",
        "goal": "quality",
        "unit": "lot",
        "quality_goal": "YES",
        "quality_data": "YES",
        "specs": "YES",
        "lsl": 9.8,
        "usl": 10.2,
        "mean": 10.01,
        "sd": 0.05,
        "within_sd": 0.04,
        "stable": "YES",
        "ms_quality": "YES",
        "normality": "YES",
        "independent": "YES",
        "subgroups": "YES",
        "subgroup_n": 5,
        "phase1": "YES",
        "ctq": "YES",
        "repeated": "YES",
        "operators": "YES",
        "doe_possible": "YES",
        "intervention": "YES",
        "controls": "YES",
        "enough_samples": "YES",
        "raw_waveform": "NO",
        "rows": 500,
        "group_count": 3
      }
    }
  ],
  "references": [
    {
      "id": "scipy_signal",
      "title": "SciPy Signal Processing",
      "url": "https://docs.scipy.org/doc/scipy/tutorial/signal.html",
      "scope": "공개 문서: 저장 신호의 스펙트럼, 창, 필터. 원 센서 사양을 보증하지 않음.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "peaks",
      "title": "SciPy find_peaks",
      "url": "https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.find_peaks.html",
      "scope": "distance는 최소 피크 간격; 민감도 검증은 별도.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "coherence",
      "title": "SciPy coherence",
      "url": "https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.coherence.html",
      "scope": "Welch 기반 magnitude-squared coherence 정의.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "stats",
      "title": "SciPy 독립표본 평균 검정",
      "url": "https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html",
      "scope": "독립성 및 equal_var 구분. 다른 검정 세부 선택은 개별 검토.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "bootstrap",
      "title": "SciPy bootstrap",
      "url": "https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html",
      "scope": "일반 bootstrap 설명; 시계열에는 독립 재표집을 그대로 적용하지 않음.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "nist",
      "title": "NIST Engineering Statistics Handbook",
      "url": "https://www.itl.nist.gov/div898/handbook/",
      "scope": "공개 핸드북: 탐색, 추론, 측정 및 품질관리. 전체 교재 정독을 의미하지 않음.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "capability",
      "title": "NIST Process Capability",
      "url": "https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm",
      "scope": "안정 공정·규격·분포 가정 및 능력지수 식. 보편적 최소 표본 수는 시스템에 고정하지 않음.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "control",
      "title": "NIST Variables Control Charts",
      "url": "https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm",
      "scope": "관리한계와 공정 변동의 관계.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "ewma",
      "title": "NIST EWMA",
      "url": "https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm",
      "scope": "가중 누적통계와 작은 변화 감시.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "doe",
      "title": "NIST Process Improvement / DOE",
      "url": "https://www.itl.nist.gov/div898/handbook/pri/pri.htm",
      "scope": "설계, 변수 선택, 잔차 점검, 확인 실험.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "leakage",
      "title": "scikit-learn Common Pitfalls",
      "url": "https://scikit-learn.org/stable/common_pitfalls.html",
      "scope": "학습 외 데이터에 fit 금지; 전처리도 분할 내부에서 학습.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "cv",
      "title": "scikit-learn Cross Validation",
      "url": "https://scikit-learn.org/stable/modules/cross_validation.html",
      "scope": "시간·그룹 구조에 맞는 분할.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "outliers",
      "title": "scikit-learn Novelty and Outlier Detection",
      "url": "https://scikit-learn.org/stable/modules/outlier_detection.html",
      "scope": "novelty와 outlier 문제 구분. 정상만으로 학습 가능하나 실제 검출 성능은 별도 평가.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "ema",
      "title": "SVS Experimental Modal Analysis",
      "url": "https://www.svibs.com/experimental-modal-analysis/",
      "scope": "입력과 응답을 측정하는 모드 시험.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "oma",
      "title": "SVS Data-driven Modal Analysis",
      "url": "https://www.svibs.com/resources/ARTeMIS_Modal_Help_v7/Operational%20Modal%20Analysis.html",
      "scope": "선형·시불변, 관측성 및 운전 가진을 검토. 세부 알고리즘 가정은 별도 검토.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "dmaic",
      "title": "ASQ DMAIC",
      "url": "https://asq.org/quality-resources/dmaic",
      "scope": "기존 공정 개선의 단계 체계.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "msa",
      "title": "ASQ Gage R&R",
      "url": "https://asq.org/quality-resources/gage-repeatability",
      "scope": "부품·측정자·반복 측정 구조.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "fmea",
      "title": "ASQ FMEA",
      "url": "https://asq.org/quality-resources/fmea",
      "scope": "고장모드·영향·원인·조치 검토.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "iso20816",
      "title": "ISO 20816-1:2026 공개 개요",
      "url": "https://committee.iso.org/standard/89921.html",
      "scope": "공개 범위 개요만 확인. 기종별 수치 판정 기준과 유료 본문은 미검증.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "iso13373",
      "title": "ISO 13373-1 공개 검색",
      "url": "https://www.iso.org/search.html?q=ISO%2013373-1",
      "scope": "공개 개요로 측정·센서·운전조건 범위 확인. 본문 한계값 미사용.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "public_primary"
    },
    {
      "id": "kamp",
      "title": "첨부 KAMP CSV 및 Python 코드",
      "url": "local:KAMP_Analysis_Audit.md",
      "scope": "현재 첨부 버전 재계산. 표준 문헌 아님.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "project"
    },
    {
      "id": "design",
      "title": "EDSS 설계 정책",
      "url": "local:Decision_System_Architecture_and_Validation.md",
      "scope": "분기·순서·우선순위·UI 정책. 국제표준 아님.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "design"
    },
    {
      "id": "kamp_report",
      "title": "공정이해 완료 보고서.pdf",
      "url": "local:공정이해 완료 보고서",
      "scope": "기존 5쪽 보고서 텍스트 전부 확인. 보고서에 인용된 다른 문헌까지 직접 확인했다는 의미는 아님.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "project"
    },
    {
      "id": "fbg_paper",
      "title": "Wei et al. State monitoring of hydraulic fine blanking press based on FBG sensors",
      "url": "https://doi.org/10.1007/s00170-026-17958-1",
      "scope": "보유 PDF 텍스트 전체 확인. FBG 변형률·1000→100 Hz 조건과 KAMP 10 Hz 저장을 구분.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "primary_paper"
    },
    {
      "id": "accumulator_paper",
      "title": "Xu et al. Energy improvement of fineblanking press by valve-pump combined controlled hydraulic system with multiple accumulators",
      "url": "https://doi.org/10.1016/j.jclepro.2020.120505",
      "scope": "보유 14쪽 PDF 텍스트 전체 확인. 해당 프레스의 축압기·유압 모델은 KAMP 설비의 확정 사양이 아님.",
      "reviewed": "2026-11-28",
      "evidenceLevel": "primary_paper"
    }
  ],
  "interpretationLevels": [
    "데이터 존재",
    "기술적 현상",
    "통계적 관계",
    "물리 메커니즘 후보",
    "물리 원인 검증",
    "개입 효과 검증"
  ],
  "engineeringRoutes": [
    {
      "state": "데이터·측정 신뢰 부족",
      "evidence": "Timestamp 오류·포화·정의 불명",
      "action": "원본·수집 로그·Calibration 점검; 해당 결과 보류"
    },
    {
      "state": "운전 지원영역 밖 / OOD",
      "evidence": "레시피·속도·부하 범위 이탈",
      "action": "새 조건인지 점검; 재보정 후보·미평가로 기록"
    },
    {
      "state": "Baseline 진폭 이탈",
      "evidence": "RMS·분위수·관리도 경보",
      "action": "센서/운전조건 대조 → 점검 우선순위 설정"
    },
    {
      "state": "범위 안의 관계·형태 이탈",
      "evidence": "잔차·Template·OCVT 등",
      "action": "독립 증거 확보 → 관련 기계·유체·전기 점검 후보"
    },
    {
      "state": "측정 근거가 부족한 원인 후보",
      "evidence": "패턴·상관 또는 미검증 물리 추론",
      "action": "위치·단위·압력/속도·실제 고장 로그 추가 확보"
    },
    {
      "state": "검증된 원인·개입 결과",
      "evidence": "경쟁 가설 반증·재현·대조된 개선 효과",
      "action": "Control Plan·SOP·담당·기한·재검증 조건 기록"
    }
  ],
  "topicMap": {
    "시스템·측정": [
      "정형·횡단면·패널·이벤트·반복/계층 데이터는 D02의 구조·단위 감사에서 분류",
      "Sensor Calibration·Drift·Noise·Quantization·동기화는 D04/D05 및 공통 조건에서 확인"
    ],
    "기계진동": [
      "자유/감쇠/강제/과도/비조화 응답·동적 강성·임피던스·절연은 V01–V03/V08에서 모델 가정별로 검토",
      "M·K·C·고유치·고유벡터·모드 중첩·참여율은 V04–V09의 모델·관측 기반 확장 영역. 모드 중첩·참여율의 별도 자동 계산은 미구현"
    ],
    "통계": [
      "분포·CLT·정규성·등분산·검정력·유효 n은 T01–T09 및 조건 Registry",
      "요인분석은 잠재 측정모델의 별도 전문 검토 대상으로 두며 PCA와 동일 분석으로 등록하지 않음"
    ],
    "특징·검증": [
      "시간·주파수·cycle·segment·event 특징은 S01–S19/K01–K12/M13에서 입력단위별로 정의",
      "Accuracy·Precision·Recall·F1·FPR·FNR·Coverage는 계산기, PR-AUC/ROC-AUC는 E02의 실제 예측점수 평가 단계"
    ],
    "품질·개선": [
      "VOC·CTQ·SIPOC·공정지도는 D01/D08/I01",
      "MSA 편향·선형성·안정성과 반복·재현성은 I05에서 구분",
      "Sigma Level 환산은 관례 차이 때문에 자동화하지 않음"
    ]
  },
  "guideRegistry": {
    "version": 1,
    "stages": [
      "시작·목적",
      "데이터 확인",
      "경로 선택",
      "하나씩 분석",
      "검증",
      "점검·조치"
    ],
    "questions": [
      {
        "id": "goal",
        "title": "이번 분석으로 무엇을 결정하고 싶나요?",
        "why": "목적을 먼저 정하면 필요한 질문과 분석 경로가 줄어듭니다.",
        "type": "choices",
        "stage": 0,
        "condition": "goal",
        "options": [
          {
            "value": "detect",
            "label": "이상 상태를 찾아 점검하기",
            "detail": "어느 구간이 평소와 다른지 찾고 점검 대상으로 정합니다."
          },
          {
            "value": "diagnose",
            "label": "원인·고장 부위를 좁히기",
            "detail": "관측 패턴을 정비 이력·추가 측정과 대조합니다."
          },
          {
            "value": "quality",
            "label": "제품 품질을 관리하기",
            "detail": "측정값·불량·공정 안정성과 규격 충족을 봅니다."
          },
          {
            "value": "explore",
            "label": "데이터부터 이해하기",
            "detail": "문제 정의가 아직 불분명할 때 권장합니다."
          },
          {
            "value": "forecast",
            "label": "미래 상태를 예측하기",
            "detail": "현재 이전의 정보로 다음 상태를 예측합니다."
          },
          {
            "value": "improve",
            "label": "공정 조건을 개선하기",
            "detail": "CTQ·제어변수·개입 효과를 검증합니다."
          },
          {
            "value": "modal",
            "label": "진동·구조 특성을 알아보기",
            "detail": "구조 모델 또는 가진·응답으로 동특성을 검토합니다."
          }
        ]
      },
      {
        "id": "kind",
        "title": "지금 가진 자료는 어떤 모습인가요?",
        "why": "파일 모양을 기준으로 선택하세요. 센서의 상세 물리 의미는 나중에 확인합니다.",
        "type": "choices",
        "stage": 1,
        "condition": null,
        "options": [
          {
            "value": "sensor",
            "label": "시간에 따라 저장된 센서 값",
            "detail": "예: TimeStamp와 전류·진동·온도 열이 있는 CSV."
          },
          {
            "value": "quality",
            "label": "제품·Lot별 측정값",
            "detail": "예: 치수·중량·불량 여부와 제품/Lot 기록."
          },
          {
            "value": "event",
            "label": "알람·정비·이벤트 기록",
            "detail": "예: 언제 멈추고 복구했는지 적힌 로그."
          },
          {
            "value": "table",
            "label": "시간 순서가 없는 일반 표",
            "detail": "대상별 특성·결과를 모은 표."
          },
          {
            "value": "none",
            "label": "아직 실제 자료가 없다",
            "detail": "필요 자료를 요청할 계획부터 만듭니다."
          },
          {
            "value": "unknown",
            "label": "형태를 아직 모르겠다",
            "detail": "열 이름·원본 예시를 확인하는 작업부터 시작합니다."
          }
        ]
      },
      {
        "id": "segment",
        "title": "시간이 끊긴 부분을 구분해 두었나요?",
        "why": "날짜 변경·수집 중단·중복·역전이 있으면 구간을 나눠야 합니다. 모르면 시간 열을 먼저 확인합니다.",
        "type": "tri",
        "stage": 1,
        "condition": "segmented",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "needsTime": true
      },
      {
        "id": "raw",
        "title": "이 값은 센서의 원시 파형인가요?",
        "why": "이미 평균·RMS·저역 처리된 Trend일 수 있습니다. 모르면 저장 신호의 변화부터 분석하고 실제 고주파 해석은 보류합니다.",
        "type": "tri",
        "stage": 1,
        "condition": "raw_waveform",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "needsTime": true,
        "needsNumeric": true,
        "onlyGoals": [
          "detect",
          "diagnose",
          "modal",
          "explore"
        ]
      },
      {
        "id": "fs",
        "title": "한 초에 몇 행이 저장되나요?",
        "why": "CSV의 연속된 시간차로 확인합니다. 원 센서 취득주파수와 별개입니다. KAMP는 현재 파일에서 초당 10행을 확인했습니다.",
        "type": "number",
        "stage": 1,
        "condition": "fs",
        "options": [],
        "needsTime": true
      },
      {
        "id": "labels",
        "title": "정상·이상을 구분한 표시가 있나요?",
        "why": "표시가 없더라도 정상 기준을 탐색할 수 있습니다. 실제 고장 검출률 평가에는 라벨의 의미와 신뢰를 추가 확인해야 합니다.",
        "type": "tri",
        "stage": 1,
        "condition": "labels",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "onlyGoals": [
          "detect",
          "diagnose"
        ]
      },
      {
        "id": "cycle",
        "title": "일정한 패턴이 반복되어 보이나요?",
        "why": "반복 후보가 있으면 시간·파형 경로를 검토합니다. 반복이 없거나 모르더라도 Trend·구간 분석으로 진행합니다.",
        "type": "tri",
        "stage": 1,
        "condition": "periodic",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "needsTime": true,
        "needsNumeric": true,
        "onlyGoals": [
          "detect",
          "diagnose",
          "explore"
        ]
      },
      {
        "id": "quality_data",
        "title": "제품의 측정값·불량 결과가 있나요?",
        "why": "센서 값만으로 제품 품질을 확정할 수 없습니다. 제품·Lot과 측정값 또는 불량 결과를 연결할 자료가 필요합니다.",
        "type": "tri",
        "stage": 1,
        "condition": "quality_data",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "onlyGoals": [
          "quality",
          "improve"
        ]
      },
      {
        "id": "specs",
        "title": "제품의 실제 규격 상한·하한이 있나요?",
        "why": "고객·도면의 규격입니다. 데이터에서 구한 관리한계는 규격을 대신하지 못합니다.",
        "type": "tri",
        "stage": 1,
        "condition": "specs",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "onlyGoals": [
          "quality",
          "improve"
        ]
      },
      {
        "id": "fault",
        "title": "실제 고장·정비 이력이 연결되어 있나요?",
        "why": "정상/이상 표시만으로 어느 부품의 고장인지 확정할 수 없습니다. 모르면 관측 패턴과 추가 점검 후보까지만 정합니다.",
        "type": "tri",
        "stage": 1,
        "condition": "true_fault",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "onlyGoals": [
          "diagnose"
        ]
      },
      {
        "id": "force",
        "title": "가진 힘을 직접 측정한 자료가 있나요?",
        "why": "계측 해머·가진기·로드셀처럼 힘을 측정한 경우입니다. 전류 값만 있는 것은 힘 측정과 다릅니다.",
        "type": "tri",
        "stage": 1,
        "condition": "force_measured",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "onlyGoals": [
          "modal"
        ]
      },
      {
        "id": "test",
        "title": "분석을 고치는 데 쓰지 않은 평가 자료가 있나요?",
        "why": "새 날짜·설비·고장 사건처럼 개발 자료와 구분해 보존한 자료입니다. 모르면 최종 검증 자료 확보 작업을 남깁니다.",
        "type": "tri",
        "stage": 1,
        "condition": "test_set",
        "options": [
          {
            "value": "YES",
            "label": "예 · 확인했다",
            "detail": "직접 확인한 근거가 있습니다."
          },
          {
            "value": "NO",
            "label": "아니오",
            "detail": "없거나 아직 수행하지 않았습니다."
          },
          {
            "value": "UNKNOWN",
            "label": "모르겠음",
            "detail": "이 정보를 확인할 작업을 경로에 남깁니다."
          }
        ],
        "onlyGoals": [
          "detect",
          "diagnose",
          "forecast",
          "quality",
          "improve"
        ]
      }
    ],
    "tasks": [
      {
        "id": "scope",
        "title": "목표·판정 단위 한 줄로 정하기",
        "why": "같은 행·사건·설비를 기준으로 분석과 성능을 연결하기 위해서입니다.",
        "actions": [
          "무엇을 정상/이상 또는 개선으로 볼지 적으세요.",
          "행·구간·Cycle·사건·제품/Lot 중 판정 단위를 고르세요.",
          "오경보와 미검출 중 어떤 오류가 더 중요한지 적으세요."
        ],
        "output": "대상·목표·단위·평가지표를 적은 문제정의 1문장",
        "methods": [
          "D01"
        ],
        "watch": "",
        "confirmFields": [],
        "conditionDeps": [
          "goal",
          "unit",
          "asset",
          "target_metric"
        ]
      },
      {
        "id": "audit",
        "title": "원본과 시간·결측·센서 의미 확인하기",
        "why": "수집 오류와 실제 설비 변화를 구분해야 합니다.",
        "actions": [
          "원본 행 수·열 이름·단위·라벨 뜻을 확인하세요.",
          "결측·완전 복제행·포화/flatline을 각각 세세요.",
          "취득과 저장, 센서 위치·방향·내부 집계를 확인하고 모르는 값은 남기세요."
        ],
        "output": "데이터 사전과 품질 점검표",
        "methods": [
          "D02",
          "D04",
          "D05"
        ],
        "watch": "",
        "confirmFields": [
          {
            "id": "missing_checked",
            "question": "원본의 결측·복제행 검사를 완료했나요?"
          }
        ],
        "conditionDeps": [
          "data_present",
          "channels",
          "labels",
          "units_known",
          "raw_waveform",
          "missing_checked"
        ]
      },
      {
        "id": "segment",
        "title": "시간이 끊기는 곳에서 구간 나누기",
        "why": "시간 공백을 넘는 창·Cycle·주파수 분석을 막습니다.",
        "actions": [
          "Full Datetime을 정렬하고 인접 시간차 dt를 확인하세요.",
          "수집 사양 또는 dt 분포에 근거해 Gap·중복·역전을 구분하세요.",
          "Segment 안에서만 특징을 계산하도록 경계와 warm-up을 기록하세요."
        ],
        "output": "Segment 목록·간격 분포·제외/미평가 정책",
        "methods": [
          "D03"
        ],
        "watch": "완료 기록만으로 segmented 값을 자동 충족 처리하지 않습니다. 입력을 바꿨다면 이전 기록도 재확인하세요.",
        "confirmFields": [
          {
            "id": "segmented",
            "question": "시간이 끊긴 구간을 나누어 계산하도록 처리했나요?"
          }
        ],
        "conditionDeps": [
          "time_series",
          "timestamps",
          "fs",
          "dt",
          "gaps",
          "segmented"
        ]
      },
      {
        "id": "baseline",
        "title": "원신호와 간단한 크기 기준부터 보기",
        "why": "복잡한 모델을 추가할 때 무엇이 좋아졌는지 비교할 기준이 됩니다.",
        "actions": [
          "같은 Segment의 원신호와 전류/진동을 함께 그리세요.",
          "평균·표준편차·RMS를 계산하고 원시 RMS와 AC RMS를 구분하세요.",
          "기준 안/밖/계산 불가를 따로 세고 정상 기준의 학습 범위를 기록하세요."
        ],
        "output": "기본 그래프·단순 경보 기준·Coverage",
        "methods": [
          "D06",
          "S01",
          "S02",
          "M01"
        ],
        "watch": "RMS 창과 임계값은 데이터에 맞춰 선택합니다. KAMP의 10행·1.5IQR은 프로젝트 설정입니다.",
        "confirmFields": [
          {
            "id": "features_ready",
            "question": "특징표의 키·단위·결측·학습 범위를 검토했나요?"
          }
        ],
        "conditionDeps": [
          "goal",
          "data_present",
          "numeric",
          "time_series",
          "segmented",
          "fs",
          "dt",
          "features_ready",
          "normal_train",
          "regime_known"
        ]
      },
      {
        "id": "period_check",
        "title": "반복 구조가 있는지 먼저 확인하기",
        "why": "반복성 미확인은 Cycle 기반 방법을 바로 적용할 근거가 되지 않습니다.",
        "actions": [
          "연속 구간 안에서 파형·피크 간격·ACF를 대조하세요.",
          "가장 긴 연속 기록에서 관측 가능한 주기 수를 확인하세요.",
          "불분명하면 Trend·구간 경로를 유지하고 경계를 강제로 만들지 마세요."
        ],
        "output": "반복 후보의 근거 또는 Cycle 경로 보류 이유",
        "methods": [
          "S03",
          "S04"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "cycle_check",
        "title": "반복 경계가 같은 구간을 찾는지 검증하기",
        "why": "경계가 바뀌면 분석 대상 자체가 바뀝니다.",
        "actions": [
          "피크 설정을 바꾸고 고정된 시간구간의 매칭률을 비교하세요.",
          "Cycle 시간·복귀오차·위상 파형을 함께 확인하세요.",
          "PLC·램 위치가 없으면 실제 Press Stroke 대신 반복 후보로 적으세요."
        ],
        "output": "경계 설정·고정 구간 매칭·시간/파형 검증",
        "methods": [
          "K02",
          "K03",
          "E05"
        ],
        "watch": "KAMP는 설정에 따라 canonical 8개 매칭률이 37.5–100%였습니다. 선택된 Cycle의 검출률만으로 판단하지 마세요.",
        "confirmFields": [
          {
            "id": "cycle_valid",
            "question": "반복 후보 경계가 분석 목적에 타당하다고 확인했나요?"
          }
        ]
      },
      {
        "id": "cycle_pending",
        "title": "경계 검증이 끝나기 전에는 형태 분석 보류하기",
        "why": "반복 후보가 보여도 경계가 타당하다는 판단은 아직 미확인입니다.",
        "actions": [
          "경계 검증 작업의 결과·민감도·외부 기준을 다시 확인하세요.",
          "확인되기 전에는 Cycle 형태·시간 이상 검출률을 확정하지 마세요.",
          "그동안 구간 RMS·관계 분석과 Coverage 검토를 진행하세요."
        ],
        "output": "경계 검증 추가 자료와 Cycle 분석 보류 기록",
        "methods": [
          "K02",
          "K08"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "cycle_shape",
        "title": "시간·진폭·파형 형태를 분리해 비교하기",
        "why": "RMS가 비슷해도 시간·형태가 달라질 수 있습니다.",
        "actions": [
          "완전 경계가 검증된 구간만 동일 위상으로 맞추세요.",
          "시간과 진폭을 보존한 결과도 함께 남기세요.",
          "정상 Train template과 별도 보정 기준으로 형태 차이를 비교하세요."
        ],
        "output": "시간 이탈·형태 이탈·정상 지원영역 비교",
        "methods": [
          "K04",
          "K08"
        ],
        "watch": "보간점 수는 독립 측정 수가 아닙니다. 경계가 미검증이면 수행 보류로 기록하세요.",
        "confirmFields": []
      },
      {
        "id": "partial",
        "title": "완전 Cycle 밖의 데이터를 따로 다루기",
        "why": "특정 방법이 보지 못한 구간이 숨지 않도록 합니다.",
        "actions": [
          "중복 피크 행을 제거한 Full Cycle 고유 행 Coverage를 계산하세요.",
          "나머지 구간을 짧은 Segment·불완전 Cycle·warm-up으로 나누세요.",
          "이 구간은 trailing window·구간 특징으로 별도 평가하거나 미평가로 남기세요."
        ],
        "output": "전체 분모와 경로별 포함·제외 구간",
        "methods": [
          "K10",
          "K12",
          "E03"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "coupling",
        "title": "같은 운전조건에서 센서 관계 비교하기",
        "why": "운전조건 차이와 관계 이탈을 구분합니다.",
        "actions": [
          "부하·레시피·전류 수준이 비슷한 정상 구간끼리 비교하세요.",
          "단순 상관·회귀 잔차를 기준선과 비교하세요.",
          "정상 범위 밖은 OOD·새 조건으로 분리하고 물리적 인과는 별도 검증하세요."
        ],
        "output": "조건별 센서 관계·잔차·OOD·추가 가치",
        "methods": [
          "T10",
          "T12",
          "T13",
          "M12"
        ],
        "watch": "전류=힘, 회귀 관계=물리 전달함수라고 해석하지 마세요.",
        "confirmFields": []
      },
      {
        "id": "quality_baseline",
        "title": "제품 측정값과 Lot별 분포 확인하기",
        "why": "품질 변동과 측정체계 문제를 구분합니다.",
        "actions": [
          "제품·Lot·시각·측정자를 연결하고 반복 측정 구조를 확인하세요.",
          "분포·치우침·시간/조건별 평균과 산포를 비교하세요.",
          "규격과 관리한계를 서로 다른 선으로 기록하세요."
        ],
        "output": "제품/공정 데이터 사전·품질 분포·측정 검토",
        "methods": [
          "D06",
          "I05"
        ],
        "watch": "",
        "confirmFields": [],
        "conditionDeps": [
          "goal",
          "quality_data",
          "specs",
          "units_known",
          "ms_quality",
          "rows"
        ]
      },
      {
        "id": "stability",
        "title": "먼저 공정이 안정적인지 확인하기",
        "why": "규격 지수가 있어도 공정 불안정의 원인을 놓칠 수 있습니다.",
        "actions": [
          "같은 조건의 기준기간과 합리적 부분군을 정의하세요.",
          "자기상관·운전조건을 고려한 Phase I 관리도를 검토하세요.",
          "특수원인·조건 변경을 분리한 뒤 기준을 고정하세요."
        ],
        "output": "기준 공정·관리통계·안정성 검토",
        "methods": [
          "Q01",
          "Q02",
          "Q08"
        ],
        "watch": "",
        "confirmFields": [
          {
            "id": "stable",
            "question": "동일 운전조건에서 공정 안정성을 확인했나요?"
          }
        ]
      },
      {
        "id": "stabilize",
        "title": "불안정 원인과 조건 변화를 먼저 점검하기",
        "why": "공정 안정성이 미충족으로 입력되어 안정 공정능력 경로를 제외합니다.",
        "actions": [
          "운전조건·측정 문제·특수원인을 구분하세요.",
          "같은 조건의 기준기간을 다시 정하고 안정성을 재평가하세요.",
          "그 전에는 Cp/Cpk의 미래 품질 보증을 주장하지 마세요."
        ],
        "output": "불안정 원인 후보·재평가 계획",
        "methods": [
          "Q01",
          "Q08"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "stability_pending",
        "title": "안정성이 미확인인 동안 공정능력 보류하기",
        "why": "공정능력 계산에 필요한 안정성 판단이 아직 없습니다.",
        "actions": [
          "Phase I 결과와 같은 운전조건인지 확인하세요.",
          "자기상관·부분군·측정체계의 제약을 남기세요.",
          "확인 전에는 관측 분포와 공정성능의 기술 범위만 보고하세요."
        ],
        "output": "안정성 검증 요청·능력 평가 보류 근거",
        "methods": [
          "Q01",
          "Q09",
          "Q10"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "capability",
        "title": "규격 대비 공정능력의 전제 확인하기",
        "why": "규격·안정성·분포·측정 적합성 없이는 Cp/Cpk를 확정할 수 없습니다.",
        "actions": [
          "실제 규격과 측정 단위·within/전체 SD를 확인하세요.",
          "안정성·분포·측정 적합·독립성 조건을 확인하세요.",
          "부족하면 공정능력을 보류하고 관측 분포·한계만 기술하세요."
        ],
        "output": "능력/성능 지수 또는 적용 보류 근거",
        "methods": [
          "Q09",
          "Q10",
          "Q11"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "get_quality",
        "title": "제품·Lot별 품질 자료 확보하기",
        "why": "설비 센서 패턴과 제품 품질 결론을 연결할 관측값이 필요합니다.",
        "actions": [
          "치수·중량·불량 여부 등 목표 품질값을 요청하세요.",
          "제품·Lot·생산 시각과 설비 구간의 연결 키를 확인하세요.",
          "확보 전에는 센서 변화와 제품 불량을 동일시하지 마세요."
        ],
        "output": "품질값·연결 키·확보 계획",
        "methods": [
          "D02",
          "D09"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "get_specs",
        "title": "실제 제품 규격 확보하기",
        "why": "통계적 관리한계는 고객·도면 규격을 대신하지 않습니다.",
        "actions": [
          "품질/도면 담당에게 상한·하한·단측 여부를 요청하세요.",
          "단위·대상 제품·적용 버전을 확인하세요.",
          "확보 전에는 Cp/Cpk를 보류하고 분포·안정성만 보고하세요."
        ],
        "output": "규격 요청 목록·확보 여부·적용 제한",
        "methods": [
          "Q01",
          "Q09"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "split",
        "title": "시간 순서와 평가 단위부터 분리하기",
        "why": "미래 자료나 같은 사건이 학습과 평가에 동시에 들어가면 성능이 과장됩니다.",
        "actions": [
          "예측 시점·horizon·사용 가능한 과거 정보를 정하세요.",
          "날짜·설비·사건 및 중첩 창 단위로 분할하세요.",
          "스케일·특징 선택·임계값을 학습/보정 범위에서만 정하세요."
        ],
        "output": "Train/Validation/Calibration/Test 분할 계획",
        "methods": [
          "E01"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "forecast",
        "title": "단순한 미래 예측과 먼저 비교하기",
        "why": "예측 복잡도보다 실제 추가 가치를 확인합니다.",
        "actions": [
          "직전값 유지 또는 단순 추세를 기준 예측으로 만드세요.",
          "순서를 보존한 평가에서 오차·구간별 편향·지연을 보세요.",
          "데이터와 독립 사건이 충분할 때만 복잡한 모델을 비교하세요."
        ],
        "output": "horizon별 기준 예측·오차·조건별 실패",
        "methods": [
          "M09",
          "E06"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "modal_inputs",
        "title": "구조 모델·가진·응답 자료 확인하기",
        "why": "FEM, EMA, OMA의 필수 입력이 서로 다릅니다.",
        "actions": [
          "FEM: 질량·강성·경계 모델의 확보 여부를 확인하세요.",
          "EMA: 직접 측정한 힘과 동기 응답·대역·선형 조건을 확인하세요.",
          "OMA: 운전 응답·가진 가정·기록길이와 운전 하모닉을 검토하세요."
        ],
        "output": "방법별 확보/미확인 자료 표",
        "methods": [
          "V04",
          "V05",
          "V06"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "modal_select",
        "title": "가능한 모드 분석 경로 하나 선택하기",
        "why": "주파수 추정과 전체 형상 식별의 관측 조건도 다릅니다.",
        "actions": [
          "실제 확보 자료에 맞는 FEM/EMA/OMA 한 경로를 고르세요.",
          "형상까지 필요하면 측점·방향·기준센서·공간 관측성을 추가 검토하세요.",
          "조건이 없으면 저장 신호의 주파수 패턴까지만 보고하세요."
        ],
        "output": "선택 경로·가능 주장·추가 계측 계획",
        "methods": [
          "V04",
          "V05",
          "V06",
          "V07"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "fault_compare",
        "title": "패턴을 실제 고장 이력과 대조하기",
        "why": "유사한 신호가 여러 원인에서 나올 수 있습니다.",
        "actions": [
          "고장 시각·부위·현장 관찰을 신호 구간과 연결하세요.",
          "정상 운전 변화·센서 문제·다른 고장 후보를 대조하세요.",
          "원인 검증과 개입 효과는 재현·대조 증거를 따로 기록하세요."
        ],
        "output": "고장 후보·반증한 대안·검증 근거",
        "methods": [
          "M10",
          "I08"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "get_fault",
        "title": "고장·정비 이력과 추가 센서 요청하기",
        "why": "현재 패턴만으로 부품·물리 원인을 확정하지 않습니다.",
        "actions": [
          "상태 라벨 생성 기준과 고장/점검 로그를 요청하세요.",
          "센서 위치·단위·RPM·압력 등 후보를 가를 정보를 고르세요.",
          "확보 전에는 이상 관측과 점검 후보 수준으로 제한하세요."
        ],
        "output": "후보별 추가 증거·점검 요청·해석 상한",
        "methods": [
          "D09",
          "I03"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "coverage",
        "title": "모든 경로의 미평가·검출 분모 맞추기",
        "why": "분석이 많이 잡았는지와 얼마나 많은 데이터를 보았는지는 다릅니다.",
        "actions": [
          "판정 가능·검출·미검출·미평가·OOD를 분리하세요.",
          "행/시간/구간/사건 중 실제 분모를 기록하세요.",
          "단순 기준 대비 추가 특징이 같은 대상에서 좋아졌는지 비교하세요."
        ],
        "output": "경로별 Coverage·조건부 성능·오류 사례",
        "methods": [
          "E03",
          "E05"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "inventory",
        "title": "열 이름·값 예시로 분석 단위 정하기",
        "why": "자료 형태가 불분명한 상태에서 모델을 고르지 않습니다.",
        "actions": [
          "열 이름과 값 예시를 확인하고 변수 뜻·단위를 적으세요.",
          "수치·범주·시각·그룹·라벨을 구별하세요.",
          "실제로 비교할 관측 단위를 정한 뒤 질문 경로를 다시 검토하세요."
        ],
        "output": "데이터 사전·관측 단위·다음 입력",
        "methods": [
          "D02",
          "D06"
        ],
        "watch": "",
        "confirmFields": []
      },
      {
        "id": "acquire",
        "title": "필요한 원본·로그·사양 요청하기",
        "why": "실제 데이터를 확인할 수 있도록 요청 범위를 구체화합니다.",
        "actions": [
          "대상 설비·기간·정상/고장 시각·운전조건을 요청서에 적으세요.",
          "원본 예시·Timestamp·센서 단위/집계·사건 ID를 요청하세요.",
          "누가 언제 어떤 형식으로 줄지와 확보되지 않은 정보를 남기세요."
        ],
        "output": "자료 요청서·담당·일정·미확인 목록",
        "methods": [
          "D02",
          "D05"
        ],
        "watch": "",
        "confirmFields": []
      }
    ],
    "principle": "질문 → 선택된 경로와 이유 → 현재 작업 한 개 → 실제 결과·보류 기록 → 검증 → 조치"
  },
  "recordRegistry": {
    "schemaVersion": 1,
    "common": [
      {
        "id": "outcome",
        "label": "이 작업을 어디까지 진행했나요?",
        "type": "select",
        "help": "보류·제외는 분석 수행 완료와 구분됩니다.",
        "required": true,
        "options": [
          {
            "value": "done",
            "label": "실제로 수행하고 결과를 확인함"
          },
          {
            "value": "deferred",
            "label": "자료·조건 부족으로 수행 보류"
          },
          {
            "value": "excluded",
            "label": "이 과제에서 제외·해당 없음"
          }
        ],
        "ariaLabel": "안내 · 작업 결과 상태"
      },
      {
        "id": "evidence",
        "label": "무엇을 확인한 결과인가요?",
        "type": "select",
        "help": "주된 근거 하나를 고릅니다. 근거 종류 선택은 원문 확인·수행을 자동 검증하지 않습니다.",
        "required": true,
        "options": [
          {
            "value": "plan",
            "label": "목표·업무 요구사항을 검토함"
          },
          {
            "value": "raw",
            "label": "원본 값·시간 열을 직접 확인함"
          },
          {
            "value": "chart",
            "label": "그래프·파형을 확인함"
          },
          {
            "value": "table",
            "label": "계산 결과·특징표를 확인함"
          },
          {
            "value": "code_log",
            "label": "코드 실행 로그·분할표를 확인함"
          },
          {
            "value": "spec",
            "label": "센서 사양서·제품 규격을 확인함"
          },
          {
            "value": "field_log",
            "label": "현장·정비·고장 이력을 확인함"
          },
          {
            "value": "kamp_audit",
            "label": "현재 첨부 KAMP 감사 결과를 검토함"
          },
          {
            "value": "none",
            "label": "확인할 근거 자료가 없음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ],
        "when": {
          "id": "outcome",
          "in": [
            "done"
          ]
        }
      },
      {
        "id": "reasons",
        "label": "보류·제외 이유를 고르세요",
        "type": "multi",
        "help": "필요한 이유를 복수 선택할 수 있습니다. 직접 문장을 쓰지 않아도 기록됩니다.",
        "required": true,
        "options": [
          {
            "value": "data",
            "label": "원본·필요 데이터가 없음"
          },
          {
            "value": "sensor",
            "label": "센서 단위·위치·처리 정보 미확인"
          },
          {
            "value": "time",
            "label": "시간·Gap·동기화 조건 미충족"
          },
          {
            "value": "samples",
            "label": "독립 표본·사건·기록길이 부족"
          },
          {
            "value": "labels",
            "label": "라벨·실제 고장 이력 미확인"
          },
          {
            "value": "reference",
            "label": "정상 기준·지원영역 부족"
          },
          {
            "value": "test",
            "label": "독립 평가 자료·분할 부족"
          },
          {
            "value": "specs",
            "label": "제품 규격·측정 적합성 부족"
          },
          {
            "value": "boundary",
            "label": "반복 경계 검증 미충족"
          },
          {
            "value": "stability",
            "label": "공정 안정성 미확인·미충족"
          },
          {
            "value": "outside",
            "label": "학습·설계 범위 밖"
          },
          {
            "value": "different_route",
            "label": "다른 분석 경로를 우선 적용"
          },
          {
            "value": "irrelevant",
            "label": "목적에 해당하지 않음"
          },
          {
            "value": "unknown",
            "label": "무엇이 부족한지도 추가 확인 필요"
          },
          {
            "value": "other",
            "label": "기타 · 추가 메모는 선택"
          }
        ],
        "when": {
          "id": "outcome",
          "in": [
            "deferred",
            "excluded"
          ]
        }
      }
    ],
    "taskFields": {
      "scope": [
        {
          "id": "metrics",
          "label": "어떤 기준으로 결과를 판단하나요?",
          "type": "multi",
          "help": "평가할 목적을 복수 선택합니다. 성능이 검증되었다는 뜻은 아닙니다.",
          "required": true,
          "options": [
            {
              "value": "recall",
              "label": "놓친 이상 줄이기"
            },
            {
              "value": "fpr",
              "label": "오경보 줄이기"
            },
            {
              "value": "delay",
              "label": "검출·복구 지연 줄이기"
            },
            {
              "value": "coverage",
              "label": "판정할 수 있는 범위 넓히기"
            },
            {
              "value": "quality",
              "label": "제품 품질·규격 충족"
            },
            {
              "value": "prediction",
              "label": "미래 예측 오차"
            },
            {
              "value": "understand",
              "label": "데이터·원인 후보 이해"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "cost",
          "label": "어떤 오류를 더 중요하게 관리하나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "miss",
              "label": "이상을 놓치는 오류"
            },
            {
              "value": "false_alarm",
              "label": "정상에 경보하는 오류"
            },
            {
              "value": "both",
              "label": "두 오류를 함께 관리"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "use",
          "label": "결과를 어디에 쓰나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "monitor",
              "label": "상태감시"
            },
            {
              "value": "inspection",
              "label": "점검 우선순위"
            },
            {
              "value": "quality",
              "label": "제품·공정 품질 판단"
            },
            {
              "value": "experiment",
              "label": "추가 측정·실험 설계"
            },
            {
              "value": "collect",
              "label": "추가 데이터 확보"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "audit": [
        {
          "id": "missing",
          "label": "결측·복제행을 점검한 결과는?",
          "type": "select",
          "help": "발견 여부와 점검 완료 여부를 구분합니다.",
          "required": true,
          "options": [
            {
              "value": "none",
              "label": "점검했고 발견하지 못함"
            },
            {
              "value": "found",
              "label": "점검했고 발견함"
            },
            {
              "value": "not_checked",
              "label": "아직 점검하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "time_review",
          "label": "시간 열은 어떤 상태인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "reviewed",
              "label": "날짜·순서·중복·간격을 점검함"
            },
            {
              "value": "partial",
              "label": "일부만 점검함"
            },
            {
              "value": "no_time",
              "label": "시간 열이 없음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "measurement",
          "label": "센서 단위·위치·내부 처리는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "confirmed",
              "label": "사양·위치·처리 정의를 확인함"
            },
            {
              "value": "partial",
              "label": "일부만 확인함"
            },
            {
              "value": "unknown",
              "label": "전반적으로 미확인"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "signal_issues",
          "label": "발견한 신호 품질 문제",
          "type": "multi",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "none",
              "label": "점검 범위에서 없음"
            },
            {
              "value": "missing",
              "label": "결측"
            },
            {
              "value": "duplicate",
              "label": "중복·복제"
            },
            {
              "value": "clip",
              "label": "포화·클리핑"
            },
            {
              "value": "flat",
              "label": "값 고정·양자화"
            },
            {
              "value": "drift",
              "label": "기준 Drift 후보"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "exclusive": [
            "none",
            "unknown"
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "segment": [
        {
          "id": "split",
          "label": "시간 경계를 어떻게 처리했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "split",
              "label": "단절·중복·역전 기준으로 구간을 나눔"
            },
            {
              "value": "continuous",
              "label": "연속성을 확인해 나눌 경계가 없었음"
            },
            {
              "value": "not_split",
              "label": "아직 구간을 나누지 않음"
            },
            {
              "value": "no_time",
              "label": "시간 기준이 없어 구분할 수 없음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "gap_rule",
          "label": "경계 기준의 근거는?",
          "type": "select",
          "help": "KAMP의 0.15초는 해당 프로젝트 설정입니다.",
          "required": true,
          "options": [
            {
              "value": "spec",
              "label": "수집 사양·로그"
            },
            {
              "value": "dt",
              "label": "관측한 시간차 분포"
            },
            {
              "value": "kamp",
              "label": "현재 KAMP의 0.15초 기준"
            },
            {
              "value": "other",
              "label": "그 밖의 별도 정의"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "window_edge",
          "label": "창 계산이 경계를 만날 때는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "mask",
              "label": "경계를 넘지 않고 부족한 창은 미평가"
            },
            {
              "value": "short",
              "label": "경계를 넘지 않지만 짧은 창도 계산"
            },
            {
              "value": "cross",
              "label": "다른 구간을 이어서 계산"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "gap_seconds",
          "label": "Gap 기준",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "s",
          "min": 0,
          "integer": false,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          },
          "minExclusive": 0
        },
        {
          "id": "segments",
          "label": "분리된 구간 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "개",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "baseline": [
        {
          "id": "signal_basis",
          "label": "어떤 특징을 계산했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "rms",
              "label": "Segment 내부 원 신호 RMS"
            },
            {
              "value": "ac_rms",
              "label": "평균을 뺀 AC RMS"
            },
            {
              "value": "mean_std",
              "label": "평균·표준편차·Peak 등"
            },
            {
              "value": "combined",
              "label": "진폭 특징을 함께 사용"
            },
            {
              "value": "not_computed",
              "label": "아직 계산하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "reference",
          "label": "기준 범위는 어떤 자료로 정했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "train",
              "label": "분리한 정상 Train만 사용"
            },
            {
              "value": "calibration",
              "label": "별도 Calibration 사용"
            },
            {
              "value": "normal_all",
              "label": "정상 전체를 사용한 개발 기준"
            },
            {
              "value": "mixed",
              "label": "정상·이상 또는 평가 자료를 함께 사용"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "finding",
          "label": "관측한 결과는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "outside",
              "label": "기준을 벗어난 구간이 있음"
            },
            {
              "value": "inside",
              "label": "판정 가능한 구간은 기준 안"
            },
            {
              "value": "mixed",
              "label": "조건·그룹별로 다름"
            },
            {
              "value": "unscored",
              "label": "판정 불가가 있음"
            },
            {
              "value": "inconclusive",
              "label": "계산했으나 구별 여부를 판단하기 어려움"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "feature_review",
          "label": "특징의 키·단위·결측·fit 범위를 확인했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "reviewed",
              "label": "확인함"
            },
            {
              "value": "issues",
              "label": "확인했고 수정할 문제가 있음"
            },
            {
              "value": "not_checked",
              "label": "아직 확인하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "window_n",
          "label": "계산 창 길이",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "행",
          "min": 1,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "population",
          "label": "수치의 대상 범위는?",
          "type": "select",
          "help": "",
          "required": false,
          "options": [
            {
              "value": "positive",
              "label": "이상·양성 대상만"
            },
            {
              "value": "negative",
              "label": "정상·음성 대상만"
            },
            {
              "value": "mixed",
              "label": "정상·이상 전체 혼합"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          },
          "section": "numbers"
        },
        {
          "id": "total",
          "label": "전체 평가 대상 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "동일 단위",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "evaluated",
          "label": "판정 가능 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "동일 단위",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "detected",
          "label": "검출 확인 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "양성",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "missed",
          "label": "미검출 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "양성",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "unscored_count",
          "label": "미평가 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "동일 단위",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "period_check": [
        {
          "id": "period_result",
          "label": "반복성 검토 결과는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "candidate",
              "label": "여러 구간에서 반복 후보를 확인함"
            },
            {
              "value": "absent",
              "label": "관측 범위에서 안정된 반복 후보를 찾지 못함"
            },
            {
              "value": "uncertain",
              "label": "검토했지만 불분명함"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "checks",
          "label": "어떤 근거를 대조했나요?",
          "type": "multi",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "wave",
              "label": "원 파형"
            },
            {
              "value": "peaks",
              "label": "피크 시간 간격"
            },
            {
              "value": "acf",
              "label": "ACF·복귀오차"
            },
            {
              "value": "spectrum",
              "label": "저장 신호 스펙트럼"
            },
            {
              "value": "external",
              "label": "외부 Cycle·위치 기준"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "period_seconds",
          "label": "반복 후보 중앙 시간",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "s",
          "min": 0,
          "integer": false,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          },
          "minExclusive": 0
        }
      ],
      "cycle_check": [
        {
          "id": "boundary",
          "label": "반복 경계가 분석에 타당한가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "stable",
              "label": "설정을 바꿔도 고정 구간의 경계가 타당함"
            },
            {
              "value": "unstable",
              "label": "경계·매칭이 불안정하거나 부적합함"
            },
            {
              "value": "uncertain",
              "label": "검토했으나 아직 판단하기 어려움"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "sensitivity",
          "label": "파라미터 민감도를 어떻게 확인했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "canonical",
              "label": "고정 시간구간·canonical Cycle을 매칭해 비교"
            },
            {
              "value": "each_selected",
              "label": "각 설정이 새로 선택한 표본끼리 비교"
            },
            {
              "value": "single",
              "label": "한 설정만 확인"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "external",
          "label": "실제 공정 Cycle의 외부 근거는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "plc",
              "label": "PLC Cycle과 대조함"
            },
            {
              "value": "position",
              "label": "램·위치·생산 카운터와 대조함"
            },
            {
              "value": "none",
              "label": "외부 근거 없음 · 신호 반복 후보로 한정"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "canonical_total",
          "label": "고정 비교 후보 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "개",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "canonical_matched",
          "label": "다시 매칭된 후보 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "개",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "cycle_median",
          "label": "반복 시간 중앙값",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "s",
          "min": 0,
          "integer": false,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          },
          "minExclusive": 0
        }
      ],
      "cycle_shape": [
        {
          "id": "alignment",
          "label": "파형을 어떻게 맞췄나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "phase_z",
              "label": "위상 정렬과 크기 정규화"
            },
            {
              "value": "phase",
              "label": "위상만 정렬"
            },
            {
              "value": "raw",
              "label": "원 길이 그대로 비교"
            },
            {
              "value": "not_done",
              "label": "아직 정렬하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "template_source",
          "label": "Template·정규화 기준의 자료는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "train",
              "label": "Train만으로 Template을 정함"
            },
            {
              "value": "calibration",
              "label": "Train Template과 별도 보정 자료"
            },
            {
              "value": "all",
              "label": "평가 자료까지 함께 사용"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "shape_result",
          "label": "형태 비교 결과는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "different",
              "label": "정상 기준과 형태 차이 확인"
            },
            {
              "value": "similar",
              "label": "비교 범위에서 유사"
            },
            {
              "value": "mixed",
              "label": "조건·구간별로 다름"
            },
            {
              "value": "inconclusive",
              "label": "분석했지만 결론 불가"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "amplitude",
          "label": "정규화 전 진폭·시간도 보존했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "yes",
              "label": "진폭·시간을 별도 결과로 보존"
            },
            {
              "value": "no",
              "label": "정규화 파형만 남김"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "coupling": [
        {
          "id": "condition_control",
          "label": "운전조건을 어떻게 맞췄나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "matched",
              "label": "같은 부하·레시피·전류 범위에서 비교"
            },
            {
              "value": "stratified",
              "label": "조건별로 나누어 비교"
            },
            {
              "value": "uncontrolled",
              "label": "조건 차이를 통제하지 못함"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "relation",
          "label": "무엇을 비교했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "correlation",
              "label": "상관·동반 변화"
            },
            {
              "value": "regression",
              "label": "회귀 잔차"
            },
            {
              "value": "ratio",
              "label": "채널 차이·안정화 비율"
            },
            {
              "value": "combined",
              "label": "여러 관계 특징을 비교"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "relation_result",
          "label": "관계 비교 결과는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "deviation",
              "label": "기준 관계 이탈 후보"
            },
            {
              "value": "stable",
              "label": "비교 범위에서 기준 관계 유지"
            },
            {
              "value": "dependent",
              "label": "운전조건에 따라 달라짐"
            },
            {
              "value": "inconclusive",
              "label": "분석했으나 결론 불가"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "support",
          "label": "기준 범위 밖 입력은 어떻게 했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "abstain",
              "label": "OOD·새 조건으로 분리"
            },
            {
              "value": "extrapolate",
              "label": "범위 밖에도 같은 모델로 판정"
            },
            {
              "value": "not_seen",
              "label": "이번 비교 범위에서 OOD를 발견하지 못함"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "partial": [
        {
          "id": "row_union",
          "label": "Cycle 포함 행 수를 어떻게 셌나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "union",
              "label": "중복 피크·겹침을 제거한 고유 행 합집합"
            },
            {
              "value": "sum",
              "label": "겹침을 포함한 단순 합계"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "remaining",
          "label": "남은 구간을 어떻게 처리했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "segment",
              "label": "별도 Segment·국소 창 경로로 분석"
            },
            {
              "value": "separate_abstain",
              "label": "미평가로 따로 보고"
            },
            {
              "value": "mixed",
              "label": "별도 분석과 미평가를 구분"
            },
            {
              "value": "normal",
              "label": "정상으로 간주"
            },
            {
              "value": "fn",
              "label": "모두 미검출로 간주"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "cycle_rows",
          "label": "Cycle에 포함된 고유 행",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "행",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "total_rows",
          "label": "전체 대상 행",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "행",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "coverage": [
        {
          "id": "denominator",
          "label": "성능·Coverage를 어떤 단위로 셌나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "row",
              "label": "행"
            },
            {
              "value": "segment",
              "label": "구간·window"
            },
            {
              "value": "cycle",
              "label": "검증한 반복 후보"
            },
            {
              "value": "event",
              "label": "고장 사건"
            },
            {
              "value": "lot",
              "label": "제품·Lot"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "unscored",
          "label": "미평가·OOD는 어떻게 처리했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "separate",
              "label": "검출·미검출과 따로 집계"
            },
            {
              "value": "none",
              "label": "미평가가 없음을 확인"
            },
            {
              "value": "as_normal",
              "label": "정상에 합침"
            },
            {
              "value": "as_fn",
              "label": "FN에 합침"
            },
            {
              "value": "dropped",
              "label": "분모에서 제외하고 별도 보고하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "compare",
          "label": "기준선과 추가 방법을 어떻게 비교했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "same",
              "label": "같은 분할·단위·평가 범위에서 비교"
            },
            {
              "value": "different",
              "label": "선택 표본·범위가 서로 다름"
            },
            {
              "value": "not_done",
              "label": "아직 비교하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "population",
          "label": "수치의 대상 범위는?",
          "type": "select",
          "help": "",
          "required": false,
          "options": [
            {
              "value": "positive",
              "label": "이상·양성 대상만"
            },
            {
              "value": "negative",
              "label": "정상·음성 대상만"
            },
            {
              "value": "mixed",
              "label": "정상·이상 전체 혼합"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          },
          "section": "numbers"
        },
        {
          "id": "total",
          "label": "전체 평가 대상 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "동일 단위",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "evaluated",
          "label": "판정 가능 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "동일 단위",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "detected",
          "label": "검출 확인 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "양성",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "missed",
          "label": "미검출 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "양성",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "unscored_count",
          "label": "미평가 수",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "동일 단위",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "ood_count",
          "label": "OOD 수 · 미평가의 부분집합인지 확인",
          "type": "number",
          "help": "수치가 확인된 경우만 입력하세요. 빈칸은 미확인입니다.",
          "required": false,
          "unit": "동일 단위",
          "min": 0,
          "integer": true,
          "section": "numbers",
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "quality_baseline": [
        {
          "id": "quality_link",
          "label": "제품·Lot과 측정값 연결 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "linked",
              "label": "같은 제품·Lot·시각으로 연결함"
            },
            {
              "value": "partial",
              "label": "일부만 연결함"
            },
            {
              "value": "none",
              "label": "연결하지 못함"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "distribution",
          "label": "측정 분포는 어떠했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "similar",
              "label": "비교 조건에서 유사"
            },
            {
              "value": "shift",
              "label": "평균·산포·꼬리 변화 후보"
            },
            {
              "value": "groups",
              "label": "Lot·조건별로 다름"
            },
            {
              "value": "inconclusive",
              "label": "분석했으나 판단 불가"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "msa",
          "label": "측정체계 검토 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "confirmed",
              "label": "반복성·분해능·측정 적합성을 확인"
            },
            {
              "value": "issues",
              "label": "측정체계 문제 발견"
            },
            {
              "value": "not_checked",
              "label": "아직 확인하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "stability": [
        {
          "id": "stability_result",
          "label": "안정성 검토의 결론은?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "stable",
              "label": "동일 조건의 안정성 확인"
            },
            {
              "value": "unstable",
              "label": "특수원인·조건 변화 등 불안정 확인"
            },
            {
              "value": "uncertain",
              "label": "분석했으나 안정성 미확정"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "phase1",
          "label": "어떤 기준으로 검토했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "phase1",
              "label": "동일 조건 Phase I 기준과 부분군 검토"
            },
            {
              "value": "mixed",
              "label": "여러 조건을 섞은 기준"
            },
            {
              "value": "not_defined",
              "label": "기준기간·부분군 미정"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "dependence",
          "label": "시간 의존성·상태 차이는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "addressed",
              "label": "점검하고 잔차·상태별 분석 등에 반영"
            },
            {
              "value": "none_found",
              "label": "점검 범위에서 문제를 발견하지 못함"
            },
            {
              "value": "not_checked",
              "label": "아직 점검하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "capability": [
        {
          "id": "spec_review",
          "label": "규격과 단위는 어떤 상태인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "two",
              "label": "실제 양측 규격·단위 확인"
            },
            {
              "value": "one",
              "label": "실제 단측 규격·단위 확인"
            },
            {
              "value": "none",
              "label": "실제 규격이 없음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "assumptions",
          "label": "공정능력의 전제는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "confirmed",
              "label": "안정성·분포·측정 적합·within SD 확인"
            },
            {
              "value": "non_normal",
              "label": "비정규 등으로 별도 방법 필요"
            },
            {
              "value": "unstable",
              "label": "공정 불안정"
            },
            {
              "value": "incomplete",
              "label": "일부 전제 미확인"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "capability_result",
          "label": "결과를 어느 범위로 보고하나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "capability",
              "label": "확인된 전제 범위의 능력지수"
            },
            {
              "value": "descriptive",
              "label": "관측기간 성능·분포의 기술치"
            },
            {
              "value": "withhold",
              "label": "지수 해석 보류"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "split": [
        {
          "id": "split_unit",
          "label": "주된 분할 단위는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "event",
              "label": "사건·운전 run"
            },
            {
              "value": "date",
              "label": "날짜·시간 순서"
            },
            {
              "value": "asset",
              "label": "설비·Lot 그룹"
            },
            {
              "value": "segment",
              "label": "Segment 단위"
            },
            {
              "value": "row",
              "label": "행 단위 무작위"
            },
            {
              "value": "none",
              "label": "아직 분리하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "fit_scope",
          "label": "전처리·특징 선택은 어디에서 학습했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "train",
              "label": "Train 또는 inner fold 안에서만 fit"
            },
            {
              "value": "all",
              "label": "전체 자료를 먼저 사용"
            },
            {
              "value": "not_done",
              "label": "아직 fit하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "overlap",
          "label": "같은 사건·중첩 창이 양쪽에 섞이나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "blocked",
              "label": "공유·겹침이 없도록 처리함"
            },
            {
              "value": "mixed",
              "label": "일부 공유·겹침이 있음"
            },
            {
              "value": "not_checked",
              "label": "아직 점검하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "forecast": [
        {
          "id": "baseline_model",
          "label": "비교한 기준 예측은?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "last",
              "label": "직전값 유지"
            },
            {
              "value": "trend",
              "label": "단순 추세·AR 기준"
            },
            {
              "value": "complex_only",
              "label": "복잡한 모델만 사용"
            },
            {
              "value": "not_done",
              "label": "아직 예측하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "future",
          "label": "미래 정보가 입력에 들어가나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "past_only",
              "label": "예측 시점에 이용 가능한 과거만 사용"
            },
            {
              "value": "future_used",
              "label": "미래·양방향 처리 값이 일부 포함"
            },
            {
              "value": "not_checked",
              "label": "아직 점검하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "forecast_result",
          "label": "예측 비교 결과는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "better",
              "label": "같은 평가에서 기준보다 개선"
            },
            {
              "value": "similar",
              "label": "비슷하거나 개선 없음"
            },
            {
              "value": "mixed",
              "label": "조건·horizon별로 다름"
            },
            {
              "value": "inconclusive",
              "label": "평가했으나 불확실"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "modal_inputs": [
        {
          "id": "modal_data",
          "label": "실제로 확보한 자료",
          "type": "multi",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "model",
              "label": "질량·강성·경계 모델"
            },
            {
              "value": "force",
              "label": "직접 계측 가진력"
            },
            {
              "value": "response",
              "label": "대역이 확인된 응답 파형"
            },
            {
              "value": "sync",
              "label": "입력·응답 동기화 근거"
            },
            {
              "value": "ambient",
              "label": "운전 가진 가정 검토"
            },
            {
              "value": "spatial",
              "label": "측점·방향·공간 관측성"
            },
            {
              "value": "none",
              "label": "아직 확보하지 못함"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "exclusive": [
            "none",
            "unknown"
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "modal_limits",
          "label": "현재 가장 큰 제약은?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "model",
              "label": "모델·경계 부족"
            },
            {
              "value": "force",
              "label": "가진·동기화 부족"
            },
            {
              "value": "band",
              "label": "파형·대역·길이 부족"
            },
            {
              "value": "spatial",
              "label": "공간 관측성 부족"
            },
            {
              "value": "none_found",
              "label": "검토 범위에서 필수 제약 없음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "modal_select": [
        {
          "id": "modal_path",
          "label": "어떤 경로를 검토하나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "fem",
              "label": "FEM 구조 모델"
            },
            {
              "value": "ema",
              "label": "EMA 입력·응답 계측"
            },
            {
              "value": "oma",
              "label": "OMA 운전 응답"
            },
            {
              "value": "stored",
              "label": "저장 신호 패턴만 기술"
            },
            {
              "value": "withhold",
              "label": "모드 분석 보류"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "modal_claim",
          "label": "현재 결과의 범위는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "model_only",
              "label": "모델 계산·가설"
            },
            {
              "value": "frequency",
              "label": "관측 모드 주파수·감쇠 후보"
            },
            {
              "value": "shape",
              "label": "관측성이 검토된 모드 형상"
            },
            {
              "value": "pattern",
              "label": "운전 피크·패턴"
            },
            {
              "value": "pending",
              "label": "아직 결과 없음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "fault_compare": [
        {
          "id": "fault_link",
          "label": "실제 고장과 신호를 연결했나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "linked",
              "label": "시각·유형·정비 기록으로 연결"
            },
            {
              "value": "partial",
              "label": "일부만 연결"
            },
            {
              "value": "none",
              "label": "연결하지 못함"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "alternatives",
          "label": "다른 원인 후보는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "tested",
              "label": "운전·센서·대안 고장 후보를 대조"
            },
            {
              "value": "listed",
              "label": "후보만 나열"
            },
            {
              "value": "not_checked",
              "label": "아직 대조하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "fault_claim",
          "label": "어디까지 주장하나요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "pattern",
              "label": "이상 패턴 관측"
            },
            {
              "value": "candidate",
              "label": "부위·물리 원인 후보"
            },
            {
              "value": "evidence",
              "label": "기존 원인 검증 기록과 대조"
            },
            {
              "value": "inconclusive",
              "label": "판단 불가"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "inventory": [
        {
          "id": "column_types",
          "label": "확인한 열의 종류",
          "type": "multi",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "numeric",
              "label": "수치값"
            },
            {
              "value": "category",
              "label": "범주·상태"
            },
            {
              "value": "time",
              "label": "시각"
            },
            {
              "value": "group",
              "label": "제품·설비·Lot ID"
            },
            {
              "value": "label",
              "label": "결과·라벨"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "unit_review",
          "label": "관측 단위는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "defined",
              "label": "대상·반복측정·단위를 정함"
            },
            {
              "value": "partial",
              "label": "일부만 정의"
            },
            {
              "value": "not_defined",
              "label": "아직 불분명"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "acquire": [
        {
          "id": "request_status",
          "label": "요청·점검 준비 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "listed",
              "label": "필요 항목을 정리함"
            },
            {
              "value": "requested",
              "label": "담당에게 요청함"
            },
            {
              "value": "received",
              "label": "일부 또는 전부 확보함"
            },
            {
              "value": "waiting",
              "label": "확보 대기"
            },
            {
              "value": "not_started",
              "label": "아직 시작하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "owner",
          "label": "누가 확인할 예정인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "analyst",
              "label": "분석 담당"
            },
            {
              "value": "operator",
              "label": "운전 담당"
            },
            {
              "value": "maintenance",
              "label": "보전·정비 담당"
            },
            {
              "value": "quality",
              "label": "품질·측정 담당"
            },
            {
              "value": "engineering",
              "label": "설계·설비 기술 담당"
            },
            {
              "value": "unassigned",
              "label": "담당 미정"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "next_step",
          "label": "다음 판단은 언제 하나요?",
          "type": "select",
          "help": "원본·로그·센서 사양",
          "required": true,
          "options": [
            {
              "value": "after_data",
              "label": "자료 확보 후"
            },
            {
              "value": "after_check",
              "label": "현장·센서 점검 후"
            },
            {
              "value": "next_run",
              "label": "다음 운전·시험 후"
            },
            {
              "value": "next_review",
              "label": "다음 검토 회의"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "get_quality": [
        {
          "id": "request_status",
          "label": "요청·점검 준비 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "listed",
              "label": "필요 항목을 정리함"
            },
            {
              "value": "requested",
              "label": "담당에게 요청함"
            },
            {
              "value": "received",
              "label": "일부 또는 전부 확보함"
            },
            {
              "value": "waiting",
              "label": "확보 대기"
            },
            {
              "value": "not_started",
              "label": "아직 시작하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "owner",
          "label": "누가 확인할 예정인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "analyst",
              "label": "분석 담당"
            },
            {
              "value": "operator",
              "label": "운전 담당"
            },
            {
              "value": "maintenance",
              "label": "보전·정비 담당"
            },
            {
              "value": "quality",
              "label": "품질·측정 담당"
            },
            {
              "value": "engineering",
              "label": "설계·설비 기술 담당"
            },
            {
              "value": "unassigned",
              "label": "담당 미정"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "next_step",
          "label": "다음 판단은 언제 하나요?",
          "type": "select",
          "help": "제품·Lot 품질값과 연결 키",
          "required": true,
          "options": [
            {
              "value": "after_data",
              "label": "자료 확보 후"
            },
            {
              "value": "after_check",
              "label": "현장·센서 점검 후"
            },
            {
              "value": "next_run",
              "label": "다음 운전·시험 후"
            },
            {
              "value": "next_review",
              "label": "다음 검토 회의"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "get_specs": [
        {
          "id": "request_status",
          "label": "요청·점검 준비 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "listed",
              "label": "필요 항목을 정리함"
            },
            {
              "value": "requested",
              "label": "담당에게 요청함"
            },
            {
              "value": "received",
              "label": "일부 또는 전부 확보함"
            },
            {
              "value": "waiting",
              "label": "확보 대기"
            },
            {
              "value": "not_started",
              "label": "아직 시작하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "owner",
          "label": "누가 확인할 예정인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "analyst",
              "label": "분석 담당"
            },
            {
              "value": "operator",
              "label": "운전 담당"
            },
            {
              "value": "maintenance",
              "label": "보전·정비 담당"
            },
            {
              "value": "quality",
              "label": "품질·측정 담당"
            },
            {
              "value": "engineering",
              "label": "설계·설비 기술 담당"
            },
            {
              "value": "unassigned",
              "label": "담당 미정"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "next_step",
          "label": "다음 판단은 언제 하나요?",
          "type": "select",
          "help": "고객·도면 규격",
          "required": true,
          "options": [
            {
              "value": "after_data",
              "label": "자료 확보 후"
            },
            {
              "value": "after_check",
              "label": "현장·센서 점검 후"
            },
            {
              "value": "next_run",
              "label": "다음 운전·시험 후"
            },
            {
              "value": "next_review",
              "label": "다음 검토 회의"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "get_fault": [
        {
          "id": "request_status",
          "label": "요청·점검 준비 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "listed",
              "label": "필요 항목을 정리함"
            },
            {
              "value": "requested",
              "label": "담당에게 요청함"
            },
            {
              "value": "received",
              "label": "일부 또는 전부 확보함"
            },
            {
              "value": "waiting",
              "label": "확보 대기"
            },
            {
              "value": "not_started",
              "label": "아직 시작하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "owner",
          "label": "누가 확인할 예정인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "analyst",
              "label": "분석 담당"
            },
            {
              "value": "operator",
              "label": "운전 담당"
            },
            {
              "value": "maintenance",
              "label": "보전·정비 담당"
            },
            {
              "value": "quality",
              "label": "품질·측정 담당"
            },
            {
              "value": "engineering",
              "label": "설계·설비 기술 담당"
            },
            {
              "value": "unassigned",
              "label": "담당 미정"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "next_step",
          "label": "다음 판단은 언제 하나요?",
          "type": "select",
          "help": "고장·정비 이력과 추가 센서",
          "required": true,
          "options": [
            {
              "value": "after_data",
              "label": "자료 확보 후"
            },
            {
              "value": "after_check",
              "label": "현장·센서 점검 후"
            },
            {
              "value": "next_run",
              "label": "다음 운전·시험 후"
            },
            {
              "value": "next_review",
              "label": "다음 검토 회의"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "cycle_pending": [
        {
          "id": "request_status",
          "label": "요청·점검 준비 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "listed",
              "label": "필요 항목을 정리함"
            },
            {
              "value": "requested",
              "label": "담당에게 요청함"
            },
            {
              "value": "received",
              "label": "일부 또는 전부 확보함"
            },
            {
              "value": "waiting",
              "label": "확보 대기"
            },
            {
              "value": "not_started",
              "label": "아직 시작하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "owner",
          "label": "누가 확인할 예정인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "analyst",
              "label": "분석 담당"
            },
            {
              "value": "operator",
              "label": "운전 담당"
            },
            {
              "value": "maintenance",
              "label": "보전·정비 담당"
            },
            {
              "value": "quality",
              "label": "품질·측정 담당"
            },
            {
              "value": "engineering",
              "label": "설계·설비 기술 담당"
            },
            {
              "value": "unassigned",
              "label": "담당 미정"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "next_step",
          "label": "다음 판단은 언제 하나요?",
          "type": "select",
          "help": "반복 경계 검증 근거",
          "required": true,
          "options": [
            {
              "value": "after_data",
              "label": "자료 확보 후"
            },
            {
              "value": "after_check",
              "label": "현장·센서 점검 후"
            },
            {
              "value": "next_run",
              "label": "다음 운전·시험 후"
            },
            {
              "value": "next_review",
              "label": "다음 검토 회의"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "stability_pending": [
        {
          "id": "request_status",
          "label": "요청·점검 준비 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "listed",
              "label": "필요 항목을 정리함"
            },
            {
              "value": "requested",
              "label": "담당에게 요청함"
            },
            {
              "value": "received",
              "label": "일부 또는 전부 확보함"
            },
            {
              "value": "waiting",
              "label": "확보 대기"
            },
            {
              "value": "not_started",
              "label": "아직 시작하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "owner",
          "label": "누가 확인할 예정인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "analyst",
              "label": "분석 담당"
            },
            {
              "value": "operator",
              "label": "운전 담당"
            },
            {
              "value": "maintenance",
              "label": "보전·정비 담당"
            },
            {
              "value": "quality",
              "label": "품질·측정 담당"
            },
            {
              "value": "engineering",
              "label": "설계·설비 기술 담당"
            },
            {
              "value": "unassigned",
              "label": "담당 미정"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "next_step",
          "label": "다음 판단은 언제 하나요?",
          "type": "select",
          "help": "안정성 검증 근거",
          "required": true,
          "options": [
            {
              "value": "after_data",
              "label": "자료 확보 후"
            },
            {
              "value": "after_check",
              "label": "현장·센서 점검 후"
            },
            {
              "value": "next_run",
              "label": "다음 운전·시험 후"
            },
            {
              "value": "next_review",
              "label": "다음 검토 회의"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ],
      "stabilize": [
        {
          "id": "request_status",
          "label": "요청·점검 준비 상태는?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "listed",
              "label": "필요 항목을 정리함"
            },
            {
              "value": "requested",
              "label": "담당에게 요청함"
            },
            {
              "value": "received",
              "label": "일부 또는 전부 확보함"
            },
            {
              "value": "waiting",
              "label": "확보 대기"
            },
            {
              "value": "not_started",
              "label": "아직 시작하지 않음"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "owner",
          "label": "누가 확인할 예정인가요?",
          "type": "select",
          "help": "",
          "required": true,
          "options": [
            {
              "value": "analyst",
              "label": "분석 담당"
            },
            {
              "value": "operator",
              "label": "운전 담당"
            },
            {
              "value": "maintenance",
              "label": "보전·정비 담당"
            },
            {
              "value": "quality",
              "label": "품질·측정 담당"
            },
            {
              "value": "engineering",
              "label": "설계·설비 기술 담당"
            },
            {
              "value": "unassigned",
              "label": "담당 미정"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        },
        {
          "id": "next_step",
          "label": "다음 판단은 언제 하나요?",
          "type": "select",
          "help": "특수원인·운전조건 점검",
          "required": true,
          "options": [
            {
              "value": "after_data",
              "label": "자료 확보 후"
            },
            {
              "value": "after_check",
              "label": "현장·센서 점검 후"
            },
            {
              "value": "next_run",
              "label": "다음 운전·시험 후"
            },
            {
              "value": "next_review",
              "label": "다음 검토 회의"
            },
            {
              "value": "unknown",
              "label": "아직 확인하지 못함"
            }
          ],
          "when": {
            "id": "outcome",
            "in": [
              "done"
            ]
          }
        }
      ]
    },
    "validationFields": [
      {
        "id": "assessment",
        "label": "이번에 어느 수준의 평가를 했나요?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "performed",
            "label": "실제 평가를 수행함"
          },
          {
            "value": "development",
            "label": "개발·탐색 결과만 정리함"
          },
          {
            "value": "pending",
            "label": "자료 부족으로 최종 평가 보류"
          }
        ]
      },
      {
        "id": "evidence",
        "label": "무엇을 확인한 결과인가요?",
        "type": "select",
        "help": "주된 근거 하나를 고릅니다. 근거 종류 선택은 원문 확인·수행을 자동 검증하지 않습니다.",
        "required": true,
        "options": [
          {
            "value": "plan",
            "label": "목표·업무 요구사항을 검토함"
          },
          {
            "value": "raw",
            "label": "원본 값·시간 열을 직접 확인함"
          },
          {
            "value": "chart",
            "label": "그래프·파형을 확인함"
          },
          {
            "value": "table",
            "label": "계산 결과·특징표를 확인함"
          },
          {
            "value": "code_log",
            "label": "코드 실행 로그·분할표를 확인함"
          },
          {
            "value": "spec",
            "label": "센서 사양서·제품 규격을 확인함"
          },
          {
            "value": "field_log",
            "label": "현장·정비·고장 이력을 확인함"
          },
          {
            "value": "kamp_audit",
            "label": "현재 첨부 KAMP 감사 결과를 검토함"
          },
          {
            "value": "none",
            "label": "확인할 근거 자료가 없음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      },
      {
        "id": "split_unit",
        "label": "어떤 단위로 분리했나요?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "event",
            "label": "독립성 검토한 사건·run"
          },
          {
            "value": "date",
            "label": "날짜·시간"
          },
          {
            "value": "asset",
            "label": "설비·Lot 그룹"
          },
          {
            "value": "segment",
            "label": "Segment 단위"
          },
          {
            "value": "row",
            "label": "행 단위 무작위"
          },
          {
            "value": "none",
            "label": "분리하지 않음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      },
      {
        "id": "fit_scope",
        "label": "전처리·특징 선택의 fit 범위는?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "train",
            "label": "Train·inner fold 안에서만 fit"
          },
          {
            "value": "all",
            "label": "전체 자료에 먼저 fit"
          },
          {
            "value": "not_done",
            "label": "아직 fit하지 않음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      },
      {
        "id": "threshold",
        "label": "임계값은 언제 정했나요?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "calibration",
            "label": "별도 Calibration에서 정하고 고정"
          },
          {
            "value": "train",
            "label": "Train 기준으로 정하고 평가 전에 고정"
          },
          {
            "value": "test_tuned",
            "label": "평가/Test 결과를 보며 변경"
          },
          {
            "value": "not_fixed",
            "label": "아직 고정하지 않음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      },
      {
        "id": "test_source",
        "label": "평가 자료의 출처는?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "heldout",
            "label": "선택·보정에 미사용한 보존 Test"
          },
          {
            "value": "new",
            "label": "새 날짜·설비·사건의 별도 평가 자료"
          },
          {
            "value": "development",
            "label": "개발·보정에 사용한 자료"
          },
          {
            "value": "none",
            "label": "아직 평가 자료 없음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      },
      {
        "id": "label_trust",
        "label": "정답·라벨은 어떻게 확인했나요?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "verified",
            "label": "실제 사건·검사·현장 근거와 대조"
          },
          {
            "value": "code",
            "label": "상태 코드만 있고 의미는 미검증"
          },
          {
            "value": "none",
            "label": "라벨 없음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      },
      {
        "id": "unscored",
        "label": "판정 불가·OOD는 어떻게 다뤘나요?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "separate",
            "label": "별도 집계·제외 이유 보고"
          },
          {
            "value": "none",
            "label": "미평가 없음을 확인"
          },
          {
            "value": "as_normal",
            "label": "정상으로 합침"
          },
          {
            "value": "as_fn",
            "label": "FN에 합침"
          },
          {
            "value": "dropped",
            "label": "제외하고 따로 보고하지 않음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      },
      {
        "id": "checks",
        "label": "추가로 확인한 항목",
        "type": "multi",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "leakage_audit",
            "label": "누수·같은 사건·중첩 창의 공유를 점검함"
          },
          {
            "value": "by_regime",
            "label": "운전조건별 성능"
          },
          {
            "value": "event_delay",
            "label": "사건 단위 검출·지연"
          },
          {
            "value": "coverage",
            "label": "전체 Coverage"
          },
          {
            "value": "sensitivity",
            "label": "경계·설정 민감도"
          },
          {
            "value": "uncertainty",
            "label": "의존성을 고려한 불확실성"
          },
          {
            "value": "failures",
            "label": "오경보·미탐지 사례"
          },
          {
            "value": "none",
            "label": "아직 확인하지 않음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ],
        "exclusive": [
          "none",
          "unknown"
        ]
      }
    ],
    "decisionFields": [
      {
        "id": "action",
        "label": "다음에 무엇을 하나요?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "collect",
            "label": "추가 자료 요청"
          },
          {
            "value": "sensor",
            "label": "센서·데이터 품질 점검"
          },
          {
            "value": "operation",
            "label": "운전조건·기준 범위 확인"
          },
          {
            "value": "machine",
            "label": "설비 점검 후보 등록"
          },
          {
            "value": "experiment",
            "label": "개선안 확인 실험 설계"
          },
          {
            "value": "monitor",
            "label": "조건을 고정하고 재관측"
          },
          {
            "value": "defer",
            "label": "판단·조치 보류"
          }
        ]
      },
      {
        "id": "triggers",
        "label": "이 조치를 정한 이유",
        "type": "multi",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "quality",
            "label": "데이터·측정 신뢰 부족"
          },
          {
            "value": "rms",
            "label": "진폭·RMS 기준 이탈"
          },
          {
            "value": "timing",
            "label": "반복 시간·경계 변화"
          },
          {
            "value": "shape",
            "label": "파형 형태 차이"
          },
          {
            "value": "coupling",
            "label": "센서 관계·잔차 이탈"
          },
          {
            "value": "ood",
            "label": "지원영역 밖·새 조건"
          },
          {
            "value": "product",
            "label": "제품·공정 품질 변화"
          },
          {
            "value": "validation",
            "label": "독립 검증 근거 부족"
          },
          {
            "value": "none",
            "label": "확정할 근거 부족"
          },
          {
            "value": "other",
            "label": "그 밖의 이유 · 메모 선택"
          }
        ],
        "exclusive": [
          "none"
        ]
      },
      {
        "id": "target",
        "label": "먼저 확인할 대상은?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "data",
            "label": "원본·시간·수집 체계"
          },
          {
            "value": "sensor",
            "label": "센서·Calibration·동기화"
          },
          {
            "value": "operation",
            "label": "레시피·속도·부하"
          },
          {
            "value": "mechanical",
            "label": "기계·체결·회전부 후보"
          },
          {
            "value": "hydraulic",
            "label": "유압·압력·유량 후보"
          },
          {
            "value": "electrical",
            "label": "전기·전류 계측 후보"
          },
          {
            "value": "product",
            "label": "제품·Lot·측정체계"
          },
          {
            "value": "unknown",
            "label": "대상부터 추가 확인"
          }
        ]
      },
      {
        "id": "owner",
        "label": "담당 역할은?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "analyst",
            "label": "분석 담당"
          },
          {
            "value": "operator",
            "label": "운전 담당"
          },
          {
            "value": "maintenance",
            "label": "보전·정비 담당"
          },
          {
            "value": "quality",
            "label": "품질·측정 담당"
          },
          {
            "value": "engineering",
            "label": "설계·설비 기술 담당"
          },
          {
            "value": "unassigned",
            "label": "담당 미정"
          }
        ]
      },
      {
        "id": "review_when",
        "label": "언제 다시 판단하나요?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "after_data",
            "label": "자료 확보 후"
          },
          {
            "value": "after_check",
            "label": "점검·수정 후"
          },
          {
            "value": "next_run",
            "label": "다음 운전·시험 후"
          },
          {
            "value": "next_review",
            "label": "다음 검토 회의"
          },
          {
            "value": "unplanned",
            "label": "일정 미정"
          }
        ]
      },
      {
        "id": "success",
        "label": "다음 검토에서 무엇을 확인하나요?",
        "type": "multi",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "data",
            "label": "필요 자료·메타데이터 확보"
          },
          {
            "value": "reproduce",
            "label": "현상 재현·경쟁 가설 대조"
          },
          {
            "value": "false_alarm",
            "label": "오경보 변화"
          },
          {
            "value": "recall",
            "label": "놓친 이상 변화"
          },
          {
            "value": "coverage",
            "label": "판정 가능 범위"
          },
          {
            "value": "stability",
            "label": "공정·조건 안정성"
          },
          {
            "value": "quality",
            "label": "제품 품질·CTQ"
          },
          {
            "value": "independent",
            "label": "독립 Test·새 사건 결과"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      }
    ],
    "expertFields": [
      {
        "id": "progress",
        "label": "실제 수행 상태는?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "performed",
            "label": "수행 결과를 검토함"
          },
          {
            "value": "planned",
            "label": "계획·전제만 검토함"
          },
          {
            "value": "blocked",
            "label": "필수 조건 부족으로 보류"
          },
          {
            "value": "irrelevant",
            "label": "해당 없음·제외"
          }
        ]
      },
      {
        "id": "evidence",
        "label": "무엇을 확인한 결과인가요?",
        "type": "select",
        "help": "주된 근거 하나를 고릅니다. 근거 종류 선택은 원문 확인·수행을 자동 검증하지 않습니다.",
        "required": true,
        "options": [
          {
            "value": "plan",
            "label": "목표·업무 요구사항을 검토함"
          },
          {
            "value": "raw",
            "label": "원본 값·시간 열을 직접 확인함"
          },
          {
            "value": "chart",
            "label": "그래프·파형을 확인함"
          },
          {
            "value": "table",
            "label": "계산 결과·특징표를 확인함"
          },
          {
            "value": "code_log",
            "label": "코드 실행 로그·분할표를 확인함"
          },
          {
            "value": "spec",
            "label": "센서 사양서·제품 규격을 확인함"
          },
          {
            "value": "field_log",
            "label": "현장·정비·고장 이력을 확인함"
          },
          {
            "value": "kamp_audit",
            "label": "현재 첨부 KAMP 감사 결과를 검토함"
          },
          {
            "value": "none",
            "label": "확인할 근거 자료가 없음"
          },
          {
            "value": "unknown",
            "label": "아직 확인하지 못함"
          }
        ]
      },
      {
        "id": "finding",
        "label": "검토 결과의 성격은?",
        "type": "select",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "no_issue",
            "label": "점검 범위에서 문제 미발견"
          },
          {
            "value": "difference",
            "label": "차이·이탈·변화 후보 확인"
          },
          {
            "value": "assumption",
            "label": "가정·지원영역 위반 확인"
          },
          {
            "value": "inconclusive",
            "label": "검토했으나 결론 불가"
          },
          {
            "value": "pending",
            "label": "수행 전·추가 정보 필요"
          }
        ]
      },
      {
        "id": "limits",
        "label": "명시할 한계",
        "type": "multi",
        "help": "",
        "required": true,
        "options": [
          {
            "value": "none",
            "label": "별도 추가 한계 미발견"
          },
          {
            "value": "source",
            "label": "측정·라벨 근거 부족"
          },
          {
            "value": "dependence",
            "label": "독립성·표본 부족"
          },
          {
            "value": "leakage",
            "label": "분할·누수·보정 제약"
          },
          {
            "value": "coverage",
            "label": "미평가·지원영역 제약"
          },
          {
            "value": "causal",
            "label": "원인·개입 효과 미검증"
          },
          {
            "value": "other",
            "label": "기타 · 메모 선택"
          }
        ],
        "exclusive": [
          "none"
        ]
      }
    ],
    "limits": {
      "maxNote": 2000,
      "maxFormFields": 50
    },
    "planningTaskIds": [
      "scope",
      "acquire",
      "get_quality",
      "get_specs",
      "get_fault",
      "cycle_pending",
      "stability_pending",
      "stabilize"
    ],
    "formPresets": {
      "validation_pending": {
        "key": "validation",
        "answers": {
          "assessment": "pending",
          "evidence": "none",
          "split_unit": "unknown",
          "fit_scope": "unknown",
          "threshold": "unknown",
          "test_source": "none",
          "label_trust": "unknown",
          "unscored": "unknown",
          "checks": [
            "unknown"
          ]
        }
      },
      "decision_collect": {
        "key": "decision",
        "answers": {
          "action": "collect",
          "triggers": [
            "none"
          ],
          "target": "data",
          "owner": "unassigned",
          "review_when": "after_data",
          "success": [
            "data",
            "independent"
          ]
        }
      }
    },
    "taskReasonIds": {
      "scope": [
        "different_route",
        "irrelevant",
        "unknown",
        "other"
      ],
      "audit": [
        "data",
        "sensor",
        "time",
        "labels",
        "unknown",
        "other"
      ],
      "segment": [
        "time",
        "data",
        "samples",
        "unknown",
        "other"
      ],
      "baseline": [
        "data",
        "time",
        "reference",
        "samples",
        "unknown",
        "other"
      ],
      "period_check": [
        "time",
        "samples",
        "sensor",
        "boundary",
        "unknown",
        "other"
      ],
      "cycle_check": [
        "boundary",
        "samples",
        "time",
        "sensor",
        "unknown",
        "other"
      ],
      "cycle_shape": [
        "boundary",
        "reference",
        "samples",
        "time",
        "unknown",
        "other"
      ],
      "partial": [
        "boundary",
        "time",
        "data",
        "different_route",
        "unknown",
        "other"
      ],
      "coverage": [
        "data",
        "test",
        "labels",
        "outside",
        "unknown",
        "other"
      ],
      "coupling": [
        "reference",
        "sensor",
        "samples",
        "outside",
        "unknown",
        "other"
      ],
      "quality_baseline": [
        "data",
        "specs",
        "sensor",
        "unknown",
        "other"
      ],
      "stability": [
        "stability",
        "samples",
        "reference",
        "unknown",
        "other"
      ],
      "capability": [
        "specs",
        "stability",
        "samples",
        "unknown",
        "other"
      ],
      "split": [
        "test",
        "data",
        "samples",
        "labels",
        "unknown",
        "other"
      ],
      "forecast": [
        "test",
        "data",
        "samples",
        "time",
        "unknown",
        "other"
      ],
      "modal_inputs": [
        "sensor",
        "samples",
        "data",
        "unknown",
        "other"
      ],
      "modal_select": [
        "sensor",
        "samples",
        "data",
        "different_route",
        "unknown",
        "other"
      ],
      "fault_compare": [
        "labels",
        "sensor",
        "samples",
        "unknown",
        "other"
      ],
      "inventory": [
        "data",
        "sensor",
        "labels",
        "unknown",
        "other"
      ],
      "acquire": [
        "data",
        "sensor",
        "specs",
        "labels",
        "test",
        "unknown",
        "other"
      ],
      "get_quality": [
        "data",
        "sensor",
        "specs",
        "labels",
        "test",
        "unknown",
        "other"
      ],
      "get_specs": [
        "data",
        "sensor",
        "specs",
        "labels",
        "test",
        "unknown",
        "other"
      ],
      "get_fault": [
        "data",
        "sensor",
        "specs",
        "labels",
        "test",
        "unknown",
        "other"
      ],
      "cycle_pending": [
        "data",
        "sensor",
        "specs",
        "labels",
        "test",
        "unknown",
        "other"
      ],
      "stability_pending": [
        "data",
        "sensor",
        "specs",
        "labels",
        "test",
        "unknown",
        "other"
      ],
      "stabilize": [
        "data",
        "sensor",
        "specs",
        "labels",
        "test",
        "unknown",
        "other"
      ]
    },
    "principle": "선택·체크·확인된 숫자로 기록 생성. 입력 근거는 사용자 확인이며 독립 검증을 자동 증명하지 않음."
  }
} /* EDSS_KB_END */;
// 1 CONFIG / 2 CONDITION_REGISTRY / 3 DOMAIN_REGISTRY / 4 GATE_REGISTRY /
// 5 METHOD_REGISTRY / 6 PRESET_REGISTRY: embedded KB, no file/network dependency.
function createEDSS(KB) {
  'use strict';
  const CONFIG=KB.config, CONDITION_REGISTRY=KB.conditions, DOMAIN_REGISTRY=KB.domains;
  const GATE_REGISTRY=KB.gates, METHOD_REGISTRY=KB.methods, PRESET_REGISTRY=KB.presets;
  const C=new Map(CONDITION_REGISTRY.map(c=>[c.id,c])), M=new Map(METHOD_REGISTRY.map(m=>[m.id,m]));
  const TRI=['YES','NO','UNKNOWN','NA'];
  const copy=x=>JSON.parse(JSON.stringify(x));
  const finite=x=>typeof x==='number'&&Number.isFinite(x);
  const positive=x=>finite(x)&&x>0;
  const ratio=(a,b)=>finite(a)&&positive(b)?a/b:null;
  function normalize(id,value){
    const c=C.get(id); if(!c)throw Error('존재하지 않는 조건 ID: '+id);
    if(c.inputType==='derived')return null;
    if(value===null||value===undefined||value===''||(typeof value==='string'&&!value.trim()))return c.inputType==='tri'?'UNKNOWN':null;
    if(c.inputType==='tri'){if(!TRI.includes(value))throw Error(c.name+': YES/NO/UNKNOWN/NA 필요');return value;}
    if(c.inputType==='number'){
      if(!['number','string'].includes(typeof value))throw Error(c.name+': 숫자 형식 필요');
      const v=typeof value==='number'?value:Number(value);
      if(!finite(v))throw Error(c.name+': 유효한 유한 숫자 필요');
      if(c.min!==undefined&&v<c.min)throw Error(c.name+': '+c.min+' 이상 필요');
      if(c.max!==undefined&&v>c.max)throw Error(c.name+': '+c.max+' 이하 필요');
      if(c.integer&&!Number.isInteger(v))throw Error(c.name+': 정수 필요');
      return v;
    }
    if(c.inputType==='select'&&!c.choices.some(x=>x[0]===value))throw Error(c.name+': 허용되지 않은 선택값');
    if(typeof value!=='string')throw Error(c.name+': 문자열 필요');
    if(value.length>20000)throw Error(c.name+': 입력이 너무 깁니다');return value;
  }
  function blankValues(){return Object.fromEntries(CONDITION_REGISTRY.filter(c=>c.inputType!=='derived').map(c=>[c.id,copy(c.defaultValue)]));}
  function preset(id){const p=PRESET_REGISTRY.find(p=>p.id===id);if(!p)throw Error('Preset 없음');return {schemaVersion:1,kbVersion:KB.version,presetId:id,values:{...blankValues(),...copy(p.values)},currentGate:CONFIG.defaultGate,gateEvidence:{},methodEvidence:{},noteLinks:{},revision:0};}
  function derive(values){
    const v={...values}; let fs=positive(v.fs)?v.fs:(!finite(v.fs)&&positive(v.dt)?1/v.dt:null);
    v.fs_effective=fs;
    v.sampling_consistent=finite(v.fs)&&finite(v.dt)?(positive(v.fs)&&positive(v.dt)&&Math.abs(v.fs*v.dt-1)<=.01?'YES':'NO'):(positive(fs)?'YES':'UNKNOWN');
    v.nyquist_ok=positive(fs)&&finite(v.fmax)?(positive(v.fmax)&&fs>2*v.fmax?'YES':'NO'):'UNKNOWN';
    v.band_ok=positive(v.bandwidth)&&finite(v.fmax)?(v.bandwidth>=v.fmax&&positive(v.fmax)?'YES':'NO'):'UNKNOWN';
    v.resolution_ok=positive(fs)&&positive(v.n)&&positive(v.df_target)?(fs/v.n<=v.df_target?'YES':'NO'):'UNKNOWN';
    v.spec_valid=finite(v.usl)&&finite(v.lsl)?(v.usl>v.lsl?'YES':'NO'):(finite(v.usl)||finite(v.lsl)?'YES':'UNKNOWN');
    v.positive_scale=finite(v.sd)?(v.sd>0?'YES':'NO'):'UNKNOWN';
    return v;
  }
  // 7 RULE_ENGINE. No eval, Function or dynamic source evaluation in rule data.
  function combine(op,results){
    if(op==='and')return results.some(x=>x.value==='NO')?'NO':results.some(x=>x.value==='UNKNOWN'||x.value==='NA')?'UNKNOWN':'YES';
    return results.some(x=>x.value==='YES')?'YES':results.some(x=>x.value==='UNKNOWN'||x.value==='NA')?'UNKNOWN':'NO';
  }
  function rule(r,v,resolve){
    if(!r||!r.op)throw Error('규칙 구조 오류');
    if(r.op==='const')return {value:r.value,rule:r,children:[]};
    if(r.op==='and'||r.op==='or'){
      if(!Array.isArray(r.rules)||!r.rules.length)throw Error('빈 복합 규칙');
      const children=r.rules.map(x=>rule(x,v,resolve));return {value:combine(r.op,children),rule:r,children};
    }
    if(r.op==='not'){const child=rule(r.rule,v,resolve);return {value:child.value==='YES'?'NO':child.value==='NO'?'YES':'UNKNOWN',rule:r,children:[child]};}
    if(r.op==='if'){
      const check=rule(r.when,v,resolve);
      if(check.value==='YES'||check.value==='NO'){const branch=rule(check.value==='YES'?r.then:r.else,v,resolve);return {value:branch.value,rule:r,children:[branch],condition:check};}
      const a=rule(r.then,v,resolve),b=rule(r.else,v,resolve);return {value:a.value===b.value?a.value:'UNKNOWN',rule:r,children:[check,a,b]};
    }
    if(r.op==='method'){
      if(!M.has(r.id))throw Error('존재하지 않는 방법 ID: '+r.id);
      const d=resolve(r.id);return {value:d.status==='blocked'?'NO':['ready','conditional'].includes(d.status)?'YES':'UNKNOWN',rule:r,children:[],name:M.get(r.id).name};
    }
    if(r.op==='goal')return {value:!v.goal?'UNKNOWN':r.values.includes(v.goal)?'YES':'NO',rule:r,children:[]};
    const c=C.get(r.id);if(!c)throw Error('존재하지 않는 조건 ID: '+r.id);
    let value=v[r.id];if(r.id==='fs')value=v.fs_effective;
    let result='UNKNOWN';
    if(r.op==='known') result=value===null||value===undefined||value===''||value==='UNKNOWN'?'UNKNOWN':value==='NA'?(r.allowNA?'YES':'UNKNOWN'):'YES';
    else if(value==='NA')result=r.allowNA?'YES':'UNKNOWN';
    else if(value===null||value===undefined||value===''||value==='UNKNOWN')result='UNKNOWN';
    else if(r.op==='is')result=value===r.value?'YES':'NO';
    else if(r.op==='eq')result=value===r.value?'YES':'NO';
    else if(['gt','gte','lt','lte','between'].includes(r.op)){
      if(finite(value))result=(r.op==='gt'?value>r.value:r.op==='gte'?value>=r.value:r.op==='lt'?value<r.value:r.op==='lte'?value<=r.value:value>=r.min&&value<=r.max)?'YES':'NO';
    }else throw Error('알 수 없는 연산자: '+r.op);
    return {value:result,rule:r,children:[],name:c.name,actual:value};
  }
  function leaves(result,onlyUnresolved=true){
    if(onlyUnresolved&&result.value==='YES')return [];
    if(result.rule.op==='not'&&result.value!=='YES')return leaves(result.children[0],false).map(x=>({...x,value:result.value,negated:true}));
    if(result.children.length){
      // OR: satisfied branches already return above; otherwise retain all alternatives with their rules.
      return result.children.flatMap(x=>leaves(x,onlyUnresolved));
    }
    return [result];
  }
  function evaluate(state){
    const v=derive(state.values), results=new Map(), visiting=new Set();
    function resolve(id){
      if(results.has(id))return results.get(id);
      if(visiting.has(id))throw Error('방법 의존 순환: '+id);
      const m=M.get(id);if(!m)throw Error('방법 ID 없음: '+id);visiting.add(id);
      const app=m.applicability?rule(m.applicability,v,resolve):null;
      const required=m.requiredRules.map(r=>rule(r,v,resolve)),recommended=m.recommendedRules.map(r=>rule(r,v,resolve));
      let status=app?.value==='NO'?'na':required.some(r=>r.value==='NO')?'blocked':app?.value==='UNKNOWN'||required.some(r=>r.value!=='YES')?'unknown':recommended.some(r=>r.value!=='YES')?'conditional':'ready';
      const result={id,status,required,recommended,app,unresolved:required.flatMap(r=>leaves(r)),recommendations:recommended.flatMap(r=>leaves(r)),fulfilled:required.filter(r=>r.value==='YES').length,total:required.length};
      results.set(id,result);visiting.delete(id);return result;
    }
    METHOD_REGISTRY.forEach(m=>resolve(m.id));return {values:v,results};
  }
  // 8 CALCULATORS. Undefined inputs or zero denominators remain null, never fabricated zero.
  function calculate(values){
    const v=derive(values), fs=v.fs_effective, n=v.n, t=positive(fs)&&positive(n)?n/fs:null;
    const dsp={fs,nyquist:positive(fs)?fs/2:null,recordDFT:t,span:positive(fs)&&positive(n)?(n-1)/fs:null,grid:positive(fs)&&positive(n)?fs/n:null,paddedGrid:positive(fs)&&positive(v.nfft)&&v.nfft>=n?fs/v.nfft:null,cyclesObserved:positive(t)&&positive(v.fmin)?t*v.fmin:null,samplesPerCycle:positive(fs)&&positive(v.cycle_time)?fs*v.cycle_time:null,samplingRatio:positive(fs)&&positive(v.fmax)?fs/v.fmax:null,requiredN:positive(fs)&&positive(v.df_target)?Math.ceil(fs/v.df_target):null,requiredT:positive(v.df_target)?1/v.df_target:null,rpmHz:finite(v.rpm)?v.rpm/60:null,orderHz:finite(v.rpm)&&finite(v.order)?v.rpm/60*v.order:null,stftTime:positive(fs)&&positive(v.stft_n)&&v.stft_n<=n?v.stft_n/fs:null,stftGrid:positive(fs)&&positive(v.stft_n)&&v.stft_n<=n?fs/v.stft_n:null,stftHop:positive(fs)&&positive(v.stft_n)&&finite(v.overlap)&&v.overlap<v.stft_n?(v.stft_n-v.overlap)/fs:null,harmonics:[]};
    const fundamental=positive(v.cycle_time)?1/v.cycle_time:positive(v.rpm)?v.rpm/60:null;
    if(fundamental&&positive(fs)){const count=positive(v.harmonics)?v.harmonics:5;for(let h=1;h<=Math.min(count,20);h++)dsp.harmonics.push({order:h,hz:h*fundamental,inBand:h*fundamental<fs/2});dsp.harmonicsInBand=Math.max(0,Math.ceil((fs/2)/fundamental)-1);}
    const wn=positive(v.k)&&positive(v.mass)?Math.sqrt(v.k/v.mass):null, cc=wn?2*Math.sqrt(v.k*v.mass):null,zeta=positive(cc)&&finite(v.c)?v.c/cc:null,fn=wn?wn/(2*Math.PI):null,r=positive(fn)&&finite(v.force_hz)?v.force_hz/fn:null;
    const denominator=finite(r)&&finite(zeta)?Math.sqrt((1-r*r)**2+(2*zeta*r)**2):null;
    const delta=positive(v.peak1)&&positive(v.peak2)&&v.peak1>v.peak2&&positive(v.decay_cycles)?Math.log(v.peak1/v.peak2)/v.decay_cycles:null;
    const vibration={fn,criticalDamping:cc,zeta,fd:fn&&finite(zeta)&&zeta<1?fn*Math.sqrt(1-zeta*zeta):null,frequencyRatio:r,magnification:ratio(1,denominator),forceTransmissibility:denominator?Math.sqrt(1+(2*zeta*r)**2)/denominator:null,logDecrement:delta,zetaFromDecay:delta?delta/Math.sqrt(4*Math.PI*Math.PI+delta*delta):null,modelConfirmed:v.sdof==='YES'&&v.linear==='YES'&&v.boundary==='YES'};
    let a=null,sampleError=null;
    if(v.samples){const parts=v.samples.trim().split(/[\s,;]+/);if(parts.length>10000)sampleError='최대 10000개까지 입력';else if(parts.some(x=>!Number.isFinite(Number(x))))sampleError='숫자가 아닌 값이 포함되어 있습니다';else a=parts.map(Number);}
    const mean=sampleError?null:a?.length?a.reduce((s,x)=>s+x,0)/a.length:v.mean;
    const sd=sampleError?null:a?.length>1?Math.sqrt(a.reduce((s,x)=>s+(x-mean)**2,0)/(a.length-1)):a?.length===1?null:v.sd;
    const count=sampleError?null:a?.length||v.effective_n;
    const quantile=(arr,p)=>{const q=[...arr].sort((x,y)=>x-y),pos=(q.length-1)*p,i=Math.floor(pos);return q[i]+(q[Math.ceil(pos)]-q[i])*(pos-i);};
    const stats={n:count,mean,sd,cv:finite(mean)&&mean!==0&&finite(sd)?sd/Math.abs(mean):null,iqr:a?.length?quantile(a,.75)-quantile(a,.25):null,z:finite(v.z_value)&&finite(mean)&&positive(sd)?(v.z_value-mean)/sd:null,normalFraction:ratio(v.normal_rows,v.rows),abnormalFraction:ratio(v.abnormal_rows,v.rows),imbalance:ratio(v.normal_rows,v.abnormal_rows),effectiveN_AR1:positive(count)&&finite(v.rho1)?count*(1-v.rho1)/(1+v.rho1):null,meanCI95:v.independent==='YES'&&v.normality==='YES'&&finite(mean)&&positive(sd)&&count>=2?[mean-1.96*sd/Math.sqrt(count),mean+1.96*sd/Math.sqrt(count)]:null,effectD:null,sampleError};
    if(finite(mean)&&finite(v.mean2)&&positive(sd)&&positive(v.sd2)&&count>=2&&v.n2>=2){const pooled=Math.sqrt(((count-1)*sd*sd+(v.n2-1)*v.sd2*v.sd2)/(count+v.n2-2));stats.effectD=ratio(mean-v.mean2,pooled);}
    const spec=values.specs==='YES'&&v.spec_valid==='YES'&&(finite(v.usl)||finite(v.lsl));
    const capability=(s,two)=>!spec||!positive(s)||!finite(mean)?null:two?(finite(v.usl)&&finite(v.lsl)?(v.usl-v.lsl)/(6*s):null):Math.min(...[finite(v.usl)?(v.usl-mean)/(3*s):null,finite(v.lsl)?(mean-v.lsl)/(3*s):null].filter(finite));
    const canCp=v.stable==='YES'&&v.normality==='YES'&&v.ms_quality==='YES'&&v.independent==='YES';
    const mrSigma=positive(v.mrbar)?v.mrbar/1.128:null;
    const ewSigma=positive(sd)&&positive(v.lambda)&&v.lambda<=1&&positive(v.ewma_t)?sd*Math.sqrt(v.lambda/(2-v.lambda)*(1-(1-v.lambda)**(2*v.ewma_t))):null;
    const controlOK=v.phase1==='YES'&&v.regime_known==='YES'&&v.independent==='YES';
    const sqc={Cp:canCp?capability(v.within_sd,true):null,Cpk:canCp?capability(v.within_sd,false):null,Pp:capability(sd,true),Ppk:capability(sd,false),withinSD:mrSigma,I_LCL:controlOK&&finite(mean)&&mrSigma?mean-3*mrSigma:null,I_UCL:controlOK&&finite(mean)&&mrSigma?mean+3*mrSigma:null,MR_UCL:controlOK&&positive(v.mrbar)?3.267*v.mrbar:null,EWMA_LCL:controlOK&&finite(mean)&&ewSigma&&positive(v.limit_l)?mean-v.limit_l*ewSigma:null,EWMA_UCL:controlOK&&finite(mean)&&ewSigma&&positive(v.limit_l)?mean+v.limit_l*ewSigma:null,DPMO:finite(v.defects)&&positive(v.opportunities)&&v.defects<=v.opportunities?v.defects/v.opportunities*1e6:null};
    const counts=['tp','fp','tn','fn','abstain_pos','abstain_neg'].map(k=>v[k]);
    const [tp,fp,tn,fn0,ap,an]=counts, matrix=[tp,fp,tn,fn0].every(finite), all=counts.every(finite),evalN=matrix?tp+fp+tn+fn0:null,total=all?evalN+ap+an:null;
    const performance={precision:matrix?ratio(tp,tp+fp):null,recall:matrix?ratio(tp,tp+fn0):null,F1:matrix?ratio(2*tp,2*tp+fp+fn0):null,specificity:matrix?ratio(tn,tn+fp):null,FPR:matrix?ratio(fp,tn+fp):null,FNR:matrix?ratio(fn0,tp+fn0):null,accuracy:matrix?ratio(tp+tn,evalN):null,coverage:all?ratio(evalN,total):null,positiveCoverage:all?ratio(tp+fn0,tp+fn0+ap):null,confirmedYield:all?ratio(tp,tp+fn0+ap):null,recallBounds:all&&tp+fn0+ap>0?[tp/(tp+fn0+ap),(tp+ap)/(tp+fn0+ap)]:null,cycleCoverage:finite(v.cycle_covered)&&finite(v.coverage_total)&&v.cycle_covered<=v.coverage_total?ratio(v.cycle_covered,v.coverage_total):null,evaluable:evalN,total};
    return {dsp,vibration,stats,sqc,performance};
  }
  // 9 PRIORITY_ENGINE. Applicability, feasible dependency paths and actual completion are separate.
  function dependencies(m,evaluation,state){
    const chosen=[...m.dependencies];
    for(const alternatives of m.dependencyAlternatives||[]){
      const ranked=[...alternatives].sort((a,b)=>{
        const rank=id=>{const status=evaluation.results.get(id).status,done=state.methodEvidence[id]?.revision===state.revision&&state.methodEvidence[id]?.completed!==false&&!!state.methodEvidence[id]?.text?.trim();return (done?0:10)+(['ready','conditional'].includes(status)?0:status==='unknown'?2:4);};
        return rank(a)-rank(b);
      });if(ranked.length)chosen.push(ranked[0]);
    }
    return [...new Set(chosen)];
  }
  function priorities(state,evaluation){
    const goal=state.values.goal,done=id=>state.methodEvidence[id]?.revision===state.revision&&state.methodEvidence[id]?.completed!==false&&!!state.methodEvidence[id]?.text?.trim();
    const order=[],seen=new Set(),visiting=new Set(),pathReady=new Map();
    function visit(id){if(seen.has(id))return;if(visiting.has(id))throw Error('실행 의존 순환 '+id);visiting.add(id);dependencies(M.get(id),evaluation,state).forEach(visit);visiting.delete(id);seen.add(id);order.push(id);}
    METHOD_REGISTRY.forEach(m=>visit(m.id));
    for(const id of order)pathReady.set(id,['ready','conditional'].includes(evaluation.results.get(id).status)&&dependencies(M.get(id),evaluation,state).every(dep=>pathReady.get(dep)));
    const ranks=new Map(order.map((id,i)=>[id,i]));
    return METHOD_REGISTRY.map(m=>{
      const r=evaluation.results.get(m.id),related=m.priorityRules.goals.includes(goal),ready=['ready','conditional'].includes(r.status),deps=dependencies(m,evaluation,state);
      const waiting=deps.filter(id=>!done(id)),dependencyBlocked=deps.filter(id=>!pathReady.get(id));
      let base=m.priorityRules.base;if(related&&base>1)base--;
      const priority=!pathReady.get(m.id)?'Deferred':'P'+base;
      const stage=m.gate===state.currentGate?'현재 Gate':Number(m.gate.slice(1))<Number(state.currentGate.slice(1))?'선행 Gate':'후속 Gate';
      const reason=!ready?(r.status==='na'?'현재 목적에 해당 없음':r.status==='blocked'?'필수 조건 미충족':'필수 정보 미확인'):dependencyBlocked.length?'선행 방법의 조건·정보부터 해결: '+dependencyBlocked.join(', '):`${related?'목적 직접 관련 · ':''}${stage} · 비용 ${m.priorityRules.cost} · ${waiting.length?'선행 완료 기록 필요: '+waiting.join(', '):'선행 완료 기록 충족'}`;
      return {id:m.id,priority,base,ready,pathReady:pathReady.get(m.id),related,dependencies:deps,dependencyBlocked,waiting,done:done(m.id),stale:!!state.methodEvidence[m.id]&&state.methodEvidence[m.id].revision!==state.revision,reviewOnly:state.methodEvidence[m.id]?.revision===state.revision&&state.methodEvidence[m.id]?.completed===false,reason,rank:ranks.get(m.id),stage};
    }).sort((a,b)=>(a.pathReady?0:1)-(b.pathReady?0:1)||a.base-b.base||(a.waiting.length?1:0)-(b.waiting.length?1:0)||(a.stage==='현재 Gate'?0:1)-(b.stage==='현재 Gate'?0:1)||a.rank-b.rank);
  }
  function pipeline(state,evaluation){
    const p=priorities(state,evaluation),by=new Map(p.map(x=>[x.id,x])),out=[],seen=new Set();
    function add(id){if(seen.has(id))return;seen.add(id);const x=by.get(id);if(!x.pathReady)return;x.dependencies.forEach(add);out.push(x);}
    p.filter(x=>x.pathReady).forEach(x=>add(x.id));return out;
  }
  function gaps(state,evaluation){
    const map=new Map();
    for(const m of METHOD_REGISTRY){const r=evaluation.results.get(m.id);if(r.status==='na')continue;const weight=m.priorityRules.goals.includes(state.values.goal)?4:m.priorityRules.base<=1?3:1;
      for(const [group,items] of [['required',r.unresolved],['recommended',r.recommendations]])for(const leaf of items){
        const id=leaf.rule.id;if(!C.has(id))continue;
        const k=id,old=map.get(k)||{id,methods:new Set(),required:new Set(),score:0,value:leaf.actual,status:leaf.value};
        if(!old.methods.has(m.id)){old.score+=group==='required'?weight:weight*.25;old.methods.add(m.id);}if(group==='required')old.required.add(m.id);map.set(k,old);
      }
    }
    return [...map.values()].map(x=>({...x,methods:[...x.methods],required:[...x.required]})).sort((a,b)=>b.score-a.score);
  }

  function diagnostics(values){
    const v=derive(values),a=[];const warn=t=>a.push(t);
    if([v.rows,v.normal_rows,v.abnormal_rows].every(finite)&&v.normal_rows+v.abnormal_rows!==v.rows)warn('정상+이상 행 수가 전체 행 수와 다릅니다. 다른 클래스·제외행 또는 분모 정의를 확인하세요.');
    if(v.sampling_consistent==='NO')warn('저장 fs와 dt가 일치하지 않거나 0입니다. 대역 관련 방법은 현재 입력에서 제한됩니다.');
    if(positive(v.n_min)&&positive(v.n_max)&&v.n_min>v.n_max)warn('최소 연속 샘플 수가 최대값보다 큽니다.');
    if(positive(v.n)&&positive(v.n_max)&&v.n>v.n_max)warn('대표 연속 샘플 수가 최대값보다 큽니다.');
    if(positive(v.n)&&positive(v.n_min)&&v.n<v.n_min)warn('대표 연속 샘플 수가 최소값보다 작습니다.');
    if(v.independent==='YES'&&v.autocorrelation==='YES')warn('독립성과 자기상관을 모두 충족으로 입력했습니다. 분석 단위가 같은지 확인하고 시간·블록 검증을 선택하세요.');
    if(v.spec_valid==='NO')warn('USL은 LSL보다 커야 합니다. 공정능력 계산을 보류합니다.');
    if(finite(v.cycle_covered)&&finite(v.coverage_total)&&v.cycle_covered>v.coverage_total)warn('Full Cycle 포함 고유 행이 전체 Coverage 분모보다 큽니다.');
    if(finite(v.defects)&&finite(v.opportunities)&&v.defects>v.opportunities)warn('결함 수가 정의한 총 기회 수보다 큽니다. 결함·불량품·기회 단위를 확인하세요.');
    if(positive(v.stft_n)&&positive(v.n)&&v.stft_n>v.n)warn('STFT 창이 대표 연속 기록보다 깁니다. 창을 줄이거나 더 긴 연속 기록이 필요합니다.');
    if(positive(v.stft_n)&&finite(v.overlap)&&v.overlap>=v.stft_n)warn('STFT 중첩 샘플은 창 길이보다 작아야 합니다.');
    if(positive(v.nfft)&&positive(v.n)&&v.nfft<v.n)warn('NFFT가 N보다 작습니다. Zero-padding 격자 계산을 보류합니다.');
    if(finite(v.peak1)&&finite(v.peak2)&&v.peak1<=v.peak2)warn('자유감쇠 진폭은 같은 방향 피크에서 첫 값이 뒤 값보다 커야 합니다.');
    return a;
  }
  // 11 EXPORT_IMPORT. Explicit copy/paste only; no vault or browser persistent writes.
  function exportJSON(state){return JSON.stringify(state,null,2);}
  function importJSON(text){
    if(text.length>1000000)throw Error('JSON 크기 제한 1 MB');const x=JSON.parse(text);
    if(x.schemaVersion!==1||!x.values||typeof x.values!=='object'||Array.isArray(x.values))throw Error('schemaVersion:1 및 values 객체 필요');
    if(x.kbVersion&&x.kbVersion!==KB.version&&!CONFIG.compatibleVersions?.includes(x.kbVersion))throw Error('KB 버전 불일치: '+x.kbVersion);
    const s=preset('blank');s.presetId=PRESET_REGISTRY.some(p=>p.id===x.presetId)?x.presetId:'imported';
    for(const [id,v]of Object.entries(x.values)){if(id==='__proto__'||!C.has(id))throw Error('알 수 없는 조건: '+id);if(C.get(id).inputType==='derived')throw Error('계산 조건 직접 입력 금지: '+id);s.values[id]=normalize(id,v);}
    if(x.currentGate){if(!GATE_REGISTRY.some(g=>g.id===x.currentGate))throw Error('Gate ID 오류');s.currentGate=x.currentGate;}
    s.revision=Number.isInteger(x.revision)&&x.revision>=0?x.revision:0;
    for(const [key,registry]of [['gateEvidence',new Set(GATE_REGISTRY.map(g=>g.id))],['methodEvidence',new Set(M.keys())]]){
      if(x[key]){if(typeof x[key]!=='object'||Array.isArray(x[key]))throw Error('기록 형식 오류');for(const [id,a]of Object.entries(x[key])){if(!registry.has(id)||!a||typeof a.text!=='string'||a.text.length>20000||!Number.isInteger(a.revision))throw Error('완료 기록 오류: '+id);s[key][id]={text:a.text,revision:a.revision};if(a.completed!==undefined){if(typeof a.completed!=='boolean')throw Error('완료 상태 형식 오류');s[key][id].completed=a.completed;}if(a.structured){s[key][id].structured=validateRecordPayload(KB,(key==='gateEvidence'?'gate:':'method:')+id,a.structured);if(a.completed!==(a.structured.answers.progress==='performed'))throw Error('선택한 수행 상태와 완료 플래그가 다릅니다.');}if(a.origin){if(typeof a.origin!=='string'||!['legacy_text','structured_selection'].includes(a.origin))throw Error('기록 출처 형식 오류');s[key][id].origin=a.origin;}}}
    }
    if(x.noteLinks){for(const [id,path]of Object.entries(x.noteLinks)){if(!M.has(id)||typeof path!=='string'||path.length>500)throw Error('노트 링크 오류');s.noteLinks[id]=path;}}
    if(x.guide){
      const g=x.guide,Q=KB.guideRegistry?.questions||[],T=KB.guideRegistry?.tasks||[],qid=new Set(Q.map(q=>q.id)),tid=new Set(T.map(t=>t.id));
      if(g.schemaVersion!==1||typeof g.active!=='boolean'||![...qid,'welcome','route','work','validation','decision'].includes(g.cursor)||!Array.isArray(g.reviewed)||g.reviewed.some(id=>!qid.has(id)))throw Error('안내 진행 형식 오류');
      if(!g.answers||typeof g.answers!=='object'||Array.isArray(g.answers)||!g.taskRecords||typeof g.taskRecords!=='object'||Array.isArray(g.taskRecords))throw Error('안내 답변 형식 오류');
      for(const [id,a]of Object.entries(g.answers)){const q=Q.find(q=>q.id===id);if(!q)throw Error('안내 질문 ID 오류');if(q.type==='tri'&&!['YES','NO','UNKNOWN'].includes(a)||q.type==='choices'&&!q.options.some(o=>o.value===a)||q.type==='number'&&a!=='UNKNOWN'&&!(finite(a)&&a>0))throw Error('안내 답변 오류');}
      for(const [id,r]of Object.entries(g.taskRecords))if(!tid.has(id)||!r||typeof r.text!=='string'||r.text.length>20000||!Number.isInteger(r.revision)||r.revision<0||!['done','deferred','excluded'].includes(r.outcome)||r.signature!==undefined&&typeof r.signature!=='string')throw Error('안내 결과 기록 오류');
      for(const k of ['validationText','decisionText'])if(typeof g[k]!=='string'||g[k].length>20000)throw Error('안내 검증/조치 기록 오류');
      for(const [id,r]of Object.entries(g.taskRecords))if(r.structured){validateRecordPayload(KB,'task:'+id,r.structured);if(r.structured.answers.outcome!==r.outcome)throw Error('선택형 작업 상태와 기록 상태가 다릅니다.');}
      for(const [prop,key]of [['validationRecord','validation'],['decisionRecord','decision']])if(g[prop]){if(!Number.isInteger(g[prop].revision)||g[prop].revision<0)throw Error('선택형 기록 revision 오류');validateRecordPayload(KB,key,g[prop].data);}
      s.guide=copy(g);
    }
    if(x.recordForms){if(typeof x.recordForms!=='object'||Array.isArray(x.recordForms)||Object.keys(x.recordForms).length>200)throw Error('선택형 초안 형식 오류');s.recordForms={};for(const [key,data]of Object.entries(x.recordForms))s.recordForms[key]=validateRecordPayload(KB,key,data);}
    return s;
  }
  const mdEscape=x=>String(x??'미확인').replace(/[|]/g,' / ').replace(/[\r\n]+/g,' ');
  function exportMarkdown(state){
    const e=evaluate(state),p=pipeline(state,e),g=gaps(state,e),cal=calculate(state.values),v=state.values,stamp=new Date().toISOString();
    const lines=['# '+mdEscape(v.project_name||'제조데이터 분석 계획'),'',`생성: ${stamp} · EDSS ${KB.version} · 수동 복사본`,'','## 프로젝트 개요',`- 대상: ${mdEscape(v.asset)}`,`- 목적: ${mdEscape(v.goal)} / 단위: ${mdEscape(v.unit)}`,`- 목표 지표: ${mdEscape(v.target_metric)}`,'','## 데이터 구조 및 품질',`- 전체/정상/이상 행: ${mdEscape(v.rows)} / ${mdEscape(v.normal_rows)} / ${mdEscape(v.abnormal_rows)}`,`- 독립 설비/고장 사건: ${mdEscape(v.assets)} / ${mdEscape(v.events)}`,`- 저장 fs: ${mdEscape(e.values.fs_effective)} Hz · 원 센서 fs: ${mdEscape(v.sensor_fs)}`,`- Gap: ${v.gaps} · Segment: ${v.segmented} · 라벨 신뢰: ${v.label_trusted}`,'','## 확보된 물리 정보'];
    for(const id of ['equipment_known','process_known','sensor_location','sensor_direction','units_known','raw_waveform','aggregate_known','sync','anti_alias','mass_model','stiffness','boundary'])lines.push(`- ${C.get(id).name}: ${v[id]}`);
    lines.push('','## 분석 가능성 평가','| 방법 | Gate | 판정 | 해석 상한 |','|---|---|---|---|');
    for(const m of METHOD_REGISTRY)lines.push(`| ${m.id} ${mdEscape(m.name)} | ${m.gate} | ${CONFIG.statusLabels[e.results.get(m.id).status]} | L${m.interpretationLevel.ceiling} |`);
    lines.push('','## 추천 분석 순서','선행 의존 관계를 보존한 순서. 적용 가능은 수행 완료가 아니다.');
    p.forEach((x,i)=>lines.push(`${i+1}. [${x.priority}] ${x.id} ${M.get(x.id).name} — ${x.done?'완료 기록 있음':x.waiting.length?'선행 확인: '+x.waiting.join(', '):'착수 가능'}`));
    lines.push('','## 핵심 가설','- 관측 사실 → 통계적 관계 → 물리 후보 → 원인 검증 → 개입 효과 순으로 증거를 기록.','- KAMP에서는 AI2 반복구조를 실제 Press Cycle로 확정하지 않고, 부하·운전조건을 관계 이탈의 교란 후보로 검토.','','## 추가 필요 데이터');
    g.forEach(x=>lines.push(`- ${C.get(x.id).name}: ${x.status==='NO'?'현재 미충족':'미확인/해당없음 재검토'} · 영향 ${x.methods.length}개 방법 · ${C.get(x.id).criteria}`));
    lines.push('','## 분석 제한사항','- 방법 적용성만 판단하며 CSV 자동 분석·모델 학습·고장 자동 확정·설비 제어는 수행하지 않음.','- Test 미확보 시 개발 결과로 한정. Calibration과 Test를 분리.','- 미평가를 정상 또는 FN으로 자동 치환하지 않음.','- L3 물리 후보, L4 원인 검증, L5 개입 효과는 별도 증거 필요.','','## 검증 계획','- 원본/전처리 해시·키·단위 일치 확인.','- 날짜·설비·사건·중첩 window 의존성을 반영한 분할.','- Train fit → Validation 선택 → Calibration threshold → Test 고정 평가.','- Coverage·조건부 검출률·전체 양성 확인 수율·사건 지연·조건별 오경보·블록/사건 CI 병기.',`- 현재 입력 계산: 전체 Coverage ${cal.performance.coverage??'미확인'} / 조건부 Recall ${cal.performance.recall??'미확인'} / Full Cycle Coverage ${cal.performance.cycleCoverage??'미확인'}`,'','## 엔지니어링 조치');
    KB.engineeringRoutes.forEach(r=>lines.push(`- ${r.state}: ${r.action}`));
    lines.push('','## 최종 산출물','- 품질/관측범위 감사·Baseline·방법별 결과·실패/미평가 영역·조치 및 재검증 기록.','','## 진행 체크리스트');
    GATE_REGISTRY.forEach(a=>{const ev=state.gateEvidence[a.id],done=ev?.revision===state.revision&&ev?.completed!==false&&!!ev.text.trim();lines.push(`- [${done?'x':' '}] ${a.id} ${a.name}: ${a.output}${ev?' — '+mdEscape(ev.text)+(done?'':' (입력 변경 후 재확인 필요)'):''}`);});
    return lines.join('\n');
  }
  // Registry validation is also run for user-maintained additions.
  function validate(){
    if(C.size!==CONDITION_REGISTRY.length||M.size!==METHOD_REGISTRY.length)throw Error('중복 ID');
    const sourceIDs=new Set(KB.references.map(r=>r.id)),domainIDs=new Set(DOMAIN_REGISTRY.map(d=>d.id)),gateIDs=new Set(GATE_REGISTRY.map(g=>g.id)),groupIDs=new Set(KB.groups.map(g=>g.id));
    for(const c of CONDITION_REGISTRY){if(c.domain!=='derived'&&!groupIDs.has(c.domain))throw Error('입력 그룹 ID 오류 '+c.id);for(const r of c.source)if(!sourceIDs.has(r))throw Error('조건 근거 ID 오류 '+r);}
    for(const m of METHOD_REGISTRY){if(!domainIDs.has(m.domain)||!gateIDs.has(m.gate))throw Error('분야/Gate ID 오류 '+m.id);for(const r of m.references)if(!sourceIDs.has(r))throw Error('방법 근거 ID 오류 '+r);if(!Number.isInteger(m.interpretationLevel.ceiling)||m.interpretationLevel.ceiling<0||m.interpretationLevel.ceiling>5)throw Error('해석 수준 오류 '+m.id);}
    function check(r){if(!r)return;if(['and','or'].includes(r.op))r.rules.forEach(check);else if(r.op==='not')check(r.rule);else if(r.op==='if')[r.when,r.then,r.else].forEach(check);else if(r.op==='method'){if(!M.has(r.id))throw Error('방법 ID 오류 '+r.id);}else if(['goal','const'].includes(r.op)){}else{if(!C.has(r.id))throw Error('조건 ID 오류 '+r.id);if(r.op==='is'&&C.get(r.id).inputType==='number')throw Error('숫자 조건에 tri 비교 '+r.id);}}
    METHOD_REGISTRY.forEach(m=>{[...m.requiredRules,...m.recommendedRules,m.applicability].forEach(check);[...m.dependencies,...(m.dependencyAlternatives||[]).flat()].forEach(id=>{if(!M.has(id))throw Error('선행 ID 오류 '+id);});m.alternatives.forEach(id=>{if(!M.has(id))throw Error('대안 ID 오류 '+id);});});
    GATE_REGISTRY.forEach(g=>g.checks.forEach(check));
    PRESET_REGISTRY.forEach(p=>Object.entries(p.values).forEach(([id,v])=>normalize(id,v)));
    if(KB.guideRegistry){const qids=new Set(),tids=new Set();for(const q of KB.guideRegistry.questions){if(qids.has(q.id)||q.condition&&!C.has(q.condition))throw Error('안내 질문 Registry 오류');qids.add(q.id);}for(const t of KB.guideRegistry.tasks){if(tids.has(t.id)||t.methods.some(id=>!M.has(id)))throw Error('안내 작업 Registry 오류');tids.add(t.id);}}
    if(KB.recordRegistry){const keys=[...KB.guideRegistry.tasks.map(t=>'task:'+t.id),'validation','decision','gate:G00','method:D01'];for(const key of keys){const fields=structuredRecordSchema(KB,key),ids=new Set(fields.map(f=>f.id));if(ids.size!==fields.length)throw Error('선택형 항목 ID 중복 '+key);for(const f of fields){if(!['select','multi','number'].includes(f.type)||f.when&&!ids.has(f.when.id))throw Error('선택형 항목 정의 오류');if(f.options&&new Set(f.options.map(o=>o.value)).size!==f.options.length)throw Error('선택값 중복');}}}
    priorities(preset('blank'),evaluate(preset('blank')));return true;
  }
  // 12 TEST_CASES: built-in minimal self-check, full acceptance suite accompanies report.
  function selfTest(){
    const cases=[];function test(name,fn){try{fn();cases.push({name,pass:true});}catch(e){cases.push({name,pass:false,error:e.message});}}
    const assert=(x,m)=>{if(!x)throw Error(m||'assertion failed');};
    test('Registry 고유성·참조·순환',()=>assert(validate()));
    test('빈 숫자를 0으로 처리하지 않음',()=>assert(normalize('fs','')===null));
    test('음수 입력 거부',()=>{let failed=false;try{normalize('fs',-1);}catch{failed=true;}assert(failed);});
    test('필수조건은 권장조건으로 상쇄 불가',()=>{const s=preset('rotating');s.values.fs=1;s.values.dt=1;assert(evaluate(s).results.get('S06').status==='blocked');});
    test('JSON roundtrip',()=>{const s=preset('kamp');assert(importJSON(exportJSON(s)).values.rows===20599);});
    test('0분모는 미확인',()=>{assert(calculate({tp:0,fp:0,tn:0,fn:0,abstain_pos:0,abstain_neg:0}).performance.precision===null);});
    test('단측 규격 Cp 비계산',()=>{const s=preset('quality');s.values.lsl=null;const a=calculate(s.values);assert(a.sqc.Cp===null&&a.sqc.Cpk!==null);});
    return cases;
  }
  return {KB,CONFIG,C,M,TRI,copy,finite,normalize,blankValues,preset,derive,rule,evaluate,calculate,priorities,pipeline,dependencies,gaps,diagnostics,exportJSON,importJSON,exportMarkdown,validate,selfTest};
}

// GUIDED_FLOW_REGISTRY / GUIDED_FLOW_ENGINE: one decision at a time.
function createGuidedFlow(E){
  'use strict';
  const {KB}=E;
  const GOALS={detect:'이상 상태를 찾아 점검하기',diagnose:'원인·고장 부위를 좁히기',quality:'제품 품질을 관리하기',forecast:'미래 상태를 예측하기',improve:'공정 조건을 개선하기',modal:'진동·구조 특성을 알아보기',explore:'데이터부터 이해하기'};
  const Q=KB.guideRegistry.questions;
  const T=KB.guideRegistry.tasks;
  const initial=()=>({schemaVersion:1,active:false,cursor:'welcome',answers:{},reviewed:[],taskRecords:{},validationText:'',decisionText:''});
  function ensure(s){if(!s.guide)s.guide=initial();return s.guide;}
  function start(s){s.guide=initial();s.guide.active=true;s.guide.cursor='goal';return s;}
  function applicable(s){const v=s.values;return Q.filter(q=>{
    if(!['goal','kind'].includes(q.id)&&v.data_present!=='YES')return false;
    if(q.onlyGoals&&!q.onlyGoals.includes(v.goal))return false;
    if(q.needsTime&&v.time_series!=='YES')return false;
    if(q.needsNumeric&&v.numeric!=='YES')return false;
    return true;
  });}
  function question(s){const g=ensure(s);return Q.find(q=>q.id===g.cursor)||null;}
  function readAnswer(s,q){
    const g=ensure(s);
    if(q.condition){const a=s.values[q.condition];if(q.type==='number')return typeof a==='number'?a:g.answers[q.id]==='UNKNOWN'?'UNKNOWN':null;return a==='NA'?'UNKNOWN':a??null;}
    if(Object.prototype.hasOwnProperty.call(g.answers,q.id))return g.answers[q.id];
    if(q.id==='kind')return s.values.events_log==='YES'&&s.values.numeric!=='YES'?'event':s.values.time_series==='YES'&&s.values.numeric==='YES'?'sensor':s.values.quality_data==='YES'?'quality':null;
    const a=q.condition?s.values[q.condition]:null;return a===undefined?null:a;
  }
  function externalChange(s,id){const g=ensure(s);if(!g.active)return;let q=Q.find(q=>q.condition===id);if(['data_present','time_series','numeric'].includes(id)){q=Q.find(q=>q.id==='kind');delete g.answers.kind;}if(q){const at=Q.findIndex(x=>x.id===q.id);g.reviewed=g.reviewed.filter(x=>Q.findIndex(y=>y.id===x)<at);if(q.condition){const a=readAnswer(s,q);if(a!==null)g.answers[q.id]=a;else delete g.answers[q.id];}}}
  function canAdvance(s,q){const a=readAnswer(s,q);return q.type==='number'?(a==='UNKNOWN'||(typeof a==='number'&&Number.isFinite(a)&&a>0)):q.type==='tri'?['YES','NO','UNKNOWN'].includes(a):a!==null&&a!==undefined&&a!=='';}
  function answer(s,qid,value){
    const g=ensure(s),q=Q.find(q=>q.id===qid);if(!q)throw Error('안내 질문 ID 오류');
    if(q.type==='number'&&value!=='UNKNOWN')value=E.normalize(q.condition,value);
    if(q.type==='choices'&&!q.options.some(o=>o.value===value))throw Error('허용되지 않은 답변');
    if(q.type==='tri'&&!['YES','NO','UNKNOWN'].includes(value))throw Error('YES/NO/UNKNOWN 답변 필요');
    if(q.type==='number'&&value!=='UNKNOWN'&&!(typeof value==='number'&&value>0))throw Error('0보다 큰 숫자 또는 아직 모름을 선택하세요.');
    const previous=readAnswer(s,q),patch={};
    if(q.condition)patch[q.condition]=value==='UNKNOWN'&&q.type==='number'?null:value;
    if(qid==='goal')patch.objective='YES';
    if(qid==='kind'){
      if(previous&&previous!==value&&['sensor','quality','event','table'].includes(value))Object.assign(patch,{time_series:'UNKNOWN',numeric:'UNKNOWN',events_log:'UNKNOWN',quality_data:'UNKNOWN',periodic:'UNKNOWN'});
      if(value==='sensor')Object.assign(patch,{data_present:'YES',time_series:'YES',numeric:'YES'});
      if(value==='quality')Object.assign(patch,{data_present:'YES',quality_data:'YES',numeric:'YES'});
      if(value==='event')Object.assign(patch,{data_present:'YES',time_series:'YES',events_log:'YES'});
      if(value==='table')Object.assign(patch,{data_present:'YES',time_series:'NO'});
      if(value==='none')Object.assign(patch,{data_present:'NO'});
    }
    if(qid==='fs')patch.dt=value==='UNKNOWN'?null:1/value;
    let changed=g.answers[qid]!==value;
    for(const [id,v]of Object.entries(patch)){const n=E.normalize(id,v);if(s.values[id]!==n)changed=true;s.values[id]=n;}
    g.answers[qid]=value;
    // Changed early decisions require reviewing later answers; actual outcome records are retained as stale.
    if(changed){s.revision++;const at=Q.findIndex(x=>x.id===qid);g.reviewed=g.reviewed.filter(id=>Q.findIndex(x=>x.id===id)<at);}
    return s;
  }
  function advance(s){const g=ensure(s),q=question(s);if(!q||!canAdvance(s,q))throw Error('현재 질문에 답하거나 아직 모름을 선택하세요.');
    if(q.id==='goal'&&s.values.objective!=='YES'){s.values.objective='YES';s.revision++;}
    g.answers[q.id]=readAnswer(s,q);if(!g.reviewed.includes(q.id))g.reviewed.push(q.id);
    const next=applicable(s).find(x=>!g.reviewed.includes(x.id));g.cursor=next?next.id:'route';return s;
  }
  function previous(s){const g=ensure(s),qs=applicable(s);let at=qs.findIndex(q=>q.id===g.cursor);
    if(at<0)at=qs.length;g.cursor=at>0?qs[at-1].id:'welcome';return s;
  }
  function unanswered(s){const g=ensure(s);return applicable(s).find(q=>!g.reviewed.includes(q.id))?.id||null;}
  function routes(s){const v=s.values;let selected='explore',reason='먼저 측정값·분포·관측 범위를 확인합니다.';
    if(v.goal==='quality'||v.goal==='improve'){selected='quality';reason=v.specs==='YES'?'제품 측정값을 요약하고 안정성을 확인한 뒤 규격과 비교합니다.':'제품 분포를 먼저 확인하고 규격은 별도 확보합니다. 규격 없이 공정능력을 계산하지 않습니다.';}
    else if(v.goal==='modal'){selected='modal';reason='구조 모델·가진·응답의 확보 상태를 확인해 FEM/EMA/OMA를 고릅니다. 피크 하나로 모드를 확정하지 않습니다.';}
    else if(v.goal==='forecast'){selected='forecast';reason='미래 자료가 학습에 섞이지 않게 나누고 가장 단순한 미래 예측부터 평가합니다.';}
    else if(v.time_series==='YES'&&v.numeric==='YES'&&(v.goal==='detect'||v.goal==='diagnose')){selected=v.periodic==='YES'&&v.cycle_valid!=='NO'?'cycle':'trend';reason=selected==='cycle'?'반복 구조를 활용하되, 경계 검증을 통과한 뒤 형태와 미포함 구간을 확인합니다.':v.periodic==='YES'&&v.cycle_valid==='NO'?'반복 경계 검증이 미충족으로 입력되어 Cycle 형태 경로를 제외하고 Trend·구간 분석으로 전환했습니다.':'반복 경계를 전제로 삼지 않고 시간·구간별 크기와 관계 변화를 먼저 봅니다.';}
    if(v.data_present!=='YES'){selected='acquire';reason='실제로 확인할 자료와 기록 범위를 확보하는 작업부터 시작합니다.';}
    return {selected,reason,goal:GOALS[v.goal]||'목적 확인 필요',branches:[
      {id:'trend',title:'저속 Trend·구간',desc:'수준·변동·센서 관계'},
      {id:'cycle',title:'반복 Cycle 후보',desc:'경계·시간·파형·누락 범위'},
      {id:'quality',title:'제품 품질',desc:'측정값·안정성·규격'},
      {id:'forecast',title:'미래 예측',desc:'시간 분할·단순 예측'},
      {id:'modal',title:'진동·구조',desc:'모델·가진·관측 조건'},
      {id:'explore',title:'데이터 이해',desc:'변수·단위·분포'},
      {id:'acquire',title:'자료 확보',desc:'필요 원본·로그·사양 요청'}
    ]};
  }
  function tasks(s){const v=s.values,r=routes(s);let ids=['scope','audit'];
    if(r.selected==='acquire')return ['scope','acquire'].map(id=>T.find(t=>t.id===id));
    if(v.time_series==='YES')ids.push('segment');
    if(r.selected==='quality'){if(v.quality_data!=='YES')ids.push('get_quality');ids.push('quality_baseline','stability');if(v.specs!=='YES')ids.push('get_specs');if(v.stable==='NO')ids.push('stabilize');else if(v.stable!=='YES')ids.push('stability_pending');else if(v.specs==='YES')ids.push('capability');}
    else if(r.selected==='modal')ids.push('modal_inputs','modal_select');
    else if(r.selected==='forecast')ids.push('split','forecast');
    else if(v.numeric==='YES'){
      ids.push('baseline');
      if(v.periodic==='YES'){ids.push('cycle_check');if(v.cycle_valid==='YES')ids.push('cycle_shape','partial');else if(v.cycle_valid!=='NO')ids.push('cycle_pending');}
      else if(v.periodic==='UNKNOWN'&&v.time_series==='YES')ids.push('period_check');
      if(v.multivariate==='YES')ids.push('coupling');
    }else ids.push('inventory');
    if(v.goal==='diagnose')ids.push(v.true_fault==='YES'?'fault_compare':'get_fault');
    ids.push('coverage');return [...new Set(ids)].map(id=>T.find(t=>t.id===id));
  }
  function signature(s,id){const t=T.find(t=>t.id===id);const deps=t?.conditionDeps||['goal','data_present','numeric','time_series','segmented','fs','dt','periodic','features_ready','normal_train','specs','stable','true_fault'];return JSON.stringify([...new Set([...deps,...(t?.confirmFields||[]).map(f=>f.id),'rows','normal_rows','abnormal_rows'])].map(k=>[k,s.values[k]??null]));}
  function setFact(s,id,value){const n=E.normalize(id,value);if(s.values[id]!==n){s.values[id]=n;s.revision++;}const q=Q.find(q=>q.condition===id);if(q)ensure(s).answers[q.id]=n;return s;}
  const resolved=(s,id)=>{const r=ensure(s).taskRecords[id];return !!r?.text?.trim()&&(typeof r.signature==='string'?r.signature===signature(s,id):r.revision===s.revision);};
  const done=(s,id)=>resolved(s,id)&&ensure(s).taskRecords[id].outcome==='done';
  function currentTask(s){return tasks(s).find(t=>!resolved(s,t.id))||null;}
  function record(s,id,text,outcome='done'){const task=tasks(s).find(t=>t.id===id);if(!task)throw Error('현재 경로의 작업이 아닙니다.');if(!text?.trim())throw Error('실제로 확인한 결과 또는 제외 사유를 적으세요.');
    const next=currentTask(s);if(next?.id!==id)throw Error('안내 순서에 따라 현재 작업부터 확인하세요.');
    if(!['done','deferred','excluded'].includes(outcome))throw Error('작업 결과 상태 오류');
    ensure(s).taskRecords[id]={text:text.trim(),revision:s.revision,signature:signature(s,id),outcome};return s;
  }
  function stage(s){const g=ensure(s),q=question(s);return g.cursor==='welcome'?0:q?q.stage:g.cursor==='route'?2:g.cursor==='work'?3:g.cursor==='validation'?4:5;}
  function findings(s){const v=s.values,a=[];for(const d of E.diagnostics(v))a.push({title:'입력 간 일관성 확인',why:d,next:'해당 값을 다시 확인하세요. 관련 분석만 보류하고 가능한 경로는 검토합니다.'});
    if(v.segmented!=='YES'&&v.time_series==='YES')a.push({title:'시간 단절부터 확인',why:'끊긴 시간을 이어서 RMS·FFT·Cycle을 계산하면 인위적 패턴이 생깁니다.',next:'시간 열·dt·중복·역전을 검사하고 Segment를 만드세요.'});
    if(v.raw_waveform!=='YES'&&v.time_series==='YES')a.push({title:'저장 신호 기준으로 해석',why:'원시 파형인지 확인되지 않았습니다.',next:'수준·변동·저장 패턴 분석을 진행하고 센서 집계·대역 정보를 요청하세요.'});
    if(v.periodic==='YES')a.push({title:'반복 경계는 검증 대상',why:'반복 패턴이 실제 생산 Cycle이라는 증거는 별도입니다.',next:'시간 간격·파형·설정 민감도와 PLC/램 기준을 대조하세요.'});
    if(v.test_set!=='YES')a.push({title:'현재 결과는 개발 평가',why:'별도로 보존한 독립 Test가 확인되지 않았습니다.',next:'새 날짜·설비·사건 단위 자료를 확보하고 선택·보정에 쓰지 마세요.'});
    if(v.labels!=='YES'&&['detect','diagnose'].includes(v.goal))a.push({title:'라벨이 없어도 정상 기준 탐색 가능',why:'실제 고장 검출률은 현재 확인할 수 없습니다.',next:'기준 분포·새 조건·미평가를 구분하고 점검 결과와 연결하세요.'});
    if(v.goal==='diagnose'&&v.true_fault!=='YES')a.push({title:'원인 후보 수준으로 제한',why:'실제 고장·정비 이력과의 연결이 부족합니다.',next:'관측 패턴을 부위·부품 이름으로 확정하지 말고 현장 점검을 설계하세요.'});
    return a;
  }
  function exportPlan(s){const g=ensure(s),r=routes(s),list=tasks(s),v=s.values;
    const lines=['# '+(v.project_name||'제조데이터 안내형 분석 계획'),'','## 목표',r.goal,'','## 선택된 분석 경로',r.branches.find(b=>b.id===r.selected).title,r.reason,'','## 질문과 판단 이력'];
    for(const q of applicable(s)){const a=readAnswer(s,q),opt=q.options?.find(o=>o.value===a);lines.push('- '+q.title+': '+(opt?.label||({YES:'예',NO:'아니오',UNKNOWN:'모르겠음'}[a])||String(a??'미응답'))+(g.reviewed.includes(q.id)?' (답변 확인)':' (미확인)'));}
    lines.push('','## 지금부터 할 작업');for(const t of list){lines.push('- ['+(done(s,t.id)?'x':' ')+'] '+t.title);lines.push('  - 산출물: '+t.output);const rec=g.taskRecords[t.id];if(rec)lines.push('  - 기록: '+rec.text.replace(/[\r\n]+/g,' ')+(resolved(s,t.id)?' · '+({done:'수행·결과 확인',deferred:'수행 보류',excluded:'경로 제외'}[rec.outcome]):' (입력 변경 후 재확인 필요)'));}
    const activeIds=new Set(list.map(t=>t.id));const prior=Object.entries(g.taskRecords).filter(([id])=>!activeIds.has(id));if(prior.length){lines.push('','## 이전 경로에서 남긴 검토 기록');for(const [id,rec]of prior)lines.push('- '+id+': '+rec.text.replace(/[\r\n]+/g,' ')+' · 현재 경로 제외/변경 이력');}
    lines.push('','## 추가 정보와 해석 한계');for(const f of findings(s))lines.push('- '+f.title+': '+f.why+' 다음: '+f.next);
    lines.push('','## 검증 계획','- 날짜·설비·사건·중첩 window의 의존성을 반영해 분할.','- Train 모델 → Validation 선택 → Calibration 임계값 → Test 최종 확인.','- 미평가를 정상/FN으로 치환하지 않고 Coverage·조건부 검출률·경보 지연을 함께 보고.','- 실제 수행 결과의 위치·수치·한계를 아래 기록으로 남김.',g.validationText||'(검증 결과 미기록)','','## 점검·개선 의사결정',g.decisionText||'(조치 계획 미기록)','', '이 노트는 입력과 사용자의 검토 기록으로 만든 계획이다. 실제 CSV 분석·고장 원인·개입 효과의 자동 검증을 뜻하지 않는다.');return lines.join('\n');
  }
  return {initial,ensure,start,applicable,question,readAnswer,externalChange,canAdvance,answer,advance,previous,unanswered,routes,tasks,done,resolved,signature,setFact,currentTask,record,stage,findings,exportPlan,GOALS};
}

// STRUCTURED_RECORD_REGISTRY / ENGINE. Choice data is retained separately from generated prose.
function structuredRecordSchema(KB,key){
  const r=KB.recordRegistry;if(!r)throw Error('선택형 기록 Registry가 없습니다.');
  if(key.startsWith('task:')){const id=key.slice(5);if(!Object.hasOwn(r.taskFields,id))throw Error('기록 작업 ID 오류');return [...r.common.map(f=>f.id==='reasons'?{...f,options:f.options.filter(o=>(r.taskReasonIds[id]||[]).includes(o.value))}:f),...r.taskFields[id]];}
  if(key==='validation')return r.validationFields;
  if(key==='decision')return r.decisionFields;
  if(key.startsWith('method:')&&!KB.methods.some(m=>m.id===key.slice(7))||key.startsWith('gate:')&&!KB.gates.some(g=>g.id===key.slice(5)))throw Error('기록 대상 ID 오류');
  if(key.startsWith('method:')||key.startsWith('gate:'))return r.expertFields;
  throw Error('알 수 없는 기록 화면: '+key);
}
function validateRecordPayload(KB,key,data){
  const fields=structuredRecordSchema(KB,key),map=new Map(fields.map(f=>[f.id,f]));
  if(!data||data.schemaVersion!==1||data.key!==key||!data.answers||typeof data.answers!=='object'||Array.isArray(data.answers))throw Error('선택형 기록 형식 오류');
  if(Object.keys(data).some(k=>!['schemaVersion','key','answers','note','manualMode'].includes(k)))throw Error('선택형 기록에 알 수 없는 항목이 있습니다.');
  if(Object.keys(data.answers).length>KB.recordRegistry.limits.maxFormFields)throw Error('기록 항목 수 초과');
  const out={schemaVersion:1,key,answers:{},note:data.note??'',manualMode:data.manualMode??false};if(typeof out.manualMode!=='boolean')throw Error('직접 기록 모드 형식 오류');
  if(typeof out.note!=='string'||out.note.length>KB.recordRegistry.limits.maxNote)throw Error('선택 메모 길이·형식 오류');
  for(const [id,raw]of Object.entries(data.answers)){
    const f=map.get(id);if(!f)throw Error('알 수 없는 선택 항목: '+id);
    if(raw===null||raw===''){out.answers[id]=null;continue;}
    if(f.type==='number'){
      if(!['number','string'].includes(typeof raw))throw Error(f.label+': 숫자 형식이 필요합니다.');
      if(typeof raw==='string'&&!raw.trim()){out.answers[id]=null;continue;}
      const n=typeof raw==='number'?raw:Number(raw);
      if(!Number.isFinite(n)||f.integer&&!Number.isInteger(n)||f.min!==undefined&&n<f.min||f.max!==undefined&&n>f.max||f.minExclusive!==undefined&&n<=f.minExclusive)throw Error(f.label+': 숫자 범위·정수 여부를 확인하세요.');
      out.answers[id]=n;
    }else if(f.type==='multi'){
      if(!Array.isArray(raw)||raw.some(v=>typeof v!=='string'||!f.options.some(o=>o.value===v))||new Set(raw).size!==raw.length)throw Error(f.label+': 선택값 오류');
      if((f.exclusive||[]).some(v=>raw.includes(v))&&raw.length>1)throw Error(f.label+': “없음/미확인”과 다른 항목을 함께 고를 수 없습니다.');
      out.answers[id]=[...raw];
    }else{
      if(typeof raw!=='string'||!f.options.some(o=>o.value===raw))throw Error(f.label+': 허용되지 않은 선택값');out.answers[id]=raw;
    }
  }
  return out;
}
function createStructuredRecords(E,G){
  const {KB}=E,finite=n=>typeof n==='number'&&Number.isFinite(n),has=x=>Array.isArray(x)?x.length>0:x!==null&&x!==undefined&&x!=='';
  const OUTCOME={done:'수행·결과 확인',deferred:'수행 보류',excluded:'과제에서 제외'};
  function empty(key){structuredRecordSchema(KB,key);return {schemaVersion:1,key,answers:{},note:'',manualMode:false};}
  function draft(s,key){s.recordForms??={};if(!s.recordForms[key])s.recordForms[key]=empty(key);return s.recordForms[key];}
  function visible(f,data){return !f.when||f.when.in.includes(data.answers[f.when.id]);}
  function set(s,key,id,value){const next=E.copy(draft(s,key));next.answers[id]=value;const valid=validateRecordPayload(KB,key,next);s.recordForms[key]=valid;return valid;}
  function toggle(s,key,id,value,on){const f=structuredRecordSchema(KB,key).find(f=>f.id===id);if(!f||f.type!=='multi')throw Error('복수 선택 항목 오류');let a=[...(draft(s,key).answers[id]||[])].filter(x=>x!==value);if(on){if((f.exclusive||[]).includes(value))a=[value];else{a=a.filter(x=>!(f.exclusive||[]).includes(x));a.push(value);}}return set(s,key,id,a);}
  function textFor(f,value){if(!has(value))return '미선택';if(f.type==='number')return value+(f.unit?' '+f.unit:'');return (Array.isArray(value)?value:[value]).map(v=>f.options.find(o=>o.value===v)?.label||v).join(' / ');}
  function summarize(s,key,data){
    const d=validateRecordPayload(KB,key,data),a=d.answers,fields=structuredRecordSchema(KB,key),errors=[],warnings=[],patch={},computed={};
    for(const f of fields)if(visible(f,d)&&f.required&&!has(a[f.id]))errors.push(f.label+' 선택 필요');
    const taskId=key.startsWith('task:')?key.slice(5):null;
    if(a.population==='positive'&&s.values.label_trusted!=='YES')warnings.push('입력된 양성 라벨의 실제 고장 의미는 별도 확인해야 합니다. 이 비율을 일반적인 고장 검출 성능으로 확대하지 않습니다.');
    const done=taskId?a.outcome==='done':key==='validation'?a.assessment==='performed':key==='decision'?false:a.progress==='performed';
    const planning=new Set(KB.recordRegistry.planningTaskIds||[]);
    if(done&&['none','unknown'].includes(a.evidence))errors.push('실제 수행·결과 확인에는 확인한 근거가 필요합니다. 근거가 없으면 보류를 선택하세요.');
    if(taskId&&done&&a.evidence==='plan'&&!planning.has(taskId))errors.push('계획만 검토했다면 분석 수행 완료 대신 보류로 기록하세요.');
    if(taskId&&done){
      const specific=KB.recordRegistry.taskFields[taskId].filter(f=>f.required&&f.type!=='number');
      if(specific.length&&specific.every(f=>{const x=a[f.id];return !has(x)||x==='unknown'||Array.isArray(x)&&x.every(v=>v==='unknown');}))errors.push('세부 결과가 모두 미확인입니다. 확인한 결과를 선택하거나 보류로 기록하세요.');
      if(taskId==='scope'){
        if(!s.values.unit)errors.push('판정 단위를 선택하거나 보류로 기록하세요.');
        if(Array.isArray(a.metrics))patch.target_metric=a.metrics.map(x=>fields.find(f=>f.id==='metrics').options.find(o=>o.value===x)?.label).join(' / ');
      }
      if(taskId==='audit'){if(['none','found'].includes(a.missing))patch.missing_checked='YES';else if(a.missing==='not_checked')patch.missing_checked='NO';else patch.missing_checked='UNKNOWN';}
      if(taskId==='segment'){
        if(['split','continuous'].includes(a.split)&&a.window_edge==='cross')errors.push('구간을 나누었다는 결과와 경계를 넘는 창 계산이 충돌합니다.');
        patch.segmented=['not_split','no_time'].includes(a.split)||a.window_edge==='cross'?'NO':['split','continuous'].includes(a.split)&&!['unknown',undefined].includes(a.gap_rule)&&['mask','short'].includes(a.window_edge)?'YES':'UNKNOWN';
        if(a.window_edge==='short')warnings.push('짧은 창의 RMS·특징은 고정 창과 다른 분포가 될 수 있습니다. 따로 평가하세요.');
      }
      if(taskId==='baseline'){
        if(['rms','ac_rms'].includes(a.signal_basis)&&s.values.time_series==='YES'&&s.values.segmented==='NO')errors.push('구간 경계 처리가 미충족입니다. RMS 수행 완료 전에 처리하거나 이 작업을 보류하세요.');
        patch.features_ready=a.feature_review==='reviewed'?'YES':['issues','not_checked'].includes(a.feature_review)?'NO':'UNKNOWN';
        if(a.reference==='normal_all')warnings.push('전체 정상 기준의 개발 집계입니다. 독립 Test 오경보율로 보고하지 않습니다.');
        if(a.reference==='mixed')warnings.push('기준에 이상·평가 자료가 섞였습니다. 자료 분할과 기준 보정을 다시 검토하세요.');
      }
      if(taskId==='period_check')patch.periodic=a.period_result==='candidate'?'YES':a.period_result==='absent'?'NO':'UNKNOWN';
      if(taskId==='cycle_check'){
        if(a.boundary==='stable'&&['single','each_selected'].includes(a.sensitivity))errors.push('고정 구간의 경계 안정성 주장과 선택 표본/단일 설정 비교가 충돌합니다.');
        if(a.boundary==='stable'&&a.sensitivity==='canonical'&&a.canonical_total===0)errors.push('고정 비교 후보가 0개이므로 매칭 안정성을 판정할 수 없습니다.');
        patch.cycle_valid=a.boundary==='unstable'?'NO':a.boundary==='stable'&&a.sensitivity==='canonical'?'YES':'UNKNOWN';
        if(!['plc','position'].includes(a.external))warnings.push('실제 Press Stroke 확정 근거가 없습니다. 신호 반복 후보의 검증으로 한정합니다.');
      }
      if(taskId==='stability'){
        if(a.stability_result==='stable'&&['mixed','not_defined'].includes(a.phase1))errors.push('동일 조건의 안정성 주장과 혼합·미정 기준이 충돌합니다.');
        patch.stable=a.stability_result==='unstable'?'NO':a.stability_result==='stable'&&a.phase1==='phase1'&&['addressed','none_found'].includes(a.dependence)?'YES':'UNKNOWN';
      }
      if(taskId==='coverage')patch.abstain_policy=['separate','none'].includes(a.unscored)?'YES':['as_fn','as_normal','dropped'].includes(a.unscored)?'NO':'UNKNOWN';
      if(taskId==='capability'&&a.capability_result==='capability'&&(a.assumptions!=='confirmed'||!['one','two'].includes(a.spec_review)||s.values.stable!=='YES'))errors.push('안정성·실제 규격·능력 전제를 확인하기 전에는 능력지수 해석을 보류하세요.');
      if(taskId==='coupling'&&a.support==='extrapolate')warnings.push('지원영역 밖 외삽이 포함됩니다. 범위 안 관계 이탈과 분리해 보고하세요.');
      if(taskId==='forecast'&&a.future==='future_used'){warnings.push('미래 정보가 일부 포함되어 온라인 예측 성능으로 볼 수 없습니다.');patch.temporal_split='NO';patch.leakage_checked='NO';}
      if(taskId==='quality_baseline'){patch.ms_quality=a.msa==='confirmed'?'YES':a.msa==='issues'?'NO':'UNKNOWN';patch.quality_data=a.quality_link==='linked'?'YES':a.quality_link==='none'?'NO':'UNKNOWN';}
      if(taskId==='modal_inputs'){if(a.modal_data?.includes('force'))patch.force_measured='YES';else if(a.modal_data?.includes('none'))patch.force_measured='NO';}
      if(taskId==='cycle_shape'&&a.template_source==='all')warnings.push('Template에 평가 자료가 포함되어 누수·기준 편향을 재검토해야 합니다.');
      if(taskId==='partial'&&['normal','fn'].includes(a.remaining))warnings.push('Full Cycle 밖을 자동 정상/FN으로 간주한 결과는 별도 분모·범위 검토가 필요합니다.');
    }
    function number(id){return fields.some(f=>f.id===id&&visible(f,d))&&finite(a[id])?a[id]:null;}
    const total=number('total'),ev=number('evaluated'),det=number('detected'),miss=number('missed'),un=number('unscored_count');
    for(const [n,label]of [[ev,'판정 가능'],[det,'검출'],[miss,'미검출'],[un,'미평가']])if(total!==null&&n!==null&&n>total)errors.push(label+' 수가 전체 대상 수보다 큽니다.');
    if(ev!==null&&det!==null&&det>ev)errors.push('검출 수가 판정 가능 수보다 큽니다.');
    if(ev!==null&&det!==null&&miss!==null&&det+miss>ev)errors.push('검출+미검출 수가 판정 가능 수보다 큽니다.');
    if(total!==null&&ev!==null&&un!==null&&ev+un!==total)errors.push('판정 가능+미평가 수가 전체 대상 수와 다릅니다.');
    if(a.population==='positive'&&ev!==null&&det!==null&&miss!==null&&det+miss!==ev)errors.push('양성 대상 평가에서는 검출+미검출 수가 판정 가능 수와 같아야 합니다.');
    if(total!==null&&total>0&&ev!==null)computed.coverage=ev/total;
    if(a.population==='positive'&&det!==null&&miss!==null&&det+miss>0)computed.positiveDetection=det/(det+miss);
    if(a.population==='positive'&&total!==null&&total>0&&det!==null)computed.confirmedYield=det/total;
    for(const [nId,dId,name]of [['cycle_rows','total_rows','cycleCoverage'],['canonical_matched','canonical_total','canonicalMatch']]){
      const n=number(nId),den=number(dId);if(n!==null&&den!==null&&n>den)errors.push('포함·매칭 수가 해당 전체 분모보다 큽니다.');if(n!==null&&den!==null&&den>0)computed[name]=n/den;
    }
    if(taskId&&['baseline','coverage'].includes(taskId)&&[total,ev,det,miss,un].some(x=>x!==null)&&!has(a.population))errors.push('수치의 대상이 양성만인지 전체 혼합인지 선택하세요.');
    if(key==='validation'){
      const goodSplit=['event','date','asset'].includes(a.split_unit),fixed=['calibration','train'].includes(a.threshold),unscored=['separate','none'].includes(a.unscored);
      const independent=['heldout','new'].includes(a.test_source)&&a.fit_scope==='train'&&fixed&&goodSplit;
      patch.test_set=independent?'YES':['development','none'].includes(a.test_source)||a.threshold==='test_tuned'||a.fit_scope==='all'?'NO':'UNKNOWN';
      patch.threshold_fixed=fixed?'YES':['test_tuned','not_fixed'].includes(a.threshold)?'NO':'UNKNOWN';
      patch.label_trusted=a.label_trust==='verified'?'YES':a.label_trust==='none'?'NO':'UNKNOWN';
      patch.abstain_policy=unscored?'YES':['as_normal','as_fn','dropped'].includes(a.unscored)?'NO':'UNKNOWN';
      patch.leakage_checked=a.fit_scope==='all'||a.threshold==='test_tuned'||a.split_unit==='row'&&s.values.time_series==='YES'?'NO':goodSplit&&a.fit_scope==='train'&&fixed&&a.checks?.includes('leakage_audit')?'YES':'UNKNOWN';
      if(a.assessment==='performed'&&a.evidence==='plan')errors.push('평가 계획만으로 실제 평가 수행을 기록할 수 없습니다.');
      if(a.assessment==='performed'&&a.test_source==='none')errors.push('평가 자료가 없으면 실제 평가 수행 대신 개발 정리 또는 평가 보류를 선택하세요.');
      if(a.split_unit==='segment')warnings.push('Segment 분할은 같은 사건·날짜의 의존성을 자동 제거하지 않습니다. 독립 사건 평가와 구분하세요.');
      if(a.threshold==='test_tuned')warnings.push('Test 결과로 임계값을 바꿨으므로 같은 Test는 독립 최종 평가가 아닙니다.');
      if(a.split_unit==='row'&&s.values.time_series==='YES')warnings.push('시계열 행 무작위 분할은 같은 사건·중첩 창의 누수 위험이 있습니다.');
      if(!unscored)warnings.push('미평가의 별도 처리 정책을 먼저 정리하세요. 자동 정상/FN 대입은 하지 않습니다.');
      warnings.push(independent?'독립 평가 설계 조건을 선택했습니다. 실제 독립성·수행·라벨 적합성은 근거 자료로 별도 검증해야 합니다.':'현재는 개발 평가·제약 평가 또는 평가 보류 범위로 정리합니다.');
    }
    if(key==='decision')warnings.push(s.values.cause_validated==='YES'?'원인 검증의 실제 근거·조건 범위를 확인하고 조치를 계획하세요.':'원인·개입 효과가 검증되지 않았습니다. 선택한 대상은 점검 후보·계획이며 확정 고장 원인이 아닙니다.');
    const lines=[];if(taskId)lines.push(OUTCOME[a.outcome]||'작업 상태 미선택');
    for(const f of fields)if(visible(f,d)&&has(a[f.id]))lines.push(f.label+' '+textFor(f,a[f.id]));
    const metricNames={coverage:'전체 판정 Coverage',positiveDetection:'판정 가능 양성의 검출 비율',confirmedYield:'전체 양성 검출 확인 수율',cycleCoverage:'Full Cycle 고유 행 Coverage',canonicalMatch:'고정 후보 매칭률'};
    for(const [id,value]of Object.entries(computed))lines.push(metricNames[id]+': '+(value*100).toFixed(2)+'%');
    if(d.note.trim())lines.push('선택 메모: '+d.note.trim());
    for(const w of warnings)lines.push('해석 제한: '+w);
    lines.push('입력한 선택·수치는 사용자 확인 기록이며 원본·고장·개입 효과를 자동 검증하지 않습니다.');
    return {data:d,errors:[...new Set(errors)],warnings:[...new Set(warnings)],patch,computed,text:lines.join('\n'),valid:errors.length===0};
  }
  function applyPatch(s,patch){for(const [id,value]of Object.entries(patch))G.setFact(s,id,value);}
  function commitTask(s,id,manual=''){
    const key='task:'+id,p=summarize(s,key,draft(s,key));
    if(draft(s,key).manualMode&&manual.trim()&&!Object.values(draft(s,key).answers).some(has)){
      const next=E.copy(s);G.record(next,id,manual,'done');next.guide.taskRecords[id].origin='legacy_text';return next;
    }
    if(!p.valid){if(draft(s,key).manualMode&&manual.trim()){
      // Explicit legacy text remains an optional escape hatch, never the default form path.
      const next=E.copy(s);G.record(next,id,manual,draft(s,key).answers.outcome||'done');next.guide.taskRecords[id].origin='legacy_text';return next;
    }throw Error(p.errors.join(' / '));}
    const next=E.copy(s);G.record(next,id,p.text,p.data.answers.outcome);applyPatch(next,p.patch);
    const rec=next.guide.taskRecords[id];rec.revision=next.revision;rec.signature=G.signature(next,id);rec.structured=p.data;rec.origin='structured_selection';return next;
  }
  function commitValidation(s,manual=''){
    const p=summarize(s,'validation',draft(s,'validation'));
    if(!p.valid){if(draft(s,'validation').manualMode&&manual.trim()){const next=E.copy(s);G.ensure(next).validationText=manual.trim();return next;}throw Error(p.errors.join(' / '));}
    const next=E.copy(s);applyPatch(next,p.patch);G.ensure(next).validationText=p.text;next.guide.validationRecord={data:p.data,origin:'structured_selection',revision:next.revision};return next;
  }
  function commitDecision(s,manual=''){
    const p=summarize(s,'decision',draft(s,'decision'));
    if(!p.valid){if(draft(s,'decision').manualMode&&manual.trim()){const next=E.copy(s);G.ensure(next).decisionText=manual.trim();return next;}throw Error(p.errors.join(' / '));}
    const next=E.copy(s);next.guide.decisionText=p.text;next.guide.decisionRecord={data:p.data,origin:'structured_selection',revision:next.revision};return next;
  }
  function expertRecord(s,key,manual=''){
    const p=summarize(s,key,draft(s,key));
    if(!p.valid){if(draft(s,key).manualMode&&manual.trim())return {text:manual.trim(),revision:s.revision,origin:'legacy_text'};throw Error(p.errors.join(' / '));}
    return {text:p.text,revision:s.revision,completed:p.data.answers.progress==='performed',structured:p.data,origin:'structured_selection'};
  }
  function useKampReference(s,key){
    if(s.presetId!=='kamp')throw Error('현재 KAMP Preset에서만 감사 참고값을 불러올 수 있습니다.');
    if(key==='task:baseline'){const d=empty(key);Object.assign(d.answers,{outcome:'done',evidence:'kamp_audit',signal_basis:'rms',reference:'normal_all',finding:'outside',feature_review:'reviewed',window_n:10,population:'positive',total:600,evaluated:428,detected:235,missed:193,unscored_count:172});s.recordForms??={};s.recordForms[key]=validateRecordPayload(KB,key,d);return;}
    if(key==='task:partial'){const d=empty(key);Object.assign(d.answers,{outcome:'done',evidence:'kamp_audit',row_union:'union',remaining:'separate_abstain',cycle_rows:126,total_rows:600});s.recordForms??={};s.recordForms[key]=validateRecordPayload(KB,key,d);return;}
    throw Error('해당 작업에는 자동 적용할 KAMP 수치 묶음이 없습니다.');
  }
  return {empty,draft,visible,set,toggle,textFor,summarize,commitTask,commitValidation,commitDecision,expertRecord,useKampReference};
}

// 10 RENDER_ENGINE. Scoped DOM/SVG/CSS; Dataview is the only Obsidian plugin dependency.
function mountEDSS(E,host,appContext){
  'use strict';
  const {KB,CONFIG,C,M}=E;
  const G=createGuidedFlow(E),S=createStructuredRecords(E,G);let recordErrors={},guideDraft='',guideDraftTask=null,guideOutcome='done',guideErrors={};
  const doc=host.ownerDocument, instance='edss-'+Math.random().toString(36).slice(2,10);
  const root=doc.createElement('div');root.id=instance;root.className='edss-widget';host.replaceChildren(root);
  // These controls belong to the widget, not Obsidian Markdown task editing. Keep native defaults.
  root.addEventListener('click',event=>event.stopPropagation());
  root.addEventListener('change',event=>event.stopPropagation());
  root.addEventListener('keydown',event=>{if(event.target?.type==='checkbox')event.stopPropagation();});
  let state=E.preset(CONFIG.defaultPreset),filters={q:'',status:'all',domain:'all',priority:'all',sort:'priority',page:0,scope:'all',gate:'all',purpose:'all',kamp:'all',relevance:'all'},selected=null,errors={};
  const node=(tag,text,cls,parent)=>{const e=doc.createElement(tag);if(text!==undefined&&text!==null)e.textContent=text;if(cls)e.className=cls;if(parent)parent.append(e);return e;};
  const button=(parent,text,fn,cls='')=>{const b=node('button',text,cls,parent);b.type='button';b.addEventListener('click',fn);return b;};
  const small=(p,t)=>node('div',t,'edss-small',p);
  const fmt=(x,d=3)=>typeof x==='number'&&Number.isFinite(x)?x.toLocaleString('ko-KR',{maximumFractionDigits:d}):'—';
  const pct=x=>typeof x==='number'&&Number.isFinite(x)?(100*x).toFixed(1)+'%':'—';
  const statusText=s=>CONFIG.statusLabels[s]||s;
  const triText={YES:'충족',NO:'미충족',UNKNOWN:'미확인',NA:'해당 없음'};
  const style=node('style');style.textContent=String.raw`
.EDSS{--ed-bg:var(--background-primary,#fff);--ed-secondary:var(--background-secondary,#f5f5f5);--ed-fg:var(--text-normal,#202124);--ed-muted:var(--text-muted,#6b7280);--ed-line:var(--background-modifier-border,#d5d8dc);--ed-green:#37825d;--ed-amber:#b88724;--ed-gray:#858b95;--ed-red:#b95757;color:var(--ed-fg);font-family:var(--font-interface,system-ui,sans-serif);font-size:14px;line-height:1.6;max-width:1500px;margin:auto;contain:style;overflow-anchor:none;}
.EDSS *{box-sizing:border-box}.EDSS h2,.EDSS h3,.EDSS h4{margin:0!important;padding:0!important;font-family:inherit;line-height:1.5}.EDSS h2{font-size:24px;letter-spacing:-.04em}.EDSS h3{font-size:16px}.EDSS h4{font-size:14px}.EDSS p{margin:8px 0}.EDSS .edss-eyebrow{font-size:10px;letter-spacing:.18em;color:var(--ed-muted);font-weight:700}.EDSS .edss-top{padding:20px 0 16px;border-bottom:2px solid var(--ed-fg)}.EDSS .edss-flex{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.EDSS .edss-between{justify-content:space-between}.EDSS .edss-small{font-size:11px;color:var(--ed-muted);line-height:1.6;overflow-wrap:anywhere}.EDSS .edss-panel{padding:16px;border:1px solid var(--ed-line);border-radius:9px;background:var(--ed-bg);margin:12px 0}.EDSS .edss-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.EDSS .edss-grid-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.EDSS .edss-metrics{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;margin:16px 0}.EDSS .edss-metric{padding:12px;border:1px solid var(--ed-line);border-radius:8px}.EDSS .edss-number{font-size:25px;font-weight:650;letter-spacing:-.04em;line-height:1.4}.EDSS .edss-badge{display:inline-block;white-space:nowrap;padding:2px 7px;border:1px solid currentColor;border-radius:5px;font-size:10px;line-height:1.6}.EDSS .edss-ready{color:var(--ed-green)}.EDSS .edss-conditional{color:var(--ed-amber)}.EDSS .edss-unknown,.EDSS .edss-na{color:var(--ed-gray)}.EDSS .edss-blocked{color:var(--ed-red)}.EDSS button{font-family:inherit;cursor:pointer;border:1px solid var(--ed-line);border-radius:5px;padding:5px 10px;height:auto;white-space:normal;background:var(--ed-secondary);color:var(--ed-fg);box-shadow:none;line-height:1.5;font-size:12px}.EDSS button:hover{border-color:var(--ed-muted)}.EDSS button.edss-active{background:var(--ed-fg);color:var(--ed-bg)}.EDSS button:focus-visible,.EDSS input:focus-visible,.EDSS select:focus-visible,.EDSS textarea:focus-visible{outline:2px solid var(--ed-muted);outline-offset:2px}.EDSS input,.EDSS select,.EDSS textarea{font-family:inherit;color:var(--ed-fg);background:var(--ed-bg);border:1px solid var(--ed-line);border-radius:5px;max-width:100%;padding:6px 8px;font-size:12px;height:auto;box-shadow:none}.EDSS input[type=number]{width:130px}.EDSS input[type=text]{width:100%}.EDSS textarea{width:100%;min-height:80px;resize:vertical}.EDSS .edss-inputrow{display:grid;grid-template-columns:minmax(160px,1fr) minmax(130px,180px);gap:16px;align-items:start;padding:10px 0;border-bottom:1px solid var(--ed-line)}.EDSS .edss-inputrow:last-child{border:0}.EDSS label{font-size:12px;font-weight:550}.EDSS summary{cursor:pointer;list-style-position:inside;font-size:13px;font-weight:600}.EDSS details.edss-panel{padding:12px 16px}.EDSS details[open]>summary{margin-bottom:10px}.EDSS .edss-inputs{max-height:600px;overflow:auto;padding-right:8px}.EDSS .edss-gates{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin-top:12px}.EDSS .edss-gate{padding:9px;text-align:left;min-height:62px;font-size:11px;border-radius:5px;display:block;width:100%}.EDSS .edss-gate strong{display:block}.EDSS .edss-current{border:2px solid var(--ed-fg)!important}.EDSS .edss-bar{height:7px;background:var(--ed-secondary);border-radius:5px;display:flex;overflow:hidden;margin:6px 0}.EDSS .edss-bar span{display:block;height:100%;min-width:0}.EDSS .edss-tablewrap{overflow:auto;max-height:630px;margin-top:12px;border:1px solid var(--ed-line);border-radius:6px}.EDSS table{width:100%;border-collapse:collapse;margin:0!important;font-size:12px;table-layout:auto;line-height:1.5}.EDSS th{background:var(--ed-secondary);position:sticky;top:0;z-index:1;white-space:nowrap}.EDSS th,.EDSS td{padding:10px!important;border:0!important;border-bottom:1px solid var(--ed-line)!important;text-align:left;vertical-align:top}.EDSS td.edss-method{min-width:210px;max-width:420px}.EDSS td.edss-method button{background:none;padding:0;border:0;text-align:left;font-weight:600;font-size:12px}.EDSS tr.edss-selected{background:var(--ed-secondary)}.EDSS .edss-count{font-size:10px;color:var(--ed-muted)}.EDSS .edss-list{padding:0;margin:10px 0;list-style:none}.EDSS .edss-list li{padding:8px 0;border-bottom:1px solid var(--ed-line);font-size:12px;overflow-wrap:anywhere}.EDSS .edss-list li:last-child{border:0}.EDSS .edss-list a{color:inherit}.EDSS .edss-detail{border-left:3px solid var(--ed-fg)}.EDSS .edss-detail .edss-grid-2{gap:24px}.EDSS .edss-rule{padding:6px 8px;border-left:2px solid currentColor;margin:6px 0;font-size:12px;overflow-wrap:anywhere}.EDSS .edss-value{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}.EDSS .edss-flash{min-height:22px;font-size:12px;padding-top:6px}.EDSS .edss-banner{padding:10px 12px;background:var(--ed-secondary);border-radius:5px;margin:10px 0;font-size:12px;overflow-wrap:anywhere}.EDSS .edss-chips{display:flex;gap:5px;flex-wrap:wrap}.EDSS svg{display:block;width:100%;height:auto;max-height:100px}.EDSS .edss-sr{position:absolute;width:1px;height:1px;padding:0;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}.EDSS a{overflow-wrap:anywhere}.EDSS .edss-footer{padding:16px 0;border-top:1px solid var(--ed-line);font-size:11px;color:var(--ed-muted)}.EDSS .edss-textarea-code{font-family:var(--font-monospace,monospace);font-size:11px;min-height:160px}.EDSS .edss-error{color:var(--ed-red);font-size:11px;overflow-wrap:anywhere}.EDSS .edss-empty{padding:24px;text-align:center;color:var(--ed-muted)}
@media(max-width:800px){.EDSS .edss-grid,.EDSS .edss-grid-2{grid-template-columns:1fr}.EDSS .edss-metrics{grid-template-columns:repeat(3,minmax(0,1fr))}.EDSS .edss-gates{grid-template-columns:repeat(3,minmax(0,1fr))}.EDSS h2{font-size:21px}.EDSS .edss-inputrow{grid-template-columns:minmax(120px,1fr) minmax(100px,130px);gap:10px}.EDSS input[type=number]{width:100%}}
.EDSS .edss-guide{border:1.5px solid var(--ed-fg);padding:22px}.EDSS .edss-guide-title{font-size:21px;margin:18px 0 8px!important}.EDSS .edss-guide-choices{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:14px 0}.EDSS button.edss-guide-choice{display:block;text-align:left;min-height:86px;padding:15px;background:var(--ed-bg);border-radius:7px}.EDSS button.edss-guide-choice strong{display:block;font-size:14px;margin-bottom:5px}.EDSS button.edss-guide-choice-selected,.EDSS button.edss-guide-choice-primary{border:2px solid var(--ed-fg);background:var(--ed-secondary)}.EDSS .edss-guide-map{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px;margin:16px 0 20px}.EDSS .edss-guide-step{display:flex;align-items:center;text-align:left;gap:8px;padding:8px;border:1px solid var(--ed-line);border-radius:5px;min-height:40px}.EDSS .edss-guide-step b{font-size:13px}.EDSS button.edss-guide-step:disabled{opacity:.5;cursor:default}.EDSS .edss-guide-current{border:2px solid var(--ed-fg);background:var(--ed-secondary)}.EDSS .edss-guide-past{color:var(--ed-muted)}.EDSS .edss-guide-explain{border-left:3px solid var(--ed-fg);padding:10px 13px;margin:15px 0;background:var(--ed-secondary);font-size:13px}.EDSS .edss-guide-explain strong{font-size:13px}.EDSS .edss-guide-actions{padding-left:24px;margin:18px 0}.EDSS .edss-guide-actions li{padding:6px 0;font-size:14px;line-height:1.7}.EDSS .edss-guide-more{border-top:1px solid var(--ed-line);padding:12px 0;margin:10px 0}.EDSS .edss-guide-work-progress{display:flex;gap:5px;flex-wrap:wrap;margin:10px 0}.EDSS .edss-guide-work-item{border:1px solid var(--ed-line);padding:4px 7px;border-radius:5px;font-size:10px;color:var(--ed-muted)}.EDSS .edss-guide-work-current{border:2px solid var(--ed-fg);color:var(--ed-fg)}.EDSS .edss-guide-history{padding:10px 0;border-bottom:1px solid var(--ed-line);font-size:12px}.EDSS .edss-guide svg.edss-guide-svg{max-height:none;margin:14px 0}.EDSS .edss-guide textarea{min-height:110px;margin:12px 0}.EDSS .edss-guide .edss-eyebrow{overflow-wrap:anywhere}.EDSS [hidden]{display:none!important}
@media(max-width:600px){.EDSS .edss-guide{padding:14px}.EDSS .edss-guide-choices{grid-template-columns:1fr}.EDSS .edss-guide-title{font-size:18px}.EDSS .edss-guide-map{grid-template-columns:repeat(3,minmax(0,1fr))}.EDSS .edss-guide-step{gap:4px;padding:5px}.EDSS .edss-guide-step .edss-small{font-size:10px}}
.EDSS .edss-record-form{border:1px solid var(--ed-line);border-radius:8px;padding:14px;margin:15px 0}.EDSS .edss-record-fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:14px 0}.EDSS .edss-record-field{padding:9px;border:1px solid var(--ed-line);border-radius:5px;min-width:0}.EDSS .edss-record-title{display:block;margin-bottom:5px}.EDSS .edss-record-field select{width:100%;margin-top:6px;min-height:36px}.EDSS .edss-record-checks{display:grid;grid-template-columns:1fr;gap:5px;margin-top:8px}.EDSS .edss-record-check{display:flex;align-items:flex-start;gap:7px;font-weight:400;cursor:pointer;font-size:12px}.EDSS .edss-record-check input[type=checkbox]{appearance:auto!important;-webkit-appearance:checkbox!important;width:16px!important;height:16px!important;min-width:16px;flex:0 0 16px;margin:3px 0 0;opacity:1!important;accent-color:var(--ed-fg)}.EDSS .edss-choice-checkbox::before,.EDSS .edss-choice-checkbox::after{content:none!important}.EDSS .edss-record-checked{background:var(--ed-secondary);outline:1px solid var(--ed-line);border-radius:4px}.EDSS .edss-choice-state{margin-left:auto;white-space:nowrap;font-size:10px;color:var(--ed-green)}.EDSS .edss-record-preview{background:var(--ed-secondary);border-left:3px solid var(--ed-fg);padding:12px;margin-top:12px}.EDSS .edss-record-preview pre,.EDSS .edss-record-old{white-space:pre-wrap;overflow-wrap:anywhere;font:12px/1.7 var(--font-interface,system-ui);padding:0;margin:7px 0;background:transparent;border:none}.EDSS .edss-record-errors{margin:8px 0}.EDSS .edss-record-form textarea{min-height:70px}.EDSS .edss-record-old{max-height:250px;overflow:auto}
@media(max-width:650px){.EDSS .edss-record-fields{grid-template-columns:1fr}.EDSS .edss-record-form{padding:10px}}
@media(prefers-reduced-motion:reduce){.EDSS *{scroll-behavior:auto!important}}
`.replaceAll('.EDSS','#'+instance);root.append(style);
  const content=node('div',null,'',root);
  let guideBox,expertBox,planText,topMetrics,notice,gateBox,gateDetail,summaryBox,tableBox,detailBox,gapsBox,limitBox,domainBox,calcBox,engineeringBox,planBox,flash,inputControls;
  let evaluation,priorities,priorityMap;
  function message(text,error=false){flash.textContent=text;flash.className='edss-flash'+(error?' edss-error':'');}
  function box(parent,title,sub){const p=node('section',null,'edss-panel',parent);node('h3',title,'',p);if(sub)small(p,sub);return p;}
  function badge(p,s){return node('span',statusText(s),'edss-badge edss-'+s,p);}
  function select(parent,id,choices,value,fn){const s=node('select',null,'',parent);s.setAttribute('aria-label',id);for(const [v,t]of choices){const o=node('option',t,'',s);o.value=v;}s.value=value;s.addEventListener('change',()=>fn(s.value));return s;}
  function field(parent,c){
    const row=node('div',null,'edss-inputrow',parent),left=node('div',null,'',row);const label=node('label',c.name+(c.unit?' ['+c.unit+']':''),'',left);const id=instance+'-'+c.id;label.htmlFor=id;
    small(left,c.criteria);if(c.description)small(left,'예: '+c.description);
    const right=node('div',null,'',row);let input;
    function change(value){const previous=state.values[c.id];try{state.values[c.id]=E.normalize(c.id,value);if(state.values[c.id]!==previous)G.externalChange(state,c.id);delete errors[c.id];err.textContent='';state.revision++;filters.page=0;refresh();}catch(e){errors[c.id]=e.message;err.textContent=e.message;state.values[c.id]=null;G.externalChange(state,c.id);state.revision++;refresh();}}
    if(c.inputType==='tri')input=select(right,c.name,Object.entries(triText).map(([a,b])=>[a,b]),state.values[c.id],change);
    else if(c.inputType==='select')input=select(right,c.name,[['','미확인'],...c.choices],state.values[c.id]||'',change);
    else {input=node('input',null,'',right);input.type=c.inputType==='number'?'number':'text';input.value=state.values[c.id]??'';if(c.inputType==='number'){input.step=c.integer?'1':'any';if(c.min!==undefined)input.min=c.min;if(c.max!==undefined)input.max=c.max;}input.addEventListener('change',()=>change(input.value));}
    input.id=id;const err=node('div',null,'edss-error',right);if(errors[c.id])err.textContent=errors[c.id];
    inputControls[c.id]=input;
  }
  function build(){
    content.replaceChildren();inputControls={};selected=null;recordErrors={};guideDraft='';guideDraftTask=null;guideOutcome='done';
    const top=node('div',null,'edss-top',content);node('div','ENGINEERING / DECISION SYSTEM  01','edss-eyebrow',top);
    const line=node('div',null,'edss-flex edss-between',top);node('h2','제조데이터 의사결정','',line);small(line,'질문 → 경로 → 현재 작업 · v'+KB.version);
    small(top,'질문에 답하며 현재 할 일 하나씩 · 전체 방법과 조건은 전문가 보기');
    guideBox=node('section',null,'edss-panel edss-guide',content);expertBox=node('details',null,'edss-panel',content);node('summary','전문가 보기 · 전체 조건·117개 방법·계산기','',expertBox);const legacy=node('div',null,'',expertBox);
    const controls=node('div',null,'edss-flex',legacy);const presetChoices=KB.presets.map(p=>[p.id,p.name]);if(state.presetId==='imported')presetChoices.unshift(['imported','불러온 JSON 설정']);select(controls,'프로젝트 Preset',presetChoices,state.presetId,id=>{if(id==='imported')return;state=E.preset(id);filters={q:'',status:'all',domain:'all',priority:'all',sort:'priority',page:0,scope:'all',gate:'all',purpose:'all',kamp:'all',relevance:'all'};errors={};build();});
    button(controls,'빈 프로젝트로 초기화',()=>{state=E.preset('blank');filters={...filters,q:'',status:'all',domain:'all',priority:'all',page:0,scope:'all',gate:'all',purpose:'all',kamp:'all',relevance:'all'};errors={};build();});
    button(controls,'현재 계획 보기',()=>{planText.value=G.ensure(state).active?G.exportPlan(state):E.exportMarkdown(state);planBox.open=true;});
    notice=node('div',null,'edss-banner',legacy);flash=node('div',null,'edss-flash',content);flash.setAttribute('role','status');flash.setAttribute('aria-live','polite');topMetrics=node('div',null,'edss-metrics',legacy);
    summaryBox=box(legacy,'지금 할 일','적용성은 입력 조건에 대한 판단입니다. 아래 순서는 선행 관계를 고려하며 실제 분석은 별도로 수행합니다.');
    const input= node('details',null,'edss-panel',legacy);node('summary','공통 조건 입력 · 한 번 바꾸면 전체 방법에 반영','',input);
    const search=node('input',null,'',input);search.type='text';search.placeholder='조건 이름·ID·예시 검색';search.setAttribute('aria-label','공통 조건 검색');
    const list=node('div',null,'edss-inputs',input);const groupDetails=[];
    KB.groups.filter(g=>!g.id.startsWith('calc_')).forEach(g=>{
      const d=node('details',null,'edss-panel',list);node('summary',g.name,'',d);const rows=[];
      KB.conditions.filter(c=>c.domain===g.id).forEach(c=>{field(d,c);rows.push({el:d.lastElementChild,c});});groupDetails.push({d,rows});
    });
    search.addEventListener('input',()=>{const q=search.value.toLowerCase();groupDetails.forEach(({d,rows})=>{let count=0;rows.forEach(({el,c})=>{el.hidden=!!q&&!JSON.stringify(c).toLowerCase().includes(q);if(!el.hidden)count++;});d.hidden=!count;if(q)d.open=!!count;});});
    const gatePanel=box(legacy,'Gate 진행 현황','입력 준비도와 실제 완료 기록을 구분합니다. 완료하려면 검토한 산출물·근거를 직접 기록하세요.');gateBox=node('div',null,'edss-gates',gatePanel);gateDetail=node('div',null,'',gatePanel);
    const master=box(legacy,'Master Decision Table','방법 이름을 누르면 전제·근거·대안·Python 구현 방향을 확인할 수 있습니다.');
    const f=node('div',null,'edss-flex',master);const q=node('input',null,'',f);q.type='text';q.placeholder='방법·근거·ID 검색';q.setAttribute('aria-label','방법 검색');q.style.maxWidth='260px';q.value=filters.q;
    q.addEventListener('input',()=>{filters.q=q.value;filters.page=0;renderTable();});
    select(f,'적용성 필터',[['all','전체 판정'],...Object.entries(CONFIG.statusLabels)],filters.status,v=>{filters.status=v;filters.page=0;renderTable();});
    select(f,'도메인 필터',[['all','전체 분야'],...KB.domains.map(d=>[d.id,d.name])],filters.domain,v=>{filters.domain=v;filters.page=0;renderTable();});
    select(f,'우선순위 필터',[['all','전체 우선순위'],['P0','P0 선행'],['P1','P1 핵심'],['P2','P2 보조'],['P3','P3 심화'],['Deferred','보류']],filters.priority,v=>{filters.priority=v;filters.page=0;renderTable();});
    select(f,'정렬',[['priority','우선순위 순'],['gate','Gate 순'],['name','이름 순'],['status','판정 순'],['pipeline','분석 의존 순서']],filters.sort,v=>{filters.sort=v;renderTable();});
    select(f,'착수 범위',[['all','모든 방법'],['now','현재 착수 가능'],['waiting','선행 기록 대기']],filters.scope,v=>{filters.scope=v;filters.page=0;renderTable();});
    const advanced=node('details',null,'',master);node('summary','상세 필터 · Gate / 목적 / KAMP / 현재 프로젝트 연관','',advanced);const af=node('div',null,'edss-flex',advanced);
    select(af,'Gate 필터',[['all','전체 Gate'],...KB.gates.map(g=>[g.id,g.id+' '+g.name])],filters.gate,v=>{filters.gate=v;filters.page=0;renderTable();});
    select(af,'분석 목적 필터',[['all','전체 목적'],...C.get('goal').choices],filters.purpose,v=>{filters.purpose=v;filters.page=0;renderTable();});
    select(af,'KAMP 구현 여부',[['all','KAMP 전체'],['existing','기존 KAMP 구현 확인'],['candidate','KAMP 추가 검토 후보']],filters.kamp,v=>{filters.kamp=v;filters.page=0;renderTable();});
    select(af,'프로젝트 연관 필터',[['all','모든 목적 연관'],['related','현재 목적 연관 태그']],filters.relevance,v=>{filters.relevance=v;filters.page=0;renderTable();});
    tableBox=node('div',null,'',master);detailBox=node('div',null,'',legacy);
    const bottom=node('div',null,'edss-grid-2',legacy);gapsBox=box(bottom,'추가 필요 정보','영향 방법 수와 목적 관련성을 합산한 조사 우선순위. 통계적 확률 점수는 아닙니다.');limitBox=box(bottom,'해석상의 한계','L0 존재 → L1 현상 → L2 통계 관계 → L3 물리 후보 → L4 원인 검증 → L5 개입 효과');
    domainBox=box(legacy,'분야별 적용성','초록 적용 가능 · 주황 조건부 · 회색 미확인·해당 없음 · 빨강 필수 미충족. 아래 그래프는 공통 입력의 규칙 판정 분포입니다.');
    const cal=node('details',null,'edss-panel',legacy);node('summary','연동 계산기 · DSP / 진동 / 통계 / SQC / 검출 성능','',cal);
    small(cal,'계산은 입력한 요약값에만 적용됩니다. CSV를 자동 로드하지 않습니다. 공란·0 분모는 —로 표시합니다.');
    const cg=node('div',null,'edss-grid-2',cal);
    KB.groups.filter(g=>g.id.startsWith('calc_')).forEach(g=>{const d=node('details',null,'edss-panel',cg);node('summary',g.name,'',d);KB.conditions.filter(c=>c.domain===g.id).forEach(c=>field(d,c));});
    calcBox=node('div',null,'',cal);engineeringBox=box(legacy,'판정에서 점검·조치로','모델 경보에서 확인할 증거와 다음 조치를 연결합니다. 자동 설비 제어는 없습니다.');
    planBox=node('details',null,'edss-panel',content);node('summary','결과 내보내기 · 설정 불러오기','',planBox);small(planBox,'입력·진행 기록은 메모리에만 있습니다. 노트 재열기·Dataview 재실행 시 초기화될 수 있으므로 필요한 때 직접 복사해 저장하세요.');
    const exportButtons=node('div',null,'edss-flex',planBox);button(exportButtons,'분석 계획 Markdown 생성',()=>{planText.value=G.ensure(state).active?G.exportPlan(state):E.exportMarkdown(state);message('분석 계획을 생성했습니다. 복사하거나 직접 선택해 저장할 수 있습니다.');});button(exportButtons,'설정 JSON 생성',()=>{planText.value=E.exportJSON(state);message('현재 입력과 완료 기록을 JSON으로 생성했습니다.');});button(exportButtons,'텍스트 복사',async()=>{if(!planText.value){message('먼저 Markdown 또는 JSON을 생성하세요.',true);return;}try{await doc.defaultView.navigator.clipboard.writeText(planText.value);message('복사했습니다. 저장할 노트에 직접 붙여넣으세요.');}catch{planText.focus();planText.select();message('자동 복사가 허용되지 않았습니다. 선택된 텍스트를 Ctrl+C로 복사하세요.');}});
    button(exportButtons,'JSON 붙여넣기 적용',()=>{try{const next=E.importJSON(planText.value);state=next;errors={};build();planBox.open=true;message('JSON을 불러왔습니다.');}catch(e){message('불러오기 실패: '+e.message,true);}});
    button(exportButtons,'내부 자가 점검',()=>{const t=E.selfTest();planText.value=t.map(x=>(x.pass?'PASS':'FAIL')+' · '+x.name+(x.error?' · '+x.error:'')).join('\n');message(`${t.filter(x=>x.pass).length}/${t.length}개 자가 점검 통과`);});
    planText=node('textarea',null,'edss-textarea-code',planBox);planText.setAttribute('aria-label','Markdown 또는 설정 JSON');planText.placeholder='설정 JSON을 여기에 붙여넣거나, 생성 버튼으로 현재 결과를 표시하세요.';

    const foot=node('div',null,'edss-footer',content);foot.textContent='실행 가능성 ≠ 분석 완료 ≠ 검증된 고장 원인.  '+KB.methods.filter(m=>m.maturity==='추가 검토').length+'개 방법군은 상세 설계 추가 검토 표시.  노트·Properties·Vault 자동 저장 없음.';
    refresh();
  }
  // Preserve the host pane as well as document scrolling; Obsidian scrolls an ancestor pane.
  function preserveView(update){
    const containers=[];const add=e=>{if(e&&!containers.some(x=>x.el===e)&&typeof e.scrollTop==='number')containers.push({el:e,top:e.scrollTop,left:e.scrollLeft||0});};
    for(let p=host;p;p=p.parentElement)add(p);add(doc.scrollingElement);
    root.querySelectorAll('div').forEach(e=>{if(e.scrollTop||e.scrollLeft)add(e);});
    const details=new Map();root.querySelectorAll('details').forEach((e,i)=>details.set(e.getAttribute('data-edss-view-key')||('detail-'+i+':'+e.querySelectorAll('summary')[0]?.textContent),e.open));
    const active=doc.activeElement,focus=active&&root.contains?.(active)&&['INPUT','SELECT','TEXTAREA'].includes(active.tagName)?{id:active.id,label:active.getAttribute('aria-label')}:null;
    const result=update();
    root.querySelectorAll('details').forEach((e,i)=>{const key=e.getAttribute('data-edss-view-key')||('detail-'+i+':'+e.querySelectorAll('summary')[0]?.textContent);if(details.has(key))e.open=details.get(key);});
    if(focus&&doc.activeElement!==active){const next=['input','select','textarea'].flatMap(t=>Array.from(root.querySelectorAll(t))).find(e=>focus.id?e.id===focus.id:e.getAttribute('aria-label')===focus.label);next?.focus({preventScroll:true});}
    for(const x of containers){x.el.scrollTop=x.top;x.el.scrollLeft=x.left;}
    return result;
  }

  function refresh(){preserveView(renderAll);}
  function renderAll(){
    evaluation=E.evaluate(state);priorities=E.priorities(state,evaluation);priorityMap=new Map(priorities.map(x=>[x.id,x]));
    const preset=KB.presets.find(p=>p.id===state.presetId);
    notice.textContent=(preset?.notice||'수동 JSON 설정을 불러왔습니다.')+(Object.keys(errors).length?' · 잘못된 입력은 미확인으로 처리됩니다.':'');
    topMetrics.replaceChildren();const counts=Object.fromEntries(Object.keys(CONFIG.statusLabels).map(s=>[s,[...evaluation.results.values()].filter(x=>x.status===s).length]));
    Object.entries(CONFIG.statusLabels).forEach(([s,label])=>{const b=node('div',null,'edss-metric',topMetrics);node('div',fmt(counts[s],0),'edss-number edss-'+s,b);small(b,label);});
    renderGuide();renderSummary();renderGates();renderTable();renderGaps();renderLimits();renderDomains();renderCalculators();renderEngineering();if(selected)renderDetail(selected);
  }
  // Keep native inputs mounted while editing: label activation, focus and scroll must survive a choice.
  function recordForm(parent,key,manualLabel,previousText=''){
    const schema=structuredRecordSchema(KB,key),wrap=node('section',null,'edss-record-form',parent),rows=new Map(),controls=new Map();
    wrap.setAttribute('data-record-key',key);
    const top=node('div',null,'edss-flex edss-between',wrap);node('h4','선택해서 기록하기','',top);small(top,'필수 서술 없음 · 선택한 내용으로 문장을 만듭니다.');
    function clearFormErrors(){for(const id of Object.keys(recordErrors))if(id.startsWith(key+':'))delete recordErrors[id];}
    function loadPreset(id){applyRecordPreset(id,false);clearFormErrors();syncForm();preview();}
    const shortcuts=node('div',null,'edss-flex',wrap);
    button(shortcuts,'이 선택 초안 초기화',()=>{state.recordForms[key]=S.empty(key);clearFormErrors();syncForm();preview();});
    if(key.startsWith('task:'))button(shortcuts,'조건 미확인 · 보류로 기록 준비',()=>{S.set(state,key,'outcome','deferred');S.set(state,key,'reasons',['unknown']);syncForm();preview();});
    if(key==='validation')button(shortcuts,'평가 자료 미확보 · 보류 항목 채우기',()=>loadPreset('validation_pending'));
    if(key==='decision')button(shortcuts,'추가 자료 요청안으로 시작',()=>loadPreset('decision_collect'));
    if(state.presetId==='kamp'&&['task:baseline','task:partial'].includes(key))button(shortcuts,'KAMP 감사 참고값 선택해서 불러오기',()=>{try{S.useKampReference(state,key);clearFormErrors();syncForm();if(numeric)numeric.open=true;preview();}catch(e){message(e.message,true);}});
    const fields=node('div',null,'edss-record-fields',wrap),numberFields=schema.filter(f=>f.section==='numbers');
    let numeric=null;
    if(numberFields.length){numeric=node('details',null,'edss-guide-more',wrap);numeric.setAttribute('data-edss-view-key',key+':numbers');node('summary','확인된 수치가 있으면 입력 · 빈칸은 미확인','',numeric);numeric.open=numberFields.some(f=>S.draft(state,key).answers[f.id]!==null&&S.draft(state,key).answers[f.id]!==undefined);}
    function checkedStyle(label,input,mark,checked){input.checked=checked;label.className='edss-record-check'+(checked?' edss-record-checked':'');mark.hidden=!checked;}
    for(const f of schema){
      const row=node('div',null,'edss-record-field',f.section==='numbers'?numeric:fields),title=node(f.type==='multi'?'div':'label',f.label+(f.unit?' ['+f.unit+']':''),'edss-record-title',row),id=instance+'-rec-'+key.replaceAll(':','-')+'-'+f.id;
      rows.set(f.id,row);if(f.type!=='multi')title.htmlFor=id;if(f.help)small(row,f.help);
      if(f.type==='multi'){
        const group=node('div',null,'edss-record-checks',row);group.setAttribute('role','group');group.setAttribute('aria-label',f.label);const list=[];
        for(const o of f.options){const l=node('label',null,'edss-record-check',group),input=node('input',null,'edss-choice-checkbox',l);input.type='checkbox';input.id=id+'-'+o.value;l.htmlFor=input.id;input.setAttribute('aria-label','선택형 · '+key+' · '+f.id+' · '+o.value);node('span',o.label,'',l);const mark=node('span','선택됨','edss-choice-state',l);mark.setAttribute('aria-hidden','true');
          input.addEventListener('change',()=>{try{S.toggle(state,key,f.id,o.value,input.checked);syncForm();preview();}catch(e){syncForm();message(e.message,true);}});list.push({label:l,input,mark,value:o.value});
        }controls.set(f.id,{type:'multi',list});
      }else if(f.type==='number'){
        const input=node('input',null,'',row);input.type='number';input.id=id;input.step=f.integer?'1':'any';if(f.min!==undefined)input.min=f.min;if(f.max!==undefined)input.max=f.max;input.setAttribute('aria-label','선택형 · '+key+' · '+f.id);
        const error=node('div',null,'edss-error',row);controls.set(f.id,{type:'number',input,error});input.addEventListener('change',()=>{try{S.set(state,key,f.id,input.value);delete recordErrors[key+':'+f.id];syncForm();preview();}catch(e){recordErrors[key+':'+f.id]=e.message;error.textContent=e.message;preview();}});
      }else{
        const input=select(row,f.ariaLabel||('선택형 · '+key+' · '+f.id),[['','선택하세요'],...f.options.map(o=>[o.value,o.label])],'',v=>{try{S.set(state,key,f.id,v||null);if(f.id==='outcome')guideOutcome=v||'done';syncForm();preview();}catch(e){message(e.message,true);}});input.id=id;controls.set(f.id,{type:'select',input});
      }
    }
    const extra=node('details',null,'edss-guide-more',wrap);extra.setAttribute('data-edss-view-key',key+':extra');node('summary','기타·선택 메모 / 이전 서술 기록','',extra);
    const manualLine=node('label',null,'edss-record-check',extra),manualMode=node('input',null,'edss-choice-checkbox',manualLine);manualMode.type='checkbox';manualMode.id=instance+'-manual-'+key.replaceAll(':','-');manualLine.htmlFor=manualMode.id;manualMode.setAttribute('aria-label','직접 기록 사용 · '+key);node('span','선택지로 표현하기 어려워 직접 서술 기록을 사용','',manualLine);const manualMark=node('span','선택됨','edss-choice-state',manualLine);manualMark.setAttribute('aria-hidden','true');
    manualMode.addEventListener('change',()=>{const d=E.copy(S.draft(state,key));d.manualMode=manualMode.checked;state.recordForms[key]=validateRecordPayload(KB,key,d);syncForm();preview();});
    small(extra,'메모는 비워도 됩니다. 직접 서술 모드를 켠 경우에만 선택 항목 대신 기존 방식의 기록을 사용할 수 있습니다.');
    const note=node('textarea',null,'',extra);note.setAttribute('aria-label',manualLabel);note.placeholder='선택 메모 · 비워도 됩니다';note.maxLength=KB.recordRegistry.limits.maxNote;
    note.addEventListener('input',()=>{const d=E.copy(S.draft(state,key));d.note=note.value;try{state.recordForms[key]=validateRecordPayload(KB,key,d);if(key.startsWith('task:'))guideDraft=note.value;if(key==='validation'&&d.manualMode)G.ensure(state).validationText=note.value;if(key==='decision'&&d.manualMode)G.ensure(state).decisionText=note.value;preview();}catch(e){message(e.message,true);}});
    if(previousText){const old=node('details',null,'',extra);node('summary','이미 저장된 이전 기록 보기','',old);node('pre',previousText,'edss-record-old',old);}
    const previewArea=node('div',null,'edss-record-preview',wrap),errorList=node('div',null,'edss-record-errors',wrap);
    function syncForm(){preserveView(()=>{
      const d=S.draft(state,key);
      for(const f of schema){rows.get(f.id).hidden=!S.visible(f,d);const c=controls.get(f.id);if(c.type==='multi'){for(const x of c.list)checkedStyle(x.label,x.input,x.mark,(d.answers[f.id]||[]).includes(x.value));}else if(c.type==='number'){if(!recordErrors[key+':'+f.id])c.input.value=d.answers[f.id]??'';c.error.textContent=recordErrors[key+':'+f.id]||'';}else c.input.value=d.answers[f.id]||'';}
      if(numeric)numeric.hidden=!numberFields.some(f=>S.visible(f,d));checkedStyle(manualLine,manualMode,manualMark,!!d.manualMode);if(note.value!==(d.note||''))note.value=d.note||'';
    });}
    function preview(){
      preserveView(()=>{previewArea.replaceChildren();errorList.replaceChildren();try{const p=S.summarize(state,key,S.draft(state,key));node('strong','자동으로 만들어질 기록','',previewArea);node('pre',p.text,'',previewArea);small(errorList,p.valid?'선택 항목을 채웠습니다. 아래 기록 버튼으로 확정하세요.':'아직 선택할 항목: '+p.errors.join(' / '));for(const id of Object.keys(recordErrors))if(id.startsWith(key+':'))node('div',recordErrors[id],'edss-error',errorList);}catch(e){node('div',e.message,'edss-error',errorList);}});
    }
    syncForm();preview();return {note,manualMode,hasNumericError:()=>Object.keys(recordErrors).some(x=>x.startsWith(key+':')&&schema.some(f=>x===key+':'+f.id&&S.visible(f,S.draft(state,key))))};
  }
  function applyRecordPreset(id,redraw=true){const p=KB.recordRegistry.formPresets[id];if(!p)return;const d=S.empty(p.key);d.answers=E.copy(p.answers);state.recordForms??={};state.recordForms[p.key]=validateRecordPayload(KB,p.key,d);if(redraw)refresh();}

  function syncGuideInputs(){for(const [id,el]of Object.entries(inputControls||{}))el.value=state.values[id]??(C.get(id)?.inputType==='tri'?'UNKNOWN':'');}
  function guideMove(where){G.ensure(state).cursor=where;guideDraft='';guideOutcome='done';refresh();}
  function renderGuide(){
    guideBox.replaceChildren();const g=G.ensure(state),stage=G.stage(state);
    node('div','GUIDED DECISION / '+(state.values.project_name||'새 제조데이터 프로젝트'),'edss-eyebrow',guideBox);
    if(!g.active||g.cursor==='welcome'){
      node('h3','여기서 시작하세요','',guideBox);node('p','질문에 답하면 분석 경로를 정리하고, 지금 할 작업을 하나씩 안내합니다.','',guideBox);
      const choices=node('div',null,'edss-guide-choices',guideBox);
      const a=button(choices,'',()=>{state=G.start(E.preset('blank'));guideDraft='';guideOutcome='done';build();},'edss-guide-choice');node('strong','새 프로젝트 시작','',a);small(a,'목적·자료 형태부터 순서대로 확인합니다.');
      const b=button(choices,'',()=>{state=G.start(state);guideDraft='';guideOutcome='done';build();},'edss-guide-choice edss-guide-choice-primary');node('strong',state.presetId==='kamp'?'현재 KAMP 자료로 시작':'현재 설정으로 시작','',b);small(b,'확인된 초기값을 검토하며 다음 할 일을 정합니다.');
      small(guideBox,'모르는 질문은 “모르겠음”으로 답하세요. 필요한 확인 작업이 경로에 남습니다.');
      const flow=node('div',null,'edss-guide-map',guideBox);KB.guideRegistry.stages.forEach((name,i)=>{const c=node('div',null,'edss-guide-step',flow);node('b',String(i+1),'',c);small(c,name);});
      small(guideBox,'기존 설정 JSON은 아래 “결과 내보내기 · 설정 불러오기”에서 불러올 수 있습니다. 전체 조건·방법은 전문가 보기에서 확인합니다.');return;
    }
    const flow=node('div',null,'edss-guide-map',guideBox);KB.guideRegistry.stages.forEach((name,i)=>{
      const b=button(flow,'',()=>{
        if(i===0)guideMove('goal');else if(i===1)guideMove('kind');else if(i===2&&!G.unanswered(state))guideMove('route');else if(i===3&&!G.unanswered(state))guideMove('work');else if(i===4&&!G.currentTask(state))guideMove('validation');else if(i===5&&g.validationText.trim()&&!G.currentTask(state))guideMove('decision');
      },'edss-guide-step'+(i===stage?' edss-guide-current':i<stage?' edss-guide-past':''));
      node('b',String(i+1),'',b);small(b,name);b.disabled=i>stage;if(i===stage)b.setAttribute('aria-current','step');
    });
    const q=G.question(state);
    if(q){
      const qs=G.applicable(state),at=qs.findIndex(x=>x.id===q.id);small(guideBox,`질문 ${at+1} / ${qs.length} · 답에 따라 필요한 질문만 남습니다.`);
      node('h3',q.title,'edss-guide-title',guideBox);node('p',q.why,'',guideBox);
      if(q.type==='number'){
        const row=node('div',null,'edss-flex',guideBox),input=node('input',null,'',row);input.type='number';input.min='0';input.step='any';input.value=typeof G.readAnswer(state,q)==='number'?G.readAnswer(state,q):'';input.placeholder='예: 10';input.setAttribute('aria-label','안내 · 저장 주파수');small(row,'행/초 (Hz)');const err=node('div',null,'edss-error',guideBox);
        input.addEventListener('change',()=>{try{G.answer(state,q.id,input.value);delete guideErrors[q.id];syncGuideInputs();refresh();}catch(e){guideErrors[q.id]=e.message;err.textContent=e.message;guideNext.disabled=true;}});
        button(row,'저장 간격을 아직 모름',()=>{G.answer(state,q.id,'UNKNOWN');delete guideErrors[q.id];syncGuideInputs();refresh();});
        if(G.readAnswer(state,q)==='UNKNOWN')small(guideBox,'현재 답: 아직 모름 → 시간차 확인을 선행 작업으로 남깁니다.');
      }else{
        const chosen=G.readAnswer(state,q),options=node('div',null,'edss-guide-choices',guideBox);
        function option(o,parent){const b=button(parent,'',()=>{G.answer(state,q.id,o.value);delete guideErrors[q.id];syncGuideInputs();refresh();},'edss-guide-choice'+(o.value===chosen?' edss-guide-choice-selected':''));b.setAttribute('aria-pressed',o.value===chosen?'true':'false');node('strong',o.label,'',b);small(b,o.detail);}
        const main=q.id==='goal'?q.options.slice(0,3):q.id==='kind'?q.options.filter(o=>['sensor','quality','event','none'].includes(o.value)):q.options;
        main.forEach(o=>option(o,options));const more=q.options.filter(o=>!main.includes(o));if(more.length){const d=node('details',null,'edss-guide-more',guideBox);node('summary',q.id==='goal'?'다른 목적 / 데이터부터 이해하기':'다른 자료 형태 / 모르겠음','',d);const extra=node('div',null,'edss-guide-choices',d);more.forEach(o=>option(o,extra));if(more.some(o=>o.value===chosen))d.open=true;}
        const answer=q.options.find(o=>o.value===chosen);if(answer)small(guideBox,'선택: '+answer.label+' · 다음 버튼으로 이 답변을 확인하세요.');
      }
      const decision=node('div',null,'edss-guide-explain',guideBox);node('strong','이 답이 바꾸는 판단','',decision);small(decision,guideQuestionEffect(q.id));
      const actions=node('div',null,'edss-flex edss-between',guideBox);button(actions,'이전 질문',()=>{G.previous(state);refresh();});
      const guideNext=button(actions,at===qs.length-1?'답변 확인 · 분석 경로 보기':'답변 확인 · 다음 질문',()=>{try{G.advance(state);refresh();}catch(e){message(e.message,true);}},'edss-active');guideNext.disabled=!!guideErrors[q.id]||!G.canAdvance(state,q);
      return;
    }
    const needsQuestion=G.unanswered(state);
    if(needsQuestion){node('h3','변경된 목적·자료를 다시 확인하세요','edss-guide-title',guideBox);small(guideBox,'답변에 따라 필요한 질문이 바뀌었습니다. 미확인 질문만 이어서 확인합니다.');button(guideBox,'이어지는 질문 확인',()=>guideMove(needsQuestion),'edss-active');return;}
    if(['validation','decision'].includes(g.cursor)&&G.currentTask(state)){node('h3','입력 변경으로 다시 볼 작업이 있습니다','edss-guide-title',guideBox);small(guideBox,'관련 입력이 달라진 작업만 재확인 대상으로 표시했습니다.');button(guideBox,'재확인할 작업으로 이동',()=>guideMove('work'),'edss-active');return;}
    if(g.cursor==='decision'&&!g.validationText.trim()){node('h3','평가 범위를 먼저 기록하세요','',guideBox);button(guideBox,'검증 범위 확인',()=>guideMove('validation'),'edss-active');return;}
    const r=G.routes(state);
    if(g.cursor==='route'){
      node('h3','답변을 이 경로로 연결했습니다','edss-guide-title',guideBox);guideBranchSVG(guideBox,r);const selected=r.branches.find(b=>b.id===r.selected);
      const card=node('div',null,'edss-guide-explain',guideBox);node('strong',selected.title,'',card);node('p',r.reason,'',card);
      const findings=G.findings(state);if(findings.length){const ul=node('ul',null,'edss-list',guideBox);findings.slice(0,3).forEach(x=>{const li=node('li',null,'',ul);node('strong',x.title,'',li);small(li,x.why);small(li,'다음: '+x.next);});}
      small(guideBox,`이 경로에서는 ${G.tasks(state).length}개 작업을 하나씩 검토합니다. 방법 이름을 미리 고를 필요가 없습니다.`);
      const btns=node('div',null,'edss-flex edss-between',guideBox);button(btns,'답변 다시 보기',()=>guideMove(G.applicable(state)[0].id));button(btns,'첫 작업으로 진행',()=>guideMove('work'),'edss-active');guideHistory(guideBox);return;
    }
    if(g.cursor==='work'){
      const ts=G.tasks(state),task=G.currentTask(state),resolved=ts.filter(t=>G.resolved(state,t.id)).length;
      const progress=node('div',null,'edss-guide-work-progress',guideBox);for(const [i,t]of ts.entries()){const rec=g.taskRecords[t.id],status=G.resolved(state,t.id)?rec.outcome:'pending';const c=node('div',`${G.done(state,t.id)?'✓':status==='deferred'?'!':status==='excluded'?'—':i+1}. ${t.title}`,'edss-guide-work-item'+(task?.id===t.id?' edss-guide-work-current':'')+(status==='deferred'?' edss-conditional':''),progress);}
      small(guideBox,`작업 검토 ${resolved}/${ts.length} · “보류”는 분석 수행 완료와 구분해 남깁니다.`);
      if(!task){
        node('h3','이 경로의 작업 검토를 마쳤습니다','edss-guide-title',guideBox);const postponed=ts.filter(t=>g.taskRecords[t.id]?.outcome==='deferred');node('p',postponed.length?`보류 ${postponed.length}개는 수행 완료로 처리하지 않았습니다. 평가 범위와 추가 자료 계획을 정리하세요.`:'실제로 확인한 결과와 제외 범위를 기준으로 검증 단계로 넘어갑니다.','',guideBox);button(guideBox,'검증 단계로 진행',()=>guideMove('validation'),'edss-active');return;
      }
      if(guideDraftTask!==task.id){guideDraftTask=task.id;guideDraft='';guideOutcome='done';}
      const routeNow=node('div',null,'edss-banner',guideBox);small(routeNow,'현재 경로: '+r.branches.find(b=>b.id===r.selected).title+' · '+r.reason);
      node('div','지금 할 작업 '+(ts.findIndex(t=>t.id===task.id)+1),'edss-eyebrow',guideBox);node('h3',task.title,'edss-guide-title',guideBox);node('p',task.why,'',guideBox);
      const ol=node('ol',null,'edss-guide-actions',guideBox);task.actions.forEach(a=>node('li',a,'',ol));const output=node('div',null,'edss-guide-explain',guideBox);node('strong','이 작업의 산출물','',output);small(output,task.output);if(task.watch)small(output,task.watch);
      if(state.presetId==='kamp'&&['baseline','partial','cycle_check'].includes(task.id)){
        const note=node('div',null,'edss-banner',guideBox);small(note,'현재 첨부 파일의 KAMP 감사 참고값 · 설정 변경 후의 자동 재계산 결과가 아닙니다.');
        small(note,task.id==='baseline'?'RMS 기준: 이상 600행 = 검출 235 + 미검출 193 + 미평가 172.':task.id==='partial'?'Full Cycle 고유 행: 이상 126/600 = 21%. 나머지 474행은 별도 분석·미평가 경로.':'기준 이상 후보 8개의 매칭률은 Peak 설정에 따라 37.5–100%. 선택 표본 검출률과 구분.');
      }
      const refs=node('details',null,'edss-guide-more',guideBox);node('summary','관련 분석과 판단 근거 펼치기','',refs);small(refs,'작업 안내는 검토 순서입니다. 개별 방법의 필수 조건이 미확인·미충족이면 수행을 보류하고 해당 사유를 남기세요.');
      task.methods.forEach(id=>{const line=node('div',null,'edss-flex',refs);badge(line,evaluation.results.get(id).status);button(line,id+' '+M.get(id).name,()=>{expertBox.open=true;openDetail(id);});});
      if(task.id==='scope'){
        const unit=node('div',null,'edss-guide-explain',guideBox);node('strong','무엇을 한 번의 판정으로 셀까요?','',unit);const suggested=['quality','improve'].includes(state.values.goal)?[['lot','제품 Lot · 우선 검토'],['row','개별 제품 측정값']]:[['segment','수집 구간(Segment) · 우선 권장'],['cycle','경계를 검증한 반복동작(Cycle)'],['event','실제 고장 사건']];if(state.values.unit&&!suggested.some(o=>o[0]===state.values.unit))suggested.push(C.get('unit').choices.find(o=>o[0]===state.values.unit));select(unit,'안내 · 판정 단위',[['','아직 모름'],...suggested],state.values.unit||'',v=>{G.setFact(state,'unit',v||null);syncGuideInputs();refresh();});
      }
      const form=recordForm(guideBox,'task:'+task.id,'안내 · 현재 작업 근거',g.taskRecords[task.id]?.text||'');
      const outcome=node('div',null,'edss-flex',guideBox);
      button(outcome,'이 작업 기록 · 다음 작업',()=>{
        try{if(form.hasNumericError())throw Error('빨간 숫자 입력 오류를 먼저 수정하세요.');state=S.commitTask(state,task.id,form.note.value);guideDraft='';guideOutcome='done';syncGuideInputs();refresh();}catch(e){message(e.message,true);}
      },'edss-active');
      const nav=node('div',null,'edss-flex',guideBox);button(nav,'분석 경로 다시 보기',()=>guideMove('route'));small(nav,'분석 코드를 자동 실행하지 않습니다. 수행 결과 또는 보류 근거를 검토하는 흐름입니다.');return;
    }
    if(g.cursor==='validation'){
      if(G.currentTask(state)){node('h3','입력 변경으로 다시 볼 작업이 있습니다','',guideBox);small(guideBox,'관련 입력이 바뀌어 이전 작업 기록을 재확인 대상으로 표시했습니다.');button(guideBox,'재확인할 작업으로 이동',()=>guideMove('work'),'edss-active');return;}
      node('h3','결과를 어디까지 믿을 수 있는지 확인하세요','edss-guide-title',guideBox);
      const assessment=node('div',null,'edss-guide-explain',guideBox);node('strong',state.values.test_set==='YES'?'독립 평가 자료가 있다고 입력했습니다':'현재는 개발·탐색 평가 범위입니다','',assessment);small(assessment,state.values.test_set==='YES'?'실제로 선택·보정에 쓰지 않았는지, 같은 사건·중첩 창이 섞이지 않았는지 추가 확인하세요.':'새 날짜·사건 자료를 확보하기 전에는 최종 일반화 성능으로 보고하지 마세요.');
      const ol=node('ol',null,'edss-guide-actions',guideBox);['학습·선택·임계값 보정·최종 평가가 같은 자료를 돌려 쓴 것은 아닌지 확인합니다.','검출·미검출·판정 불가·OOD의 분모와 Coverage를 맞춥니다.','조건별 오경보·사건별 지연·경계 민감도·실패 사례를 확인합니다.'].forEach(t=>node('li',t,'',ol));
      const form=recordForm(guideBox,'validation','안내 · 검증 기록',g.validationText);
      const actions=node('div',null,'edss-flex',guideBox);button(actions,'작업 기록 다시 보기',()=>guideMove('work'));button(actions,'검증 범위 기록 · 조치 결정',()=>{try{if(form.hasNumericError())throw Error('숫자 입력 오류를 먼저 수정하세요.');state=S.commitValidation(state,form.note.value);syncGuideInputs();guideMove('decision');}catch(e){message(e.message,true);}},'edss-active');return;
    }
    if(g.cursor==='decision'){
      node('h3','다음 현장 행동을 정하세요','edss-guide-title',guideBox);node('p',state.values.cause_validated==='YES'?'원인 검증 근거와 적용 조건을 확인하고 조치·재검증 계획을 남기세요.':'현재 근거로는 관측된 이상과 원인 후보를 구분해 점검 계획으로 연결하세요.','',guideBox);
      const form=recordForm(guideBox,'decision','안내 · 조치 계획',g.decisionText);
      const actions=node('div',null,'edss-flex',guideBox);button(actions,'검증 기록으로 돌아가기',()=>guideMove('validation'));button(actions,'선택한 조치 기록 · 계획 생성',()=>{try{state=S.commitDecision(state,form.note.value);planText.value=G.exportPlan(state);planBox.open=true;message('선택한 근거·대상·담당 역할·재평가 기준으로 조치 계획을 생성했습니다.');}catch(e){message(e.message,true);}},'edss-active');button(actions,'안내형 분석 계획 생성',()=>{planText.value=G.exportPlan(state);planBox.open=true;message('현재까지의 기록으로 계획 초안을 생성했습니다. 미기록 항목은 미기록으로 남깁니다.');});small(guideBox,'선택지로 채운 내용이 기록됩니다. 원본 확인·고장 원인·개입 효과의 자동 검증은 아닙니다.');guideHistory(guideBox);
    }
  }
  function guideQuestionEffect(id){return {
    goal:'선택한 목적에 필요한 질문과 작업만 남깁니다.',kind:'자료의 관측 단위에 맞게 시간 분석·품질 분석·자료 확보 경로를 나눕니다.',segment:'미확인·미충족이면 시간 단절 확인과 Segment 처리를 먼저 안내합니다.',raw:'미확인·처리된 신호이면 저장 패턴 분석을 유지하고 실제 고주파 진단을 제한합니다.',fs:'저장 간격과 Nyquist·기록길이의 기본 계산에 반영합니다. 모르면 간격 확인이 선행됩니다.',labels:'라벨의 존재와 실제 고장 평가 가능성을 분리합니다. 무라벨에서도 탐색·정상 기준 검토는 가능합니다.',cycle:'예이면 반복 후보 경계·형태·Partial Cycle을 검토합니다. 그 밖에는 Trend·구간 경로를 유지합니다.',specs:'규격이 없으면 Cp/Cpk 적용을 보류하고 분포·안정성 확인 및 규격 요청으로 이어갑니다.',fault:'고장 이력이 부족하면 원인 확정 대신 점검 후보·추가 증거 요청으로 제한합니다.',force:'EMA의 직접 입력 자료가 있는지 검토합니다. FEM/OMA의 다른 조건도 별도로 확인합니다.',test:'자료가 없거나 모르겠으면 개발 평가임을 표시하고 최종 Test 확보 계획을 남깁니다.'
  }[id]||'공통 조건과 다음 작업에 반영됩니다.';}
  function guideHistory(parent){const g=G.ensure(state),d=node('details',null,'edss-guide-more',parent);node('summary','왜 이 경로인지 · 질문과 답변 이력','',d);for(const q of G.applicable(state)){const a=G.readAnswer(state,q),label=q.options?.find(o=>o.value===a)?.label||triText[a]||fmtOrText(a);const row=node('div',null,'edss-guide-history',d);node('strong',q.title,'',row);small(row,label+(g.reviewed.includes(q.id)?' · 확인한 답변':' · 미확인'));button(row,'이 답변 수정',()=>guideMove(q.id));}}
  function guideBranchSVG(parent,r){
    const ns='http://www.w3.org/2000/svg',svg=doc.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 600 160');svg.setAttribute('class','edss-guide-svg');svg.setAttribute('role','img');svg.setAttribute('aria-label','현재 선택된 분석 분기: '+r.branches.find(b=>b.id===r.selected).title);
    function el(tag,attrs,text){const n=doc.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))n.setAttribute(k,String(v));if(text)n.textContent=text;svg.append(n);return n;}
    el('rect',{x:185,y:4,width:230,height:36,rx:6,fill:'var(--ed-secondary)',stroke:'var(--ed-line)'});el('text',{x:300,y:28,'text-anchor':'middle',fill:'var(--ed-fg)','font-size':14},'목적·자료·전제 확인');
    const shown=[r.branches.find(b=>b.id==='trend'),r.branches.find(b=>b.id==='cycle'),r.branches.find(b=>b.id===r.selected&&!['trend','cycle'].includes(r.selected))||r.branches.find(b=>b.id==='quality')];
    for(const [i,b]of shown.entries()){const x=15+i*200,active=r.selected===b.id;el('path',{d:`M300 40 V65 H${x+85} V88`,fill:'none',stroke:active?'var(--ed-fg)':'var(--ed-line)','stroke-width':active?2:1});el('rect',{x,y:88,width:170,height:52,rx:6,fill:active?'var(--ed-secondary)':'var(--ed-bg)',stroke:active?'var(--ed-fg)':'var(--ed-line)','stroke-width':active?2:1});el('text',{x:x+85,y:111,'text-anchor':'middle',fill:active?'var(--ed-fg)':'var(--ed-muted)','font-size':14},b.title);el('text',{x:x+85,y:129,'text-anchor':'middle',fill:'var(--ed-muted)','font-size':10},active?'선택된 경로':'현재 선택되지 않음');}
    parent.append(svg);
  }

  function renderSummary(){
    summaryBox.querySelectorAll('.edss-summary-output').forEach(x=>x.remove());const area=node('div',null,'edss-summary-output',summaryBox);
    const now=priorities.filter(x=>x.pathReady&&!x.waiting.length&&!x.done), next=now.slice(0,4);
    const ul=node('ul',null,'edss-list',area);if(!next.length)node('li','입력 조건을 확인하거나 선행 분석의 검토 근거를 완료 기록에 남기세요.','',ul);
    next.forEach(x=>{const li=node('li',null,'',ul);button(li,x.priority+' · '+M.get(x.id).name,()=>openDetail(x.id));small(li,M.get(x.id).purpose);});
    const ds=node('details',null,'',area);node('summary','추천 파이프라인 전체 보기 · 의존 순서','',ds);
    const list=node('ol',null,'',ds);E.pipeline(state,evaluation).forEach(x=>{const li=node('li',`${x.priority} · ${x.id} ${M.get(x.id).name}${x.done?' · 완료 기록 있음':x.waiting.length?' · 선행 기록 대기':''}`,'edss-small',list);});
    const diagnostics=E.diagnostics(state.values);if(diagnostics.length){const d=node('div',null,'edss-banner',area);node('strong','입력 간 불일치 확인','',d);diagnostics.forEach(t=>small(d,t));}
    const triCounts=Object.fromEntries(E.TRI.map(t=>[t,Object.values(state.values).filter(v=>v===t).length]));small(area,'공통 조건 현황 · 충족 '+triCounts.YES+' / 미충족 '+triCounts.NO+' / 미확인 '+triCounts.UNKNOWN+' / 해당 없음 '+triCounts.NA);
    const coverage=E.calculate(state.values).performance;const flex=node('div',null,'edss-flex',area);
    small(flex,`입력 기반 성능 · 전체 판정 Coverage ${pct(coverage.coverage)} · 판정 가능 양성 Recall ${pct(coverage.recall)} · 전체 양성 확인 수율 ${pct(coverage.confirmedYield)}`);
    small(area,`Full Cycle 고유 행 Coverage ${pct(coverage.cycleCoverage)} · 위 성능 혼동행렬과 다른 분석 범위일 수 있습니다. KAMP의 기본 행렬은 RMS 기준입니다.`);
  }
  function renderGates(){
    gateBox.replaceChildren();KB.gates.forEach(g=>{
      const ev=state.gateEvidence[g.id],done=ev?.revision===state.revision&&ev?.completed!==false&&!!ev.text.trim(),r=g.checks.map(r=>E.rule(r,evaluation.values,id=>evaluation.results.get(id))),can=r.every(x=>x.value==='YES');
      const b=button(gateBox,'',()=>{state.currentGate=g.id;refresh();},'edss-gate'+(state.currentGate===g.id?' edss-current':''));node('strong',g.id+' · '+g.name,'',b);small(b,done?'검토 기록 완료':ev?.completed===false?'계획·보류 기록':ev?'입력 변경 · 재확인':can?'입력 준비 · 검토 전':'입력·근거 확인 필요');
    });
    gateDetail.replaceChildren();const g=KB.gates.find(g=>g.id===state.currentGate);const pane=node('div',null,'edss-banner',gateDetail);node('strong',g.id+' · '+g.name,'',pane);
    small(pane,'진입: '+g.entry);small(pane,'완료 기준: '+g.completion);small(pane,'산출물: '+g.output);small(pane,'미충족 대응: '+g.onFailure);if(g.feedback.length)small(pane,'피드백: '+g.feedback.join(' / '));
    const ev=state.gateEvidence[g.id],form=recordForm(pane,'gate:'+g.id,'Gate 검토 근거',ev?.text||'');
    const ctrl=node('div',null,'edss-flex',pane);button(ctrl,'Gate 검토 상태 기록',()=>{try{state.gateEvidence[g.id]=S.expertRecord(state,'gate:'+g.id,form.note.value);refresh();}catch(e){message(e.message,true);}});button(ctrl,'완료 기록 해제',()=>{delete state.gateEvidence[g.id];refresh();});
  }
  function renderTable(){
    tableBox.replaceChildren();let rows=priorities.filter(x=>{
      const m=M.get(x.id),r=evaluation.results.get(x.id),q=filters.q.trim().toLowerCase();
      return(!q||[m.id,m.name,m.englishName,m.purpose,m.principle,...m.limitations].join(' ').toLowerCase().includes(q))&&(filters.gate==='all'||m.gate===filters.gate)&&(filters.purpose==='all'||m.purposeTags.includes(filters.purpose))&&(filters.kamp==='all'||m.kampUsage.implementation===filters.kamp)&&(filters.relevance==='all'||m.purposeTags.includes(state.values.goal))&&(filters.status==='all'||r.status===filters.status)&&(filters.domain==='all'||m.domain===filters.domain)&&(filters.priority==='all'||x.priority===filters.priority)&&(filters.scope==='all'||filters.scope==='now'&&x.pathReady&&!x.waiting.length||filters.scope==='waiting'&&x.ready&&x.waiting.length);
    });
    if(filters.sort==='pipeline'){const ix=new Map(E.pipeline(state,evaluation).map((x,i)=>[x.id,i]));rows.sort((a,b)=>(ix.get(a.id)??9999)-(ix.get(b.id)??9999)||a.rank-b.rank);}
    if(filters.sort==='gate')rows.sort((a,b)=>M.get(a.id).gate.localeCompare(M.get(b.id).gate)||a.rank-b.rank);
    if(filters.sort==='name')rows.sort((a,b)=>M.get(a.id).name.localeCompare(M.get(b.id).name,'ko'));
    if(filters.sort==='status'){const rank=['ready','conditional','unknown','blocked','na'];rows.sort((a,b)=>rank.indexOf(evaluation.results.get(a.id).status)-rank.indexOf(evaluation.results.get(b.id).status));}
    filters.page=Math.min(filters.page,Math.max(0,Math.ceil(rows.length/CONFIG.pageSize)-1));const pageRows=rows.slice(filters.page*CONFIG.pageSize,(filters.page+1)*CONFIG.pageSize);
    const toolbar=node('div',null,'edss-flex edss-between',tableBox);small(toolbar,`표시 ${rows.length} / ${KB.methods.length}개 · 필수 충족률은 참고값이며 적용성을 대신하지 않습니다.`);
    const pages=node('div',null,'edss-flex',toolbar);const prev=button(pages,'이전',()=>{filters.page--;renderTable();});prev.disabled=filters.page<=0;small(pages,`${filters.page+1} / ${Math.max(1,Math.ceil(rows.length/CONFIG.pageSize))}`);const next=button(pages,'다음',()=>{filters.page++;renderTable();});next.disabled=(filters.page+1)*CONFIG.pageSize>=rows.length;
    const wrap=node('div',null,'edss-tablewrap',tableBox);const table=node('table',null,'',wrap);const head=node('thead',null,'',table);const h=node('tr',null,'',head);['방법 / 목적','분야 · Gate','적용성','우선순위 / 착수','필수 충족','부족한 조건·대안','해석 상한'].forEach(t=>node('th',t,'',h));const body=node('tbody',null,'',table);
    pageRows.forEach(x=>{
      const m=M.get(x.id),r=evaluation.results.get(x.id),row=node('tr',null,x.id===selected?'edss-selected':'',body);const td=node('td',null,'edss-method',row);small(td,m.id+(m.maturity==='추가 검토'?' · 추가 검토':''));button(td,m.name,()=>openDetail(m.id));small(td,m.purpose);
      const d=node('td',null,'',row);small(d,KB.domains.find(d=>d.id===m.domain).name);small(d,m.gate);
      badge(node('td',null,'',row),r.status);
      const p=node('td',x.priority,'',row);small(p,x.done?'완료 기록':x.reviewOnly?'계획·보류 기록':x.stale?'입력 변경 · 재확인':!x.ready?'보류':x.dependencyBlocked.length?'선행 조건 보류':x.waiting.length?'선행: '+x.waiting.join(', '):'착수 가능');p.title=x.reason;
      node('td',`${r.fulfilled}/${r.total}`,'edss-value',row);const gap=node('td',null,'',row);const names=[...new Set(r.unresolved.map(x=>C.get(x.rule.id)?.name).filter(Boolean))];small(gap,names.slice(0,2).join(' / ')+(names.length>2?' 외 '+(names.length-2)+'개':'')||'필수 미충족 없음');small(gap,'대안: '+(m.alternatives.join(', ')||'조건·가설 재검토'));const l=node('td','L'+m.interpretationLevel.ceiling,'',row);small(l,'가능 상한');
    });
    if(!pageRows.length)node('div','해당하는 방법이 없습니다. 검색·필터를 조정하세요.','edss-empty',wrap);
  }
  function openDetail(id){selected=id;renderDetail(id);renderTable();}
  function ruleLabel(r){
    const c=C.get(r.id),name=c?.name||M.get(r.id)?.name||r.id;
    if(r.op==='and'||r.op==='or')return '('+r.rules.map(ruleLabel).join(r.op==='and'?' AND ':' OR ')+')';
    if(r.op==='not')return 'NOT '+ruleLabel(r.rule);
    if(r.op==='if')return 'IF '+ruleLabel(r.when)+' → '+ruleLabel(r.then)+' / ELSE '+ruleLabel(r.else);
    if(r.op==='goal')return '목적: '+r.values.join(' / ');
    if(r.op==='const')return triText[r.value];
    return name+(r.op==='is'?' = '+triText[r.value]:r.op==='known'?' 확인':r.op==='method'?' 적용성 통과':r.op==='between'?` [${r.min}, ${r.max}]`:' '+({gt:'>',gte:'≥',lt:'<',lte:'≤',eq:'='}[r.op]||r.op)+' '+r.value);
  }
  function renderDetail(id){
    detailBox.replaceChildren();const m=M.get(id),r=evaluation.results.get(id),x=priorityMap.get(id);const p=node('section',null,'edss-panel edss-detail',detailBox);
    const line=node('div',null,'edss-flex edss-between',p);node('h3',m.id+' · '+m.name,'',line);button(line,'닫기',()=>{selected=null;detailBox.replaceChildren();renderTable();});const meta=node('div',null,'edss-flex',p);badge(meta,r.status);small(meta,m.gate+' · '+x.priority+' · '+m.maturity);
    node('p',m.purpose,'',p);const cols=node('div',null,'edss-grid-2',p),left=node('div',null,'',cols),right=node('div',null,'',cols);
    node('h4','원리·입력·적용 방법','',left);node('p',m.principle,'',left);small(left,'English: '+m.englishName+' · '+m.subdomain);small(left,'입력: '+(m.inputs.map(id=>C.get(id)?.name).join(', ')||'복합 전제의 상세 입력을 확인'));m.procedure.forEach((a,i)=>small(left,(i+1)+'. '+a));small(left,'산출물: '+m.outputs.join(' / '));small(left,'대상: '+m.analysisTarget);small(left,'Python: '+m.pythonDirection);
    node('h4','판정 근거','',right);small(right,'현재 입력에서는 '+(x.ready?'이 방법의 분석 수행을 검토할 수 있습니다.':'필수 제약·정보부터 확인해야 합니다.')+' 실제 수행·결론은 완료 기록과 증거로 구분하세요.');
    function draw(items,label){node('div',label,'edss-small',right);if(!items.length)small(right,'추가 조건 없음');for(const a of items){const d=node('div',null,'edss-rule edss-'+(a.value==='YES'?'ready':a.value==='NO'?'blocked':'unknown'),right);node('div',triText[a.value]+' · '+ruleLabel(a.rule),'',d);for(const leaf of flatten(a)){if(leaf.rule.id&&C.has(leaf.rule.id)){const c=C.get(leaf.rule.id);small(d,`${c.name}: ${triText[leaf.actual]||fmtOrText(leaf.actual)} · ${c.criteria}`);small(d,'기준 유형: '+c.evidenceLevel+' · 근거: '+c.source.join(', '));}}}}
    draw(r.required,'필수 조건');draw(r.recommended,'권장 조건');small(right,'우선순위 근거: '+x.reason);
    const lim=box(p,'해석·한계');small(lim,`가능 상한 L${m.interpretationLevel.ceiling}: ${KB.interpretationLevels[m.interpretationLevel.ceiling]}. 수행 전에는 결과가 존재하지 않습니다.`);m.limitations.forEach(t=>node('p',t,'',lim));small(lim,'잘못된 해석: '+m.wrongInterpretation);small(lim,'KAMP: '+m.kampExample);
    const deps=node('div',null,'edss-flex',p);small(deps,'선행:');if(!x.dependencies.length)small(deps,'없음');x.dependencies.forEach(id=>button(deps,id+' '+M.get(id).name,()=>openDetail(id)));if(m.dependencyAlternatives?.length)small(deps,'대체 선행 경로: '+m.dependencyAlternatives.map(a=>a.join(' OR ')).join('; '));small(deps,'대안:');if(!m.alternatives.length)small(deps,'조건·가설 재검토');m.alternatives.forEach(id=>button(deps,id+' '+M.get(id).name,()=>openDetail(id)));
    const links=node('div',null,'edss-flex',p);const path=state.noteLinks[id]||CONFIG.noteLinks[id]||m.knowledgeNote;
    button(links,'관련 노트 · '+path,()=>openNote(path));const edit=node('input',null,'',links);edit.type='text';edit.style.maxWidth='300px';edit.placeholder='연결할 기존 노트명 / 경로';edit.value=path;edit.setAttribute('aria-label','관련 노트 경로');button(links,'링크 경로 적용',()=>{state.noteLinks[id]=edit.value.trim();renderDetail(id);});
    const references=node('div',null,'',p);small(references,'참고 근거');for(const rid of m.references){const ref=KB.references.find(r=>r.id===rid);if(!ref)continue;const a=node('a',ref.title,'edss-small',references);a.style.display='block';if(ref.url.startsWith('https://')){a.href=ref.url;a.target='_blank';a.rel='noopener noreferrer';}else{a.href='#';a.addEventListener('click',ev=>{ev.preventDefault();openNote(ref.url.slice(6));});}small(references,ref.scope);}
    const ev=state.methodEvidence[id],form=recordForm(p,'method:'+id,'방법 완료 근거',ev?.text||'');const act=node('div',null,'edss-flex',p);button(act,'방법 검토 상태 기록',()=>{try{const rec=S.expertRecord(state,'method:'+id,form.note.value);if(rec.completed!==false&&!x.ready){message('필수 조건을 충족하지 못해 수행 완료로 기록할 수 없습니다. 계획·보류 상태를 선택하세요.',true);return;}state.methodEvidence[id]=rec;refresh();}catch(e){message(e.message,true);}});button(act,'완료 기록 해제',()=>{delete state.methodEvidence[id];refresh();});small(p,'계획·보류 선택은 수행 완료가 아닙니다. 공통 입력 변경 시 관련 기록을 재확인하세요.');
  }
  function flatten(r){return r.children?.length?r.children.flatMap(flatten):[r];}
  function fmtOrText(v){return v===null||v===undefined?'미확인':typeof v==='number'?fmt(v):String(v);}
  function openNote(path){
    try{const current=appContext?.workspace?.getActiveFile?.()?.path||'';const file=appContext?.metadataCache?.getFirstLinkpathDest?.(path,current);if(file){appContext.workspace.openLinkText(path,current,false);message('기존 노트를 열었습니다.');}else message('기존 노트를 찾지 못했습니다. 실제 노트명·경로를 입력하세요. 노트는 생성하지 않습니다.');}catch(e){message('노트 연결 확인: '+e.message,true);}
  }
  function renderGaps(){
    gapsBox.querySelectorAll('.edss-gap-output').forEach(x=>x.remove());const div=node('div',null,'edss-gap-output',gapsBox);const gs=E.gaps(state,evaluation);const ul=node('ul',null,'edss-list',div);
    gs.slice(0,8).forEach(x=>{const li=node('li',null,'',ul);node('strong',C.get(x.id).name,'',li);small(li,(x.status==='NO'?'미충족 · ':'미확인/해당없음 재검토 · ')+x.methods.length+'개 방법 · 필수 '+x.required.length+'개');small(li,C.get(x.id).description||C.get(x.id).criteria);});
    const ds=node('details',null,'',div);node('summary','전체 '+gs.length+'개 정보 보기','',ds);gs.forEach(x=>small(ds,C.get(x.id).name+' · 영향 '+x.methods.length+' · '+x.methods.join(', ')));
  }
  function renderLimits(){
    limitBox.querySelectorAll('.edss-limit-output').forEach(x=>x.remove());const div=node('div',null,'edss-limit-output',limitBox),v=state.values;const ul=node('ul',null,'edss-list',div);let list=['적용 가능 판정과 실제 수행 완료, 검증된 결론은 별도입니다.'];
    if(v.raw_waveform!=='YES')list.push('원시 파형 미확인/미제공: 저장 트렌드 주파수와 실제 기계진동 주파수를 구별하세요.');
    if(v.sensor_location!=='YES'||v.units_known!=='YES')list.push('센서 위치·단위가 미확인: 상부/하부·압력·힘·실제 에너지 결론을 제한합니다.');
    if(v.test_set!=='YES')list.push('독립 Test 미확보: 최종 일반화 검출 성능으로 보고할 수 없습니다.');
    if(v.enough_events!=='YES')list.push('독립 고장사건 충분성 미확인: 행 수가 많아도 고장 일반화 근거는 부족할 수 있습니다.');
    if(v.specs!=='YES')list.push('제품 규격이 미확보: Cp/Cpk에 관리한계를 대신 넣지 않습니다.');
    if(v.cause_validated!=='YES')list.push('물리 원인 미검증: 현재 패턴은 원인 후보와 추가 점검 설계에 사용합니다.');
    if(v.intervention_results!=='YES')list.push('개입 효과 미검증: 실제 개선이 확인되었다고 결론 내리지 않습니다.');
    if(v.online==='YES')list.push('온라인 목표: centered rolling·양방향 필터·완결 Cycle 대기 지연을 별도 평가하세요.');
    list.forEach(t=>node('li',t,'',ul));
  }
  function renderDomains(){
    domainBox.querySelectorAll('.edss-domain-output').forEach(x=>x.remove());const div=node('div',null,'edss-domain-output edss-grid',domainBox);
    for(const d of KB.domains){const ms=KB.methods.filter(m=>m.domain===d.id),b=node('div',null,'',div);small(b,d.name+' · '+ms.length+'개');const bar=node('div',null,'edss-bar',b);bar.setAttribute('role','img');const counts=[];for(const s of Object.keys(CONFIG.statusLabels)){const count=ms.filter(m=>evaluation.results.get(m.id).status===s).length;const span=node('span',null,'',bar);span.style.width=(100*count/ms.length)+'%';span.style.background='var(--ed-'+({ready:'green',conditional:'amber',unknown:'gray',blocked:'red',na:'gray'}[s])+')';span.title=statusText(s)+' '+count;counts.push(statusText(s)+' '+count);}bar.setAttribute('aria-label',counts.join(', '));small(b,counts.join(' / '));}
  }
  function renderCalculators(){
    calcBox.replaceChildren();const cal=E.calculate(state.values),grid=node('div',null,'edss-grid-2',calcBox);
    const sections=[['DSP 계산',cal.dsp,{fs:'저장 fs (Hz)',nyquist:'Nyquist (Hz)',recordDFT:'DFT 길이 N/fs (s)',span:'첫~끝 시간 (N−1)/fs (s)',grid:'원 기록 DFT 격자 (Hz)',paddedGrid:'Zero-padding 격자 (Hz)',cyclesObserved:'fmin 관측 주기 수',samplesPerCycle:'주기당 원 샘플 수',samplingRatio:'fs/fmax',requiredN:'목표 격자에 필요한 N',requiredT:'목표 격자에 필요한 N/fs (s)',rpmHz:'회전속도 (Hz)',orderHz:'관심 Order (Hz)',stftTime:'STFT 창 시간 (s)',stftGrid:'STFT 창 격자 (Hz)',stftHop:'STFT hop 시간 (s)',harmonicsInBand:'Nyquist 미만 하모닉 수'}],['1자유도 모델 계산',cal.vibration,{fn:'비감쇠 fn (Hz)',criticalDamping:'임계감쇠계수',zeta:'감쇠비 ζ',fd:'감쇠 fd (Hz)',frequencyRatio:'가진 주파수비 r',magnification:'변위 동적 확대계수',forceTransmissibility:'전달력 / 가진력',logDecrement:'로그감쇠율 δ',zetaFromDecay:'자유감쇠 기반 ζ'}],['통계 계산',cal.stats,{n:'계산 표본 수',mean:'평균',sd:'표본 표준편차',cv:'변동계수 (평균 절댓값 기준)',iqr:'IQR',z:'Z-score',normalFraction:'정상 비율',abnormalFraction:'이상 비율',imbalance:'정상/이상 행 비',effectiveN_AR1:'AR(1) 근사 유효 n',meanCI95:'평균 95% 정규근사 CI',effectD:'표준화 평균차 Cohen d'}],['SQC 계산',cal.sqc,{Cp:'Cp (within SD)',Cpk:'Cpk / 단측 Cpu·Cpl',Pp:'Pp (전체 SD)',Ppk:'Ppk / 단측 Ppu·Ppl',withinSD:'MRbar/1.128 (MR 길이2)',I_LCL:'I LCL',I_UCL:'I UCL',MR_UCL:'MR UCL',EWMA_LCL:'EWMA 시점 LCL',EWMA_UCL:'EWMA 시점 UCL',DPMO:'DPMO'}],['판정 가능 데이터 성능',cal.performance,{precision:'Precision',recall:'Recall (판정 가능 양성)',F1:'F1',specificity:'Specificity',FPR:'FPR',FNR:'FNR',accuracy:'Accuracy',coverage:'전체 판정 Coverage',positiveCoverage:'양성 판정 Coverage',confirmedYield:'전체 양성 확인 수율',recallBounds:'전체 양성 검출률 가능 범위',cycleCoverage:'Full Cycle 고유 행 Coverage',evaluable:'판정 가능 n',total:'전체 n'}]];
    const frac=new Set(['normalFraction','abnormalFraction','precision','recall','F1','specificity','FPR','FNR','accuracy','coverage','positiveCoverage','confirmedYield','cycleCoverage']);
    for(const [title,obj,labels]of sections){const p=box(grid,title),t=node('table',null,'',p),body=node('tbody',null,'',t);for(const [k,label]of Object.entries(labels)){const tr=node('tr',null,'',body);node('td',label,'',tr);node('td',Array.isArray(obj[k])?obj[k].map(x=>k==='recallBounds'?pct(x):fmt(x)).join(' ~ '):frac.has(k)?pct(obj[k]):fmt(obj[k]),'edss-value',tr);}
      if(title.startsWith('DSP')){small(p,'Δf=fs/N은 DFT 격자입니다. 두 근접 성분을 구별하는 능력은 창·SNR·기록시간에 의존하며 Zero-padding으로 실제 정보가 늘지 않습니다.');frequencySVG(p,cal.dsp);if(cal.dsp.harmonics.length)small(p,'하모닉: '+cal.dsp.harmonics.map(h=>h.order+'× '+fmt(h.hz)+'Hz'+(h.inBand?'':' (범위 밖)')).join(' / '));}
      if(title.startsWith('1자유도'))small(p,cal.vibration.modelConfirmed?'1자유도·선형·경계조건을 충족으로 입력했습니다. 모델 수치·단위·동정의 실제 타당성은 별도 검증 필요.':'가정한 선형 1자유도 모델의 수치 계산입니다. 실제 설비 파라미터로 확정하지 마세요. δ 계산은 자유감쇠·같은 방향 피크·점성감쇠 가정입니다.');
      if(title.startsWith('통계'))small(p,'평균 CI는 독립·정규근사가 충족으로 입력된 경우의 1.96 정규근사입니다. 작은 표본은 t/정확·블록 CI 검토. AR(1) 유효 n은 정상·AR(1) 근사에서만 참고. '+(cal.stats.sampleError||''));
      if(title.startsWith('SQC'))small(p,'Cp/Cpk는 안정·정규·MSA·독립 충족과 within SD 필요. Pp/Ppk는 관측기간 기술치이며 불안정 공정의 미래 보증이 아닙니다. I/EWMA 한계는 Phase I·같은 상태·독립이 확인된 경우만 표시.');
      if(title.startsWith('판정')){small(p,'미평가 양성은 FN에 합치지 않습니다. 전체 양성 확인 수율=TP/(TP+FN+미평가 양성); 검출률 가능 범위는 미평가가 모두 음성/양성 판정일 극단입니다.');const b=node('div',null,'edss-bar',p);if(cal.performance.coverage!==null){const span=node('span',null,'',b);span.style.width=(100*cal.performance.coverage)+'%';span.style.background='var(--ed-gray)';}small(p,'막대: 전체 데이터 중 판정 가능한 비율 (입력값 기반)');}
    }
  }
  function frequencySVG(parent,d){
    if(d.nyquist===null)return;const ns='http://www.w3.org/2000/svg',svg=doc.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 460 75');svg.setAttribute('role','img');svg.setAttribute('aria-label','저장 신호 Nyquist와 목표 주파수 비교');
    const max=Math.max(d.nyquist,state.values.fmax||0)*1.15,x=v=>30+v/max*400;
    function el(tag,attrs,text){const e=doc.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))e.setAttribute(k,v);if(text)e.textContent=text;svg.append(e);}
    el('line',{x1:30,x2:430,y1:30,y2:30,stroke:'var(--ed-line)','stroke-width':6});el('line',{x1:30,x2:x(d.nyquist),y1:30,y2:30,stroke:'var(--ed-gray)','stroke-width':6});el('text',{x:30,y:56,fill:'var(--ed-muted)','font-size':10},'0');el('text',{x:x(d.nyquist),y:16,fill:'var(--ed-muted)','font-size':10,'text-anchor':'middle'},'Nyquist '+fmt(d.nyquist)+' Hz');
    if(state.values.fmax){el('circle',{cx:x(state.values.fmax),cy:30,r:5,fill:state.values.fmax<d.nyquist?'var(--ed-green)':'var(--ed-red)'});el('text',{x:x(state.values.fmax),y:62,fill:'var(--ed-fg)','font-size':10,'text-anchor':'middle'},'목표 '+fmt(state.values.fmax)+' Hz');}parent.append(svg);small(parent,'저장 데이터 기준. 원 센서 유효 대역·anti-aliasing·물리 해석 가능성과 별도입니다.');
  }
  function renderEngineering(){
    engineeringBox.querySelectorAll('.edss-engineering-output').forEach(x=>x.remove());const div=node('div',null,'edss-engineering-output',engineeringBox),wrap=node('div',null,'edss-tablewrap',div),t=node('table',null,'',wrap),head=node('thead',null,'',t),r=node('tr',null,'',head);['상태 분기','확인할 증거','다음 조치'].forEach(x=>node('th',x,'',r));const b=node('tbody',null,'',t);KB.engineeringRoutes.forEach(x=>{const r=node('tr',null,'',b);[x.state,x.evidence,x.action].forEach(s=>node('td',s,'',r));});
  }
  E.validate();build();
  return {getState:()=>E.copy(state),getEvaluation:()=>evaluation,setState:s=>{state=E.importJSON(E.exportJSON(s));build();},refresh,root,destroy:()=>root.remove()};
}

const EDSS=createEDSS(KB);
mountEDSS(EDSS,dv.container,typeof app!=="undefined"?app:null);
```
