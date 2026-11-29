# ARC Architecture

목표 흐름은 CSV → 사용자 확인 Mapping → Audit → 승인 기반 전처리 → 핵심 EDA → 표준 근거 → Registry → 분석 경로 추천이다. 현재 실행 기반은 CSV·Mapping·Audit·기초 시각화·선행 조건 판단이며 나머지는 [STATUS](STATUS.md)를 따른다.

| 경로 | 책임 | 상태 |
|---|---|---|
| ARC.py | Streamlit 및 기존 HTML/HTTP 실행 진입점 | 사용 |
| app/ | 화면·사용자 확인·Markdown 보고서 | 사용 |
| core/ | 공통 계약·상태·저장·AI 명세 검증·판단 연결 | 사용 |
| data_engine/ | 로더·등록·자동 감사·라벨·구조·의미 분류 | 사용 |
| engineering/ | 공학 분석 알고리즘 | 확장 예정 |
| machine_learning/ | 기준 모델·데이터 분할·평가 | 후속 예정 |
| knowledge/ | 원본 지식 Registry·조건 규칙·출처 | 선행 자산 재사용 |
| legacy/ | 현재 재사용하는 JS 엔진·화면 연결 | 사용, 역사 보관과 구분 |
| legacy/alt_history/ | 이전 소스·문서·검증·정의 원문 | 실행 대상 아님 |
| analysis/data_quality/ 및 core의 옛 데이터 모듈 | canonical data_engine으로 전달하는 호환 import | 신규 기능 추가 금지 |

CSV 수치 감사와 의미 설정 변경을 분리하여 동일 입력의 반복 재계산을 피한다. 해시·설정·역할·버전·프로젝트/데이터셋을 기준으로 결과를 격리한다. 데이터 의미를 바꾸면 이전 결과를 무조건 유효하다고 보지 않는다. 원본은 불변이고 미확인은 Unknown이다.

현재는 개인 주도 개발이다. 기존 폴더 경계는 유지하지만 협업 담당 확정·권한 부여로 해석하지 않는다. v0.1.0 시연 이후 역할을 합의한다.
