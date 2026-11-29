# Data Engine — 정통맨 담당

제조데이터 로딩·품질 감사·관측 단위·라벨 처리와 자동 감사 실행을 관리한다. UI와 공학/ML 알고리즘은 포함하지 않는다.

| 파일 | 현재 책임 |
|---|---|
| loader.py | CSV 읽기, 인코딩/구분자/파일 형식/크기 확인 |
| audit.py | 수치·품질·시간축·Segment 감사, Data Profile 생성 |
| semantics.py | 역할 후보·데이터 구조·라벨 감사·누수 제외 목록 |
| schema.py | 컬럼/Dataset 역할 어휘 |
| dataset_registration.py | 프로젝트별 Dataset 등록·중복 확인·재연결 |
| automatic_audit.py | 등록 직후 감사·결과 재사용·부분 갱신·오류 보존 |

새 코드는 이 경로를 import한다. 예: `from data_engine.loader import read_csv`, `from data_engine.automatic_audit import register_and_audit`.

`preprocessing.py`는 향후 실제 전처리가 필요할 때 추가한다. 현재 자동 삭제·보간·이상치 제거는 하지 않는다. 전처리 추가 시 원본 보존, 변경 내역/출처/파라미터, 별도 출력, 실제 데이터 검증을 제공한다.
