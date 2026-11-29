from pathlib import Path
root=Path(__file__).resolve().parent/'ARC'
documents={
'Readme.md':'''# ARC — Analysis Routing Core

**아크투러스 · 분석 경로 결정 엔진 · v0.1.0 개발 중**

데이터 특성과 실제 분석 근거를 바탕으로 적절한 분석 경로를 결정한다. 제조데이터를 읽은 뒤 무엇을 분석해야 하는지 결정하는 데 드는 시간과 시행착오를 줄이는 것이 목적이다.

v0.1.0은 새로운 계보의 첫 개발 목표다. 현재 코드는 선행 프로토타입의 감사·매핑·조건 판단 기능을 재사용한 개발 기반이며, 전체 EDA와 근거 기반 추천의 완성 또는 정식 출시를 뜻하지 않는다.

## 시작하기

PowerShell에서 프로젝트 폴더로 이동한 뒤 실행한다. `streamlitenv` 환경이 이미 준비되어 있다면:

```powershell
conda activate streamlitenv
cd ARC
python -m streamlit run ARC.py
```

현재 위치가 이미 ARC라면 `cd ARC`는 생략한다. 브라우저에서 http://localhost:8501 에 접속한다. 터미널을 닫으면 서버도 종료된다. `conda`를 찾지 못하면 기존 환경의 python.exe 전체 경로로 `-m streamlit run ARC.py`를 실행하거나 Anaconda Prompt에서 위 명령을 실행한다. 기본 환경 설치는 `python -m pip install -r requirements.txt`를 사용한다.

1. 왼쪽에서 프로젝트를 선택하고 Data Manager에 CSV를 등록한다.
2. 자동 감사 결과에서 식별자·목표/보조 라벨·시간·단위를 검토하고 확인한다.
3. 시간 정보가 없으면 행 순서를 시간으로 간주하지 않는다. 모르는 의미는 Unknown으로 둔다.
4. 기존 규칙 기반 분석 후보는 전제와 미확인 정보를 확인하며 사용한다. 추천은 원인 확정이 아니다.

## 범위와 문서

| 문서 | 용도 |
|---|---|
| [프로젝트 정의](docs/PROJECT_DEFINITION.md) | 문제·v0.1.0 목표·검증 기준·제약 |
| [현재 상태](docs/STATUS.md) | 구현 기반과 남은 목표 구분 |
| [로드맵](ROADMAP.md) | M0~M6 개발·실증 순서 |
| [구조](docs/ARCHITECTURE.md) | 코드 경계와 분석 흐름 |
| [검증](docs/VALIDATION.md) | ARC 계보의 검증 결과와 한계 |
| [변경 기록](CHANGELOG.md) | 새 계보의 변경만 관리 |
| [레거시](legacy/alt_history/README.md) | 과거 버전·원문·해시 보존 |

원본 제조데이터를 변경하지 않는다. AI는 선택적으로 인덱스 해석 JSON을 제안하고 내부 검증 후 사용자 확인을 거친다. 분석 계산·전제 판단은 내부 시스템이 수행한다. 고급 DSP·ML·대용량 인프라는 이번 명칭 전환에서 추가하지 않았다.

```text
ARC/
  ARC.py                  # 실행 진입점
  core/                   # 공통 계약·상태·판단 연결
  data_engine/            # CSV 로더·등록·감사·의미 분류
  engineering/            # 공학 분석 확장 영역
  machine_learning/       # 후속 ML 확장 영역
  knowledge/              # 지식 Registry·규칙
  app/                    # Streamlit 화면·보고서
  legacy/                 # 재사용 JS 엔진 및 alt_history 보존
  tests/                  # 회귀·실데이터 검증
  docs/                   # 현재 정의·기록·검증
  projects/               # 로컬 사용자 데이터·결과 (공개 금지)
```
''',
'CHANGELOG.md':'''# ARC Changelog

새 버전 계보는 0.1.0부터 시작한다. 이전 V1/V2 내역은 [레거시 체인지로그](legacy/alt_history/root_documents/CHANGELOG.md)에 보존하며 ARC 릴리스 목록에 포함하지 않는다.

## [0.1.0] — 개발 중 / Unreleased

### 2026-11-29 — 프로젝트 재정립

- 프로젝트를 ARC(아크투러스), Analysis Routing Core, 분석 경로 결정 엔진으로 변경했다.
- 프로젝트 폴더·진입점을 ARC/ARC.py로 변경하고 화면·보고서·HTML 내보내기·AI 명세 파일 이름과 환경 변수를 통일했다.
- VERSION을 0.1.0으로 설정했다. 정식 출시·전체 검증 완료 표시는 하지 않는다.
- 선행 버전 소스·문서·검증·편집기 복구 기록을 legacy/alt_history/로 이관하고 소스 사본의 SHA-256을 기록했다.
- 프로젝트 정의·로드맵·제약·구조·실행 안내·검증 기준을 새 계보에 맞게 재작성했다.
- 기존 감사·매핑·자동 감사·규칙 Registry는 선행 기반으로 유지했다. 실제 데이터와 과거 프로젝트 결과 및 Git 이력은 보존했다.

### 남은 릴리스 목표

승인 기반 전처리, 핵심 EDA의 표준 근거 출력, 근거 기반 분석 우선순위 추천, 수동 대비 KPI 실증은 [로드맵](ROADMAP.md)과 [현재 상태](docs/STATUS.md)에서 추적한다. 이번 재정립은 이 기능들의 구현 완료를 의미하지 않는다.
''',
'ROADMAP.md':'''# ARC v0.1.0 Roadmap

ARC(아크투러스)는 **Analysis Routing Core — 분석 경로 결정 엔진**이다. 데이터 특성에 따라 적절한 분석 경로를 결정한다. 첫 릴리스 목표는 Engineering EDA & Analysis Routing이며 현재 개발 중이다. 상세 범위는 [정의서](docs/PROJECT_DEFINITION.md), 실제 구현 여부는 [STATUS](docs/STATUS.md)를 따른다.

## 단계와 통과 기준

| 단계 | 산출물 | 통과 기준 | 현재 상태 |
|---|---|---|---|
| M0 기반 정리·Audit | 사용자 확인 매핑, Unknown, 데이터/라벨/시간 감사 | AI4I·KAMP 회귀, 원본 불변, 누수 방지, 미확인 보존 | 선행 기능 재사용·새 계보 검증 |
| M1 핵심 EDA | 필수 통계·분포·관계·그룹 분석의 선택 실행 | 전제별 실행/보류 구분, 표준 근거·출처 출력 | 일부 기초 시각화 재사용, 통합 목표 미완료 |
| M2 근거 기반 Routing | 추천·근거·전제·한계·우선순위·다음 행동 | 실제 EDA 근거→Registry→추천 연결, 부적합 차단 | 기존 조건 엔진 재사용, 통합 목표 미완료 |
| M3 v0.1.0 실증·릴리스 | 재현 가능한 보고서·KPI·체크리스트 | AI4I/KAMP와 수동 대비 측정, 한계 공개 | 예정 |
| M4 협업 검토 | 정통맨 대상 시연·역할 협의 | v0.1.0 실증 이후 협업 여부 결정 | 미합의·예정 |
| M5 DACON 실전 | 실제 문제 기반 개선 기록 | 분석 시간·추천 활용성·누락 기록 | 예정 |
| M6 KAMP 실전 | 공식 일정·과제에 따른 검증 | 공고 확인 후 과제·데이터 기준 확정 | 일정 미확정 |

## v0.1.0 범위

CSV와 사용자 매핑 → Audit → 승인한 작업 사본 전처리 → 핵심 General EDA → 표준 근거 → Registry 연계 → 우선순위가 있는 심화분석 추천까지를 목표로 한다. 심화분석은 엔지니어가 판단하고 후속 버전에서 실행 기능을 확장한다. 모든 EDA 방법론을 한 번에 구현하지 않는다.

Timestamp가 없으면 행 순서와 시간 간격을 구분하며 샘플링 주파수를 임의로 추정하지 않는다. Unknown과 적용 불가, 계산 결과와 물리적 검증, 실행 가능과 추천 후보를 구분한다. 신뢰되지 않은 라벨을 정상/고장 확정값으로 사용하지 않는다. 목표·보조 고장 라벨과 ID를 일반 입력 Feature에서 제외한다.

## ARC Core Development Principles

1. ARC는 목적이 아닌 수단이다.
2. 공학적 분석 능력을 최우선으로 개발한다.
3. 기능 추가는 실제 제조데이터의 분석 필요성을 기반으로 결정한다.
4. 제한된 시간 내에 분석 효율과 결과 신뢰성을 극대화한다.
5. 분석 방법론의 수량보다 실제 활용성과 검증 수준을 중시한다.
6. 과도한 시스템 최적화 및 인프라 개발은 지양한다.
7. 대용량 데이터 엔지니어링은 별도의 협업 과제로 보류한다.
8. 모든 주요 기능은 실제 제조데이터를 통해 검증한다.
9. 시스템의 완성보다 실전 투입을 우선한다.
10. 경진대회 및 실무에서 발견된 문제를 기반으로 ARC를 지속적으로 개선한다.

## 제약과 보류

원본 불변, 변경 전후 비교·근거·승인 기록, 데이터셋 간 상태 격리, 사용자 확인 매핑, 누수 방지, 결과 재현성을 우선한다. 완전 자동 물리 의미 해석·고장 원인 확정·AutoML·고급 DSP 전면 구현·GB급/서버/분산 인프라는 보류한다. 미구현 기능을 빈 함수나 가짜 출력으로 채우지 않는다.

## 연구 윤리·지식재산

외부 이론·라이브러리·데이터의 출처와 라이선스를 명시한다. 유사 연구와 독창성 주장을 구분한다. 외부 코드, 특히 GPL 프로젝트의 복제·통합은 검토와 사용자 합의 없이 진행하지 않는다. 제조데이터·비밀정보를 공개 저장소나 외부 AI로 전송하지 않는다. 모델 성능·시간 절감·추천 적합성은 측정 전 주장하지 않는다.

AI4I의 합성 규칙은 평가에만 사용하며 라벨 공개/비공개 추천 평가를 분리한다. KAMP의 알려지지 않은 고장 원인은 정답으로 간주하지 않는다. KPI는 준비/판단 시간, 추천 적합·누락, 부적합 차단, 사용자 개입, 재현성, ML 인계 준비도로 측정한다.
''',
'docs/STATUS.md':'''# ARC 현재 상태

기준일: 2026-11-29 · 코드 버전: 0.1.0 · 상태: 개발 중, 정식 릴리스 전.

| 영역 | 현재 상태 | v0.1.0에서 남은 일 |
|---|---|---|
| CSV 등록·인코딩·자동 감사 | 선행 구현 재사용 | 새 데이터 오류 사례 지속 검증 |
| 컬럼 역할·ID·목표/보조 라벨·데이터 구조 | 후보·근거·확인 및 누수 제외 재사용 | Group/Ignore 등 정의서의 확장 역할 계약 검토 |
| 라벨/시간 감사 | 분포·불균형·중복·불일치 보고, 시간 미확인 보존 | 현장 의미·신뢰성 확인 |
| AI 인덱스 JSON | 선택적 제안·스키마 검증·사용자 적용 | 유료 실제 API 호출 검증은 별도 승인·설정 필요 |
| 전처리 | 승인 기반 전처리 체계 목표 | 작업 사본·변경 전후·승인·이력 통합 |
| General EDA | 기초 통계와 일부 그래프 재사용 | 핵심 방법 선정·조건부 실행·표준 근거 통합 |
| Routing | 선행 조건 기반 JS 엔진과 Registry 재사용 | 실제 EDA 근거 기반 우선순위·다음 행동 계약 통합 |
| 공학 심화분석·ML | 확장 폴더만 구분 | 후속 범위, 동작하는 분석으로 표시하지 않음 |
| 검증·KPI | 회귀검증 기반 존재 | 수동 대비 시간·추천 적합성·현장 일반화 측정 |

선행 Registry의 내부 버전은 지식 자산의 출처 버전이다. 현재 앱 버전 0.1.0과 독립적이며 Registry 내용을 재명명 목적으로 덮어쓰지 않는다. 테스트 통과는 계승 기능의 회귀 근거이며 전체 릴리스 목표 달성을 뜻하지 않는다.

## 릴리스 통과 체크리스트

- [ ] Audit·Mapping·Unknown·누수 방지를 정의서의 필수 사례로 검증
- [ ] 승인 기반 선택 전처리와 원본 불변·이력 계약 완성
- [ ] 핵심 EDA의 전제별 실행/보류 및 표준 근거 출력
- [ ] Registry와 EDA 근거를 연결한 추천 우선순위·한계·다음 행동
- [ ] AI4I 라벨 공개/비공개 및 KAMP 실증·보고서
- [ ] 수동 분석 대비 KPI 측정과 미검증 범위 공개
- [ ] 사용자 검토 후 릴리스 산출물 확정 (GitHub 공개·태그는 별도 작업)
''',
'docs/ARCHITECTURE.md':'''# ARC Architecture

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
''',
'docs/DECISIONS.md':'''# ARC Decisions

| 날짜 | 결정 | 이유·영향 |
|---|---|---|
| 2026-11-29 | 이름 ARC, Analysis Routing Core, 아크투러스 | 데이터 특성에 따른 분석 경로 결정이라는 핵심 목적 반영 |
| 2026-11-29 | 0.1.0 새 계보, 개발 중 | 과거 프로토타입 버전과 새 릴리스 목표 구분 |
| 2026-11-29 | 과거 내역을 legacy/alt_history/로 보존 | Git·원본·검증 근거를 삭제하지 않고 현재 문서와 분리 |
| 2026-11-29 | 기존 감사·Registry·호환 import 재사용 | 검증된 기반을 보존하며 전체 재구현 비용 방지 |
| 2026-11-29 | 외부 정의서는 목표·제약의 참고 근거 | 문서의 일정·출시·협업 계획을 즉시 실행 명령으로 해석하지 않음 |
| 2026-11-29 | 개인 주도 후 협업 검토 | 구현·실증 뒤 구체적 시연과 역할 협의 |

상위 작업 폴더 altair에는 다른 데이터·프로젝트가 함께 있으므로 그대로 유지한다. 앱 경로는 ARC/ARC.py이며 제3자 시각화 패키지 altair 이름은 변경하지 않는다. 기존 저장 프로젝트·프로파일에 기록된 이전 버전과 해시는 역사적 출처로 보존한다.
''',
'docs/FILE_MANAGEMENT.md':'''# ARC 파일 관리

현재 실행은 ARC/ARC.py다. 루트에는 실행점·설정·핵심 문서만 유지한다. 기능은 core, data_engine, engineering, machine_learning, knowledge, app에 구분한다. 상세 경계는 [구조](ARCHITECTURE.md)를 따른다.

과거 V1/V2 문서·체인지로그·소스·이관 기록은 legacy/alt_history/에 보존한다. source_v2.2.5/manifest.json의 SHA-256으로 재정립 직전 사본을 검증한다. 레거시 파일의 이름·버전·경로 문자열은 출처 보존을 위해 수정하지 않는다. 과거 전용 스크립트는 현재 실행용이 아니다.

현재 검증 결과는 docs/validation/에 저장한다. 과거 검증 결과는 legacy/alt_history/docs/, 사용자 프로젝트와 이전 실행 결과는 projects/에 보존한다. 제조 원본·비밀정보는 공개 저장소에 포함하지 않는다. knowledge/registry.json과 source_info.json의 출처를 보존한다.

일회성 재정립 스크립트는 legacy/alt_history/migration_tools/에만 보관하고 재실행하지 않는다. 편집기 저장 충돌은 현재 파일과 편집본을 비교·백업 후 해결하며 사용자 변경을 덮어쓰지 않는다.
''',
'docs/AI_INDEX.md':'''# ARC AI 인덱스 해석

AI는 컬럼명·값의 예·사용자가 제공한 설명으로 역할·의미·단위의 JSON 명세를 제안한다. 내부 스키마와 데이터 일치 여부를 검사하고 사용자 확인 후 매핑에 적용한다. 수치 분석·물리 검증·추천 근거 계산은 내부 시스템 책임이다. JSON은 임의 데이터 전체를 고정하는 형식이 아니라 매핑 계약이다.

외부 AI 사용은 선택 사항이다. 모델 ID 환경 변수는 ARC_AI_MODEL이며 기존 ALT_AI_MODEL은 새 코드에서 사용하지 않는다. API 키는 OPENAI_API_KEY 또는 세션 입력을 사용하며 프로젝트에 저장하지 않는다. 요청/명세 다운로드 이름은 arc_index_request.json, arc_index_spec.json이다.

데이터 전송 범위를 화면에서 확인하고 명시적으로 요청할 때만 외부 호출한다. 원본 CSV나 비밀정보를 무단 전송하지 않는다. 테스트는 모의 응답 기반이며 실제 유료 API 호출 성공을 보장하지 않는다. 자동 의미 해석이 물리적 정답을 뜻하지 않으며 미확인 항목을 확정하지 않는다.
''',
'docs/DEVELOPMENT_LOG.md':'''# ARC Development Log

## 2026-11-29 — v0.1.0 계보 재정립

사용자 요청에 따라 외부 프로젝트 정의서를 읽고 새 프로젝트 정체성을 ARC(아크투러스), Analysis Routing Core로 정했다. 정의서의 계획은 개발 기준으로 반영하고 모든 기능의 즉시 구현·릴리스·외부 공개 지시로 해석하지 않았다.

재정립 직전 소스·설정·문서 82개를 해시와 함께 보존했다. 기존 archive와 문서·과거 버전 전용 검증 스크립트를 legacy/alt_history/로 이관했다. 원문 정의서는 바이트 그대로 보존했다. 제조 원본·과거 프로젝트 결과·Git 이력은 변경하지 않았다.

폴더/진입점·화면·보고서·JS 연결·AI 설정 이름·현재 문서를 ARC 기준으로 정리했다. VERSION은 0.1.0이며 개발 중으로 표시한다. 선행 Registry와 감사 계산은 재사용한다. 전처리·핵심 EDA 표준화·근거 기반 추천·KPI 실증은 미완료 목표로 남긴다. 검증 결과는 [VALIDATION](VALIDATION.md)에 별도로 기록한다.
''',
'docs/VALIDATION.md':'''# ARC Validation

버전 0.1.0 개발 기반의 이름·경로 전환 및 계승 기능 회귀를 검증한다. 과거 버전 검증은 legacy/alt_history/docs/에 보존하며 ARC의 신규 결과로 간주하지 않는다.

## 재현 명령

ARC 폴더에서 기존 streamlitenv 환경으로 실행한다.

```powershell
python -m unittest discover -s tests -p "test_*.py"
node tests/engine.cjs
python -m tests.validate_automatic_audit
```

실데이터 검증 스크립트는 상위 작업 폴더의 보유데이터셋/ 내 AI4I와 제조데이터분석/data/ 내 기존 KAMP CSV 4개가 필요하다. 없으면 해당 파일을 제공해야 하며 모의 데이터 통과로 대체하지 않는다.

현재 실행 결과는 검증 후 아래에 기록한다. 기초 회귀가 통과하더라도 승인 전처리·전체 EDA 근거 통합·추천 KPI·물리적 타당성·고장 원인 정확도·실제 AI 호출·대용량 처리·전체 v0.1.0 릴리스 완료를 뜻하지 않는다.
''',
'data_engine/README.md':'''# ARC Data Engine

loader.py는 CSV 인코딩·로딩, dataset_registration.py는 등록, audit.py는 수치 감사, semantics.py는 역할·구조·라벨 해석, automatic_audit.py는 재사용·자동 실행을 담당한다. schema.py는 공통 분류 계약이다. 현재 구현과 확장 범위는 ../docs/STATUS.md를 따른다.

전처리 모듈은 향후 승인 기반 작업 사본·원본 불변·변경 이력을 구현할 때 추가한다. 시간 없는 데이터의 행 순서를 샘플링 주파수로 변환하지 않는다. 의미 미확인과 적용 불가를 구분한다. 기존 core 및 analysis 경로는 호환용이다.

개인 주도 개발 중이며 정통맨 중심 담당 배정은 v0.1.0 시연 후 협업 시 검토할 제안이다.
''',
'engineering/README.md':'''# ARC Engineering

물리 전제·단위·연속 구간·표본 조건에 기반한 공학 분석 확장 영역이다. vibration.py, fft.py, psd.py, cycle.py, spc.py는 향후 실제 분석 요구와 검증 근거에 따라 추가할 후보이며 현재 구현 모듈이 아니다.

v0.1.0은 핵심 EDA와 분석 경로 추천에 집중한다. 공학적 심화분석의 전면 자동 실행은 후속 범위다. 기계맨 중심 담당은 향후 협업 시 검토할 제안이다.
''',
'machine_learning/README.md':'''# ARC Machine Learning

후속 기준 모델·분할·평가 확장 영역이다. baseline.py와 validation.py는 계획된 후보이며 현재 학습 기능이 아니다. v0.1.0은 분석 경로 추천과 ML 인계를 위한 근거 정리에 집중한다.

목표·보조 라벨·식별자·미래 정보 누수를 검사하고 독립 최종 평가를 보존한다. 정통맨 주도 담당 배정은 시연 이후 협의할 제안이다. 원본·라이선스·출처·누수 방지는 루트 AGENTS.md를 따른다.
''',
'knowledge/README.md':'''# ARC Knowledge Registry

registry.json은 선행 프로토타입에서 계승한 지식 자산이며 source_info.json에 원본 해시·규모가 기록되어 있다. rule_overrides.json은 적용 조건 보정이다. 재정립 과정에서 이 세 파일의 내용은 변경하지 않는다.

Registry 내부 버전과 인용 속 명칭은 역사적 출처이며 앱 버전 0.1.0과 다르다. 현재 조건 기반 후보 출력은 EDA 근거 기반 우선순위 추천의 완성을 뜻하지 않는다. 이론·임계값·적용 전제의 독립 검증과 표준 근거 연계는 로드맵에 따라 수행한다.
''',
'legacy/README.md':'''# ARC 재사용 엔진과 선행 이력

이 디렉터리의 builder.py 및 JavaScript·HTML 파일은 현재 ARC에서 재사용하는 선행 조건 판단 엔진 연결이다. 런타임 표시는 ARC로 통일한다. 알고리즘과 지식 내용은 보존한다.

alt_history/는 과거 ALT 소스·문서·검증의 보관 영역이며 현재 실행 대상이 아니다. 자세한 출처는 [보존 안내](alt_history/README.md)를 따른다.
'''
}
for relative,content in documents.items():
    path=root/relative;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(content,encoding='utf-8')
