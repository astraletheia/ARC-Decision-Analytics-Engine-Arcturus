# ARC-EXP-001 v0.1.2-dev 결과

## 실행 메타데이터

- Application Version: 0.1.2-dev
- Branch: release/0.1.2
- Base Commit: 4b405f3aab0bf40d2c2621a84b1515accd15b3bb
- Dataset: AI4I 2020
- Source SHA-256: dc6630cd9b1f0f853922fad78a1b6436570d3f1ec863f1dd5c4340ac56bc8a8e
- Registry: 180 methods / 259 conditions
- Execution Date: 2026-11-29

## 구현 상태

AI4I 실증은 사전 지정 Method ID 없이 전체 Registry를 탐색한다. D06과 D07 후보는 데이터 구조와 Evidence를 기반으로 발견되며, D06은 RECOMMENDED이고 D07은 Timestamp가 없더라도 정적 운전영역 후보로 CONDITIONAL이다.

V06과 S14는 시간축·원파형·취득 주파수 전제가 없어 BLOCKED이다. S15는 필터 유효성과 구간 정보 부족으로 UNKNOWN이다.

## 검증된 개선

- Method Discovery가 전체 Registry 후보와 제외 근거를 기록한다.
- Evidence Matching이 Evidence Type과 물리량을 기준으로 방법 후보를 연결한다.
- Blind Context는 라벨·보조 라벨·정상·고장 건수와 라벨 기반 Evidence를 분리한다.
- 독립 검증은 허용 오차 이내 수치에 PASS를 반환하고 초과 또는 누락 시 FAIL 또는 종료 코드 2를 반환한다.
- Next Action은 대상 컬럼과 차단/미확인 조건을 반영한 구체적 행동을 생성한다.

## 미검증 영역

- 추천 precision/recall은 독립 적합 방법론 기준 목록이 없어 측정하지 않았다.
- 고장 원인 가설은 별도 공학 검증 전까지 확정하지 않는다.
- 제품 유형별 효과 검정의 관측 독립성, P-value와 잔차 전제를 추가 검증해야 한다.
- 전체 180개 방법론의 실행 모듈 존재 여부와 실제 실행 가능성은 별도 검증 범위다.
