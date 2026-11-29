# ARC 현재 상태

2026-11-29 · v0.2.0 확정 · Engineering Intelligence.

| 영역 | 현재 구현 | 남은 범위 |
|---|---|---|
| CSV/자동 감사 | 기존 로더·등록·감사·재사용 유지 | 새로운 데이터 사례 지속 검증 |
| Data Explorer | 검색·필터·AND/OR·정렬·표시 범위·감사 위치·CSV/위치 추출 | GB급 처리 제외 |
| Attribute Registry | Dataset/Column/Signal/Label·사용자 정의·일괄 편집·출처/상태·충돌·UNKNOWN | 문헌 전문 검색 제외 |
| External Profile | 양식/Schema/프롬프트·검증·Preview·승인·Export | 외부 AI의 의미 정확도는 자동 보장하지 않음 |
| Data Preparation | 승인 작업 사본·행/컬럼/타입/결측/단위/지정값·이력·재감사 | 보간·모델용 fit/transform 제외 |
| 복원·보존 | Raw 불변·데이터/속성 Undo·원본 복원·프로젝트 저장/복원 | Undo 개수 제한, 원본 재연결 필요할 수 있음 |
| 감사 개선 | 상태·검토 목록·역할별 검사·Feature 목록·시간/순서 독립 | P1 센서/물리 추가 검사는 후속 |
| 후속 연결 | 버전·행/컬럼 ID·Attribute/Audit·검토 사실을 전달하는 계약 | 실제 Evidence/Decision Registry 완전 UI 제외 |
| General EDA | 단변량 통계·히스토그램·Pearson/Spearman 관계·그룹 기술통계 구현 | 표준 Evidence UI 및 실데이터 확정 검증 후속 |
| Physical Features | 회전동력·온도차·회전 기본주파수 합성 검증 구현 | 속성 기반 자동 컬럼 대응·Derived 저장 후속 |
| Evidence/Decision/Routing | Evidence/Stale 계약·규칙 기반 Decision·Route 우선순위 초안 구현 | 프로젝트 영속화·완전 Trace UI·실데이터 추천 검증 후속 |
| Routing | 기존 조건 JS 엔진과 Python 규칙 초안 재사용 | AI4I/KAMP에서 추천 적합성 측정 후속 |
| 공학 분석/ML | 확장 경계 유지 | 고급 실행·학습은 HOLD/후속 |
| KPI | 작업·속성 시각/이유/버전 기록 기반 | 수동 비교·추천 품질·시간 절감 미측정 |

AUDIT-002에서 복합 규칙 Trace, Evidence Identity, 선언형 매칭 규칙, UI Evidence 연동을 보강했다. Blind Working Dataset 전수 재실행과 추천 precision/recall은 미완료다.
AUDIT-003에서 복합 규칙의 Aggregate/Leaf 판단을 분리하고 모든 Evidence Track의 대상 컬럼 ID 검사를 적용했다.

## v0.2.0 LAW 원시 데이터 경계

`practice_data/`는 본격 실증용 LAW 원시 데이터이다. 현재 릴리스에서 원본 파일을 수정·등록·전처리하거나 Git에 추적하지 않는다.

실제 실증은 v0.2.1 이후 원시 데이터 파이프라인과 Approved Working Dataset을 통해 시작한다.

이번 P0 기반 기능의 구현·검증과 전체 첫 릴리스의 완료를 구분한다. 결과는 [VALIDATION](VALIDATION.md)에 기록한다.

## 전체 릴리스의 남은 통과 기준

- [ ] 핵심 General EDA의 전제별 실행/보류 및 표준 근거
- [ ] Registry·실제 근거·추천 우선순위·한계·다음 행동 통합
- [ ] AI4I 라벨 공개/비공개 평가 및 현장 데이터에서 추천 품질 측정
- [ ] 수동 대비 KPI·일반화 한계·협업 시연
- [ ] 사용자 검토 후 릴리스 산출물 확정
