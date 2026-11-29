# ARCTURUS — ARC

**Analysis Routing Core · 아크투러스 · 분석 경로 결정 엔진**

v0.1.3-dev 개발 중 · Engineering Analysis Accelerator · 다음 단계: **Engine Independence & KAMP Engineering Validation**.

외부 LLM에서 확보한 데이터 설명과 공학 지식을 구조화하고, 실제 데이터 검사·검토된 속성·분석 전제와 연결해 반복적인 준비와 분석 경로 결정의 비용을 줄인다. 이번 단계는 검사·속성·작업 사본·이력의 기반을 구현했다. 본격 General EDA와 심화 Routing의 완성, 시간 절감 효과 또는 정식 릴리스를 뜻하지 않는다.

## 실행

현재 작업 폴더의 PowerShell에서는 다음 전체 경로 이동을 먼저 실행한다. 예전 ALT 터미널에서 `cd ARC`를 반복하지 않는다.

```powershell
Set-Location -LiteralPath "$env:USERPROFILE\Desktop\altair\ARC"
conda activate streamlitenv
python -m streamlit run ARC.py
```

Conda 초기화가 적용되지 않은 터미널에서는 기존 환경의 Python으로 직접 실행할 수 있다.

```powershell
& "$env:USERPROFILE\anaconda3\envs\streamlitenv\python.exe" -m streamlit run ARC.py
```

브라우저: http://localhost:8501 . 터미널을 닫으면 서버가 종료된다. 다른 위치에 복제한 프로젝트는 실제 ARC.py가 있는 폴더에서 실행한다. 신규 환경의 의존성은 requirements.txt를 따른다.

## 사용 흐름

1. **Data Manager**에 CSV 등록 → 자동 감사. 원본 파일의 프로젝트 보관 여부를 선택한다.
2. **Data Inspection → Data Quality**에서 검사 상태·Feature 구분·시간/순서의 미확인을 확인한다.
3. **Data Explorer**에서 컬럼·행 범위·값/범주/라벨·수치 범위·AND/OR 조건을 조회한다. 감사 항목을 선택하면 관련 행과 원본 레코드 ID를 볼 수 있다. 정렬·필터는 데이터 변경이 아니다.
4. **Attribute Mapping**에서 필요한 속성만 지정한다. 물리량·단위·역할·자료형·측정 조건은 독립적이며 UNKNOWN을 남겨도 검사를 진행한다. 복수 컬럼 일괄 적용과 출처·확인 상태·충돌 검토를 지원한다.
5. **AI Profile**에서 양식/Schema/프롬프트를 다운로드하거나 복사한다. 외부 AI의 JSON은 검증과 Preview 후 승인하여 적용한다. 이 화면은 API를 호출하지 않는다. 샘플과 문서의 외부 제공 여부는 각각 선택한다.
6. **Data Preparation**에서 행/컬럼 제외·이름/타입 변경·결측 처리·중복 제거·호환 단위 변환·지정값 수정을 Preview한 뒤 승인한다. Raw는 불변이며 Working 버전과 감사가 갱신된다.
7. **Operation History**에서 전후 통계·이력을 보고 데이터 Undo/원본 복원/속성 Undo를 수행한다. 왼쪽 **프로젝트 상태 저장**을 눌러 작업 사본·속성·이력을 저장하고 재실행 후 복원한다.

선택 조회 CSV와 작업 사본 CSV를 추출할 수 있다. 조회 CSV의 원본 위치는 함께 제공하는 provenance JSON으로 보존한다. 원본 레코드 번호(1부터)는 CSV의 논리적 레코드 위치이며 물리적 파일 줄 번호·DataFrame Index·사용자 Identifier와 다르다.

## 현재 범위와 제한

- CSV 파일 50 MB, 데이터 프레임 200만 행/512 MB 제한을 유지한다. GB급·분산 처리 범위가 아니다.
- 데이터 Undo 최근 10개, 같은 데이터 버전의 속성 Undo 최근 20개를 제공한다. 오래된 데이터 버전의 속성 Undo는 현재 Mapping에서 재검토한다.
- 자동 삭제·라벨 수정·구간 간 보간을 하지 않는다. 행 삭제 후 원본 위치의 단절도 구간 경계로 재검사한다.
- 범위/규격/관리 한계를 별도로 저장하며 호환 단위 변환 시 각각 변환한다. 미등록 단위는 저장·검토할 수 있지만 자동 변환하지 않는다.
- 기존 AI Index는 호환용으로 보존한다. 작업 사본에는 새 Attribute Profile을 사용한다. 이번 단계에 내부 LLM API 기능을 추가하지 않았다.
- [현재 상태](docs/STATUS.md)의 남은 General EDA·Evidence 기반 Routing·KPI·P1 기능을 완료 기능으로 해석하지 않는다.

## 문서

| 문서                                       | 내용                                       |
| ------------------------------------------ | ------------------------------------------ |
| [프로젝트 정의](docs/PROJECT_DEFINITION.md) | 현재 단계의 목적·역할·P0 완료 기준·HOLD |
| [로드맵](ROADMAP.md)                        | 기반 검증 이후 EDA·Routing·실증          |
| [구조와 계약](docs/ARCHITECTURE.md)         | Attribute·Working·Audit·후속 엔진 계약  |
| [AI Profile](docs/AI_INDEX.md)              | 외부 JSON·출처·검증·충돌 처리           |
| [개발 결과](docs/DEVELOPMENT_LOG.md)        | 구현/미구현·파일 변경·검증 보고          |
| [검증](docs/VALIDATION.md)                  | 실제 데이터 및 재현 명령·한계             |
| [변경 기록](CHANGELOG.md)                   | v0.1.2 Stable Development Release          |

현재 코드 경계는 ARC.py, app/, core/, data_engine/, engineering/, machine_learning/, knowledge/, tests/, docs/다. 과거 ALT 계보는 legacy/alt_history/, 이번 단계 전 ARC 사본과 요청 원문은 legacy/arc_history/before_inspection/에 보존했다. 원본 제조데이터·지식 Registry·Git 이력·버전 0.0.1은 유지한다.

## 브랜드 색상

- 샴페인 골드 기본 포인트: `#D5B77E`
- 강조/hover: `#E4C998`
- 어두운 배경: `#101216`
- 안내 및 상태 박스는 샴페인 골드 계열로 통일한다.