# Retain all existing development constraints and ten principles, revising identity/ownership only.
agents=(root/'AGENTS.md').read_text(encoding='utf-8').replace('ALT','ARC')
agents=agents.replace('## 담당 영역과 파일 관리','현재 개인 주도 개발이다. 아래 담당 표는 v0.1.0 시연 후 협업 시 검토할 제안이며 확정된 공동 개발 체계가 아니다. 코드 버전은 0.1.0, 상태는 개발 중이다.\n\n## 담당 영역과 파일 관리')
agents=agents.replace('archive/migrations/','legacy/alt_history/archive/migrations/').replace('archive/editor_recovery/','legacy/alt_history/archive/editor_recovery/')
agents+='\n## ARC v0.1.0 scope\n\n- Follow docs/PROJECT_DEFINITION.md, ROADMAP.md and docs/STATUS.md. Distinguish planned, implemented, computed and validated states.\n- The milestone is Audit → approved preprocessing → core EDA → evidence → analysis routing. Do not mark the full milestone complete from inherited regression tests.\n- Preserve legacy/alt_history bytes and manifests; old names and versions there are provenance, not active application identity.\n- No full ML, advanced DSP or large-scale infrastructure expansion without an actual analysis need.\n'
(root/'AGENTS.md').write_text(agents,encoding='utf-8')
for relative in ['engineering/AGENTS.md','machine_learning/AGENTS.md']:
    path=root/relative;text=path.read_text(encoding='utf-8')
    text=text.replace('담당: 기계맨.','향후 협업 제안 담당: 기계맨 (미합의).').replace('담당: 정통맨 주도.','향후 협업 제안 담당: 정통맨 주도 (미합의).')
    path.write_text(text,encoding='utf-8')
print('Rewrote current documentation:',len(documents)+3)
