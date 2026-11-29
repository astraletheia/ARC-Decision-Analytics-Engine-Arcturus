# ARC Architecture & Data Contracts

ARC.py → app/dashboard.py → 기존 메뉴와 Data Inspection 하위 작업 공간. UI에는 계산/변환 알고리즘을 넣지 않는다. 기존 수치 감사 함수와 JS 지식 엔진을 재사용한다.

| 경로 | 책임 |
|---|---|
| data_engine/loader.py, dataset_registration.py | 원본 bytes·SHA-256·파서·등록 |
| data_engine/workspace.py | Raw 검증·Working 프레임·안정 행/컬럼 ID·JSON 저장 |
| data_engine/inspection.py | 조회 조건·검사 위치·역할별 REVIEW·Feature/관측 계약 |
| data_engine/preprocessing.py | Preview/승인·허용된 변환·전후 통계·Undo/복원·버전 |
| data_engine/audit.py, semantics.py, automatic_audit.py | 선행 수치 알고리즘·의미/라벨·재감사와 재사용 |
| core/attributes.py | Attribute Profile·Schema·claim·충돌·검증·프롬프트·후속 계약 |
| core/project_manager.py | 프로젝트별 Working·Undo·속성·이력 저장/복원 |
| core/audit_bridge.py | 최신 감사와 충돌 없는 확인 사실을 기존 조건으로 전달 |
| app/inspection_workspace.py | Quality / Explorer / Mapping / Profile / Preparation / History UI |
| knowledge/, legacy/*.js | 기존 지식·판단 규칙 (Registry 내용 보존) |
| engineering/, machine_learning/ | 후속 분석 경계, 미구현 알고리즘을 완성으로 표시하지 않음 |
| data_engine/eda.py | General EDA의 단변량·관계·그룹 기술통계 |
| engineering/features.py | 회전동력·온도차·회전 기본주파수 파생변수 |
| core/evidence.py | Evidence ID·버전·출처·계산 상태·Stale 계약 |
| core/decision.py, core/routing.py | Registry 규칙과 Evidence를 결합한 결정·경로 초안 |

## 데이터 계층과 식별

Raw bytes는 data.raw와 metadata.sha256으로 검증한다. Working은 frame, row_ids(원본 0-based 논리 레코드 위치), source_indexes, column_ids, version을 가진다. View는 프레임 사본의 조회이며 CSV 추출은 Derived다. Source row ID는 `원본 SHA-256:원본 위치`, 표시 레코드 번호는 위치+1이다. Index·사용자 Identifier는 별도 필드다. 컬럼 ID는 원본 해시와 원본 컬럼명으로 만들고 이름 변경 후 유지한다.

작업 버전은 적용/Undo/복원 시 증가한다. 삭제한 원본 위치의 단절은 추가 시간 구간 경계로 사용한다. 기존 Gap/중복/역전/설비 경계 정책을 유지하며 불연속 보간은 제공하지 않는다. 정렬은 View에만 적용한다.

## Attribute Profile 1.0

[JSON Schema](attribute_profile.schema.json)는 앱 버전 0.0.1과 독립적이다. 프로필은 identity(dataset_id, source_file, source_sha256, data_version), dataset_attributes, column_attributes(안정 컬럼 ID→이름/속성), information_sources, unknown_information, conflicts, version, created_at, updated_at으로 구성한다.

각 속성은 attribute_id, claims[], selected를 갖는다. claim은 value, verification_status, information_source, evidence, description, updated_at을 가진다. 수치 미확인은 null+UNKNOWN이다. 의미·역할·자료형·단위·통계 유형·척도·물리 범위·규격/관리 한계·센서/라벨 조건은 독립 속성이다. 사용자 정의 속성도 같은 계약을 따른다.

자동/AI/사용자/계산 주장을 함께 보존한다. Import의 COMPUTED·DOCUMENT_VERIFIED 주장은 AI_CANDIDATE로 취급하며 기존 확인값을 덮어쓰지 않는다. 상충하면 confirmed fact로 전달하지 않는다. 사용자 검토로 현재 주장을 선택해도 이후 새 상충 근거가 들어오면 충돌을 다시 연다. 문서 검증은 근거 입력과 실제 검토 확인이 필요하다.

Profile의 실제 컬럼·ID·해시·버전·타입·물리량/등록 단위 정합성은 JSON Schema 외에도 런타임에서 검사한다. 미등록 단위는 검토 대상으로 남기고 변환하지 않는다. 물리 허용 범위, 공정 규격, 관리 한계를 구별하며 단위 변환 시 각각 변환한다. Timestamp 수치 단위 변환은 감사 단위도 갱신한다.

## 승인·저장·무효화

Preview에는 입력 데이터/속성 버전·내용 해시·작업·전후 통계가 포함된다. 승인 적용 시 작업을 다시 계산하고 Preview 이후 변경을 거부한다. 새 Preview는 새 승인 체크를 요구한다. Operation History에는 ID·종류·대상 원본 행/컬럼·조건/파라미터·이유·시각·전후 버전·규모·통계·상태를 기록한다.

데이터 Undo 최근 10개, 동일 데이터 버전의 속성 Undo 최근 20개를 제공한다. 이력은 삭제하지 않는다. 프로젝트 저장은 Working 프레임과 Undo 사본·속성·이력을 JSON으로 저장한다. null/무한대/nullable dtype을 명시적으로 인코딩하며 pickle/eval을 사용하지 않는다. 별도 원본 CSV는 등록 시 보관을 선택했을 때 저장하며 복원 시 해시를 검증한다. 원본 bytes가 없으면 작업 사본으로 분석은 가능하지만 Raw 조회/복원에는 재연결이 필요하다.

변경 시 Audit는 재계산하거나 의미만 갱신하고, EDA/Decision/Evidence는 stale로 표시한다. stale 감사는 조건 브리지가 거부한다. 동일 데이터·속성·설정의 결과만 재사용한다.

## 후속 분석 전달

analysis_contract는 원본 SHA·데이터/속성 버전·안정 컬럼/원본 행 위치·Attribute Profile·Feature 집합·검사 상태·관측 구조·Evidence 필드 계약·Decision 필드 계약을 전달한다. 현재 Registry는 보존하고, 검토된 공통 센서 위치/방향/단위/취득 주파수/anti-alias/sync만 기존 조건으로 연결한다. AI 후보·충돌·UNKNOWN은 충족된 전제로 승격하지 않는다.

Feature 집합은 descriptive_analysis_columns, feature_candidates, confirmed_features, excluded_features, target_labels, auxiliary_labels, unresolved_columns로 구분한다. 미확인 수치 변수도 제한 기술통계에 포함하지만 모델 입력 확정은 별도다. 추천 가능 방법과 실제 등록 실행 모듈은 구분한다. Evidence/Decision의 완전한 저장 UI·검색·자동 추천 우선순위는 후속 범위다.
