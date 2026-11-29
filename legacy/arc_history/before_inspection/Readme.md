# ARC — Analysis Routing Core

**아크투러스 · 분석 경로 결정 엔진 · v0.1.0 개발 중**

데이터 특성과 실제 분석 근거를 바탕으로 적절한 분석 경로를 결정한다. 제조데이터를 읽은 뒤 무엇을 분석해야 하는지 결정하는 데 드는 시간과 시행착오를 줄이는 것이 목적이다.

v0.1.0은 새로운 계보의 첫 개발 목표다. 현재 코드는 선행 프로토타입의 감사·매핑·조건 판단 기능을 재사용한 개발 기반이며, 전체 EDA와 근거 기반 추천의 완성 또는 정식 출시를 뜻하지 않는다.

## 시작하기

PowerShell에서 프로젝트 폴더로 이동한 뒤 실행한다. `streamlitenv` 환경이 이미 준비되어 있다면:

```powershell
conda activate streamlitenv
cd ARC
python -m streamlit run ARC.py
```

현재 위치가 이미 ARC라면 `cd ARC`는 생략한다. 브라우저에서 http://localhost:8501 에 접속한다. 터미널을 닫으면 서버도 종료된다. `conda`를 찾지 못하면 기존 환경의 python.exe 전체 경로로 `-m streamlit run ARC.py`를 실행하거나 Anaconda Prompt에서 위 명령을 실행한다. 기본 환경 설치는 `python -m pip install -r requirements.txt`를 사용한다.

1. 왼쪽에서 프로젝트를 선택하고 Data Manager에 CSV를 등록한다.
2. 자동 감사 결과에서 식별자·목표/보조 라벨·시간·단위를 검토하고 확인한다.
3. 시간 정보가 없으면 행 순서를 시간으로 간주하지 않는다. 모르는 의미는 Unknown으로 둔다.
4. 기존 규칙 기반 분석 후보는 전제와 미확인 정보를 확인하며 사용한다. 추천은 원인 확정이 아니다.

## 범위와 문서

| 문서 | 용도 |
|---|---|
| [프로젝트 정의](docs/PROJECT_DEFINITION.md) | 문제·v0.1.0 목표·검증 기준·제약 |
| [현재 상태](docs/STATUS.md) | 구현 기반과 남은 목표 구분 |
| [로드맵](ROADMAP.md) | M0~M6 개발·실증 순서 |
| [구조](docs/ARCHITECTURE.md) | 코드 경계와 분석 흐름 |
| [검증](docs/VALIDATION.md) | ARC 계보의 검증 결과와 한계 |
| [변경 기록](CHANGELOG.md) | 새 계보의 변경만 관리 |
| [레거시](legacy/alt_history/README.md) | 과거 버전·원문·해시 보존 |

원본 제조데이터를 변경하지 않는다. AI는 선택적으로 인덱스 해석 JSON을 제안하고 내부 검증 후 사용자 확인을 거친다. 분석 계산·전제 판단은 내부 시스템이 수행한다. 고급 DSP·ML·대용량 인프라는 이번 명칭 전환에서 추가하지 않았다.

```text
ARC/
  ARC.py                  # 실행 진입점
  core/                   # 공통 계약·상태·판단 연결
  data_engine/            # CSV 로더·등록·감사·의미 분류
  engineering/            # 공학 분석 확장 영역
  machine_learning/       # 후속 ML 확장 영역
  knowledge/              # 지식 Registry·규칙
  app/                    # Streamlit 화면·보고서
  legacy/                 # 재사용 JS 엔진 및 alt_history 보존
  tests/                  # 회귀·실데이터 검증
  docs/                   # 현재 정의·기록·검증
  projects/               # 로컬 사용자 데이터·결과 (공개 금지)
```
