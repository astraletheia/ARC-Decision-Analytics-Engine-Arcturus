# ALT 파일 관리 및 담당 경계 — V2.2.5

```text
ALT/
├── ALT.py                   # 공동: 단일 실행 진입점
├── core/                    # 공동: 프로젝트·공통 계약·AI/판단 연결
│   ├── registry_loader.py
│   ├── project_manager.py
│   ├── serialization.py
│   ├── index_interpretation.py
│   ├── ai_index_client.py
│   ├── audit_bridge.py
│   ├── analysis_runner.py
│   └── ...                  # 구 데이터 경로 호환 파일
├── data_engine/             # 정통맨: 실제 구현된 데이터 처리
│   ├── loader.py
│   ├── audit.py
│   ├── semantics.py
│   ├── schema.py
│   ├── dataset_registration.py
│   └── automatic_audit.py
├── engineering/             # 기계맨: 공학 분석 계획·개발 규칙
├── machine_learning/        # 정통맨 주도: 모델/검증 계획·개발 규칙
├── knowledge/               # 기계맨 주도: 기존 지식 보존
├── app/                     # 공동: Streamlit 화면
├── legacy/                  # 공동: 기존 JS 판단 엔진
├── analysis/data_quality/   # 구 import 호환만 유지
├── projects/                # 사용자 데이터/결과, Git 제외
├── tests/                   # 공동
├── docs/                    # 공동
├── tools/                   # 선택 실행 도구
└── archive/
    ├── v2.0.0/              # 최초 원본
    ├── v2.2.4/              # 이번 이관 전 Python 소스 스냅샷
    ├── migrations/          # 일회성 이관 기록
    └── editor_recovery/     # 편집기/디스크 README 복구 사본
```

## 사용자 제안 구조와의 관계

engineering의 vibration.py/fft.py/psd.py/cycle.py/spc.py, data_engine/preprocessing.py, machine_learning/baseline.py/validation.py는 아직 실제 알고리즘이 없다. 각 담당 README에 Planned로 명시하고 실제 분석 필요와 검증 데이터를 확보했을 때 작성한다. 기존 데이터 감사와 UI를 옮기면서 고급 분석을 새로 구현한 것으로 표시하지 않는다.

app/·legacy/·projects/는 기존 기능에 필요하므로 유지한다. 파일 구조 변경으로 실행 방식이나 사용자 데이터를 바꾸지 않는다.

## 경로 이관

| 이전 | 새 기준 경로 |
|---|---|
| analysis/data_quality/audit.py의 CSV 로더 | data_engine/loader.py |
| analysis/data_quality/audit.py의 감사 | data_engine/audit.py |
| analysis/data_quality/audit.py의 역할 상수 | data_engine/schema.py |
| analysis/data_quality/audit.py의 safe_json | core/serialization.py |
| analysis/data_quality/semantics.py | data_engine/semantics.py |
| core/dataset_registration.py | data_engine/dataset_registration.py |
| core/automatic_audit.py | data_engine/automatic_audit.py |
| refactor.py, upgrade_v21.py | archive/migrations/v2.1.0/ |
| Readme.*-recovery-20261129-01.md | archive/editor_recovery/ |

옛 데이터 모듈은 새 함수를 그대로 재노출하는 얇은 호환 계층이다. 기능을 복제하지 않는다. app/core/tests의 실제 호출과 테스트 patch 대상은 새 경로로 갱신했다. 신규 코드는 호환 경로를 사용하지 않는다.

archive/v2.2.4/manifest.json은 이관 전 Python 소스 31개의 경로·SHA-256을 기록한다. 이는 영향받는 소스 스냅샷이며 사용자 데이터·지식·환경 전체 백업을 의미하지 않는다. 이동한 사본/스크립트의 전후 해시는 archive/migrations/reorganization_v2.2.5.json에 기록했다.

## 협업 규칙

- core 입출력 계약 변경은 영향을 받는 담당 폴더·테스트·문서를 함께 갱신한다.
- 계산은 담당 패키지에, 화면은 app/에, 판단 규칙은 knowledge/와 기존 엔진에 둔다.
- 새 분석 모듈은 core.analysis_runner에 명시적으로 등록한다. 파일명만으로 임의 실행하지 않는다.
- 공동 검증은 `python -m unittest discover -s tests -v`와 실제 데이터 회귀로 수행한다.
- 이관 스크립트는 보존 기록이다. archive/migrations/v2.1.0의 스크립트는 과거 위치를 전제로 하므로 실행하지 않는다. tools/reorganize_v225.py도 재실행을 거부한다.

실행 명령은 `python -m streamlit run ALT.py`로 유지한다.
