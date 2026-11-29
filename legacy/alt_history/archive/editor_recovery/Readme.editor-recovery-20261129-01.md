# ALT : 제조설비 데이터 분석 및 의사결정 지원 시스템

**개인 엔지니어링 프로젝트 | Python, Streamlit, SciPy, pandas, Git**

- 기계진동학, DSP, 통계적 품질관리 기반의 제조설비 데이터 분석 플랫폼 설계 및 개발
- 분석 방법론 180개 및 전제 조건 259개를 구조화한 규칙 기반 의사결정 시스템 구축
- 제조데이터 CSV 입력 기반 데이터 품질, 샘플링 주파수, 시간 단절 및 연속 구간 자동 분석
- 분석 전제 조건에 따른 방법론 선택 및 Python 분석 모듈 실행 자동화
- 복수 제조데이터 적용을 통한 분석 재사용성 및 결과 신뢰성 검증
- 모듈화, 버전관리 및 회귀 테스트를 통한 시스템 유지보수 체계 구축


ALT/
│
├── ALT.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── app/                       # 사용자 인터페이스
│   ├── overview.py
│   ├── data_manager.py
│   ├── decision.py
│   ├── analysis.py
│   ├── knowledge.py
│   └── validation.py
│
├── core/                      # 핵심 판단 엔진
│   ├── rule_engine.py
│   ├── workflow_engine.py
│   ├── analysis_runner.py
│   ├── result_engine.py
│   └── project_manager.py
│
├── knowledge/                 # 전공지식 및 판단 규칙
│   ├── conditions.json
│   ├── mechanical_vibration.json
│   ├── dsp.json
│   ├── statistics.json
│   ├── sqc.json
│   ├── six_sigma.json
│   ├── machine_learning.json
│   └── workflows.json
│
├── analysis/                  # 실제 분석 알고리즘
│   ├── data_quality/
│   ├── preprocessing/
│   ├── mechanical_vibration/
│   ├── dsp/
│   ├── statistics/
│   ├── sqc/
│   ├── machine_learning/
│   └── kamp/
│
├── projects/                  # 프로젝트별 데이터 및 결과
│   ├── KAMP/
│   └── Project_Template/
│
├── tests/                     # 코드 검증
│
├── docs/                      # 시스템 문서
│
└── archive/                   # 이전 버전 보존
    ├── ALT_V1.2.1.md
    ├── ALT_V2.0.0.md
    └── ALT_V2.0.0.py
