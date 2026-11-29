# ARC Data Engine

loader.py는 CSV 인코딩·로딩, dataset_registration.py는 등록, audit.py는 수치 감사, semantics.py는 역할·구조·라벨 해석, automatic_audit.py는 재사용·자동 실행을 담당한다. schema.py는 공통 분류 계약이다. 현재 구현과 확장 범위는 ../docs/STATUS.md를 따른다.

전처리 모듈은 향후 승인 기반 작업 사본·원본 불변·변경 이력을 구현할 때 추가한다. 시간 없는 데이터의 행 순서를 샘플링 주파수로 변환하지 않는다. 의미 미확인과 적용 불가를 구분한다. 기존 core 및 analysis 경로는 호환용이다.

개인 주도 개발 중이며 정통맨 중심 담당 배정은 v0.1.0 시연 후 협업 시 검토할 제안이다.
