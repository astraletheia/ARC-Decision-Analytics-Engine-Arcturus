# ARC Validation

버전 0.1.0 개발 기반의 이름·경로 전환 및 계승 기능 회귀를 검증한다. 과거 버전 검증은 legacy/alt_history/docs/에 보존하며 ARC의 신규 결과로 간주하지 않는다.

## 재현 명령

ARC 폴더에서 기존 streamlitenv 환경으로 실행한다.

```powershell
python -m unittest discover -s tests -p "test_*.py"
node tests/engine.cjs
python -m tests.validate_automatic_audit
```

실데이터 검증 스크립트는 상위 작업 폴더의 보유데이터셋/ 내 AI4I와 제조데이터분석/data/ 내 기존 KAMP CSV 4개가 필요하다. 없으면 해당 파일을 제공해야 하며 모의 데이터 통과로 대체하지 않는다.

기초 회귀가 통과하더라도 승인 전처리·전체 EDA 근거 통합·추천 KPI·물리적 타당성·고장 원인 정확도·실제 AI 호출·대용량 처리·전체 v0.1.0 릴리스 완료를 뜻하지 않는다.

## 2026-11-29 — 새 계보 전환 검증

| 검사 | 결과 | 근거·범위 |
|---|---|---|
| Python 회귀 | PASS, 72개 | 기존 68개 + ARC 정체성·보존·링크·미출시 상태 4개 |
| JS 엔진 | PASS, 자체 점검 12개 및 추가 단언 | tests/engine.cjs, 계층·조건·SPC 전제·검증 근거 연결 |
| JS 문법 | PASS | engine.js, dashboard.js, adapter.js |
| 실제 CSV | PASS, 5개 | AI4I 1개 + KAMP 관련 기존 CSV 4개 |
| 원본 불변 | PASS | CSV 입력 SHA-256 전후 일치, 외부 AI 호출 0회 |
| 과거 자산 보존 | PASS | 재정립 직전 82개 사본·이관 문서 해시, 이전 소스·Registry 동일성 |
| 현재 문서 링크 | PASS | README·로드맵·체인지로그·docs의 로컬 Markdown 링크 |
| 실제 Streamlit 런타임 | PASS, ready | ARC 제목·v0.1.0·아크투러스·개발 중 표시, 예외 없음 |
| HTML 내보내기 | PASS | ARC.py --export-html, ARC 이름·버전·JS 연결 토큰 검사 |

| 데이터 | 행 수 | 결과 |
|---|---:|---|
| ai4i2020.csv | 10,000 | PASS |
| press_data_normal.csv | 20,000 | PASS |
| outlier_data.csv | 600 | PASS |
| preprocessed_data.csv | 20,599 | PASS |
| 10_04_manifest_all.csv | 20,599 | PASS |

AI4I에서 Timestamp와 샘플링 주파수를 미확인으로 유지하고 일반 Feature는 6개, 전체/개별 고장 라벨 불일치 27건을 보존했다. 신뢰·의미를 확인한 라벨 설정 시 Mixed를 적용하며 불일치는 자동 수정하지 않는다. KAMP의 기존 행 수·구간·저장 주파수·구간 길이는 레거시 수치 기준과 대조했다. 동일 입력 재진입 시 재감사하지 않고 의미 설정 변경 시 수치 재스캔 없이 갱신한다.

수치 결과는 [v0.1.0-baseline.json](validation/v0.1.0-baseline.json), 런타임 확인은 [v0.1.0-runtime.json](validation/v0.1.0-runtime.json)에 저장했다. AppTest 및 agent API는 화면 동작·출력을 확인하며 브라우저의 픽셀 배치 검증은 포함하지 않는다. 테스트에서 발생하는 bare mode의 ScriptRunContext 안내는 테스트 환경의 기존 경고이며 실제 서버 로그에는 신규 경고·예외가 없었다.
