# ARC Data Engine

| 파일 | 책임 |
|---|---|
| loader.py | 기존 CSV 인코딩·로딩 |
| dataset_registration.py | 원본 SHA·등록·재연결 |
| workspace.py | 불변 Raw와 버전 Working·안정 행/컬럼 ID·프레임 저장 |
| inspection.py | 조회·역할별 검사·검사 위치·Feature/관측 계약 |
| preprocessing.py | 승인 Preview/적용·결측/중복/타입/단위/제외/수정·Undo |
| audit.py / semantics.py | 기존 수치 감사·역할 후보·라벨·시간 의미 |
| automatic_audit.py | 작업 버전·속성·설정별 재감사/재사용·후속 facts |
| schema.py | 호환 역할과 새 Feature/Group/Ignore 역할 |
| eda.py | 단변량 통계·히스토그램·Pearson/Spearman 관계·범주형 빈도·그룹 기술통계 |

UI는 app/, Attribute 계약은 core/attributes.py에 둔다. 기존 analysis/data_quality/와 core의 옛 데이터 모듈은 호환 import다. 원본을 수정하지 않고 조회/Working/Derived를 구분한다. Timestamp가 없다고 순서 독립성을 확정하지 않으며 센서 취득 빈도를 저장 간격에서 추정하지 않는다. 전처리는 탐색용이며 ML용 통계 적합·변환 파이프라인은 후속 범위다.
