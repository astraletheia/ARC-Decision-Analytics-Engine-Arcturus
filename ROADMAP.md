# ARC v0.1.2 Roadmap

ARC(아크투러스)는 **Analysis Routing Core — 분석 경로 결정 엔진**이다. 데이터 특성에 따라 적절한 분석 경로를 결정한다. 현재 단계는 Data Inspection & Attribute Management이며, 기반 검증 이후 General EDA & Analysis Routing으로 진행한다. 상세 범위는 [정의서](docs/PROJECT_DEFINITION.md), 실제 구현 여부는 [STATUS](docs/STATUS.md)를 따른다.

* Project: ARCTURUS
* Code Name: ARC
* Current Version: v0.1.3-dev
* Next Version: v0.1.3
* Target Series: v0.2.x
* Development Theme: Engine Independence & KAMP Engineering Validation
* Classification: Engineering R&D Accelerator

# 아크투러스 로드맵 관리

| ARC 버전관리     | 개발 주제                          | 핵심 질문                                               |
| ---------------- | ---------------------------------- | ------------------------------------------------------- |
| v0.0.x           | Foundation                         | 데이터를 처리할 수 있는가?                              |
| v0.1.x           | Analysis Infrastructure            | 분석하고 근거를 기록할 수 있는가?                       |
| **v0.2.x** | **Engineering Intelligence** | **어떤 공학적 분석이 필요한지 판단할 수 있는가?** |
| v0.3.x           | Advanced Analysis & ML             | 심화분석과 모델링까지 연결할 수 있는가?                 |
| v0.4.x           | Competition Validation             | 실제 경쟁 환경에서 우위를 확보할 수 있는가?             |
| v1.0.0           | Stable Product                     | 외부 사용자에게 안정적으로 제공할 수 있는가?            |

# Development Strategy

기존 분석 인프라를 유지하며 실제 제조데이터의 분석 필요성에 따라 기능을 확장한다.

기계진동, DSP, 기계역학을 우선적인 공학 지식 구축 대상으로 선정하고, 기존 Obsidian 전문가 대시보드 및 제조데이터 분석 경험을 재사용한다.

## Success Criteria

개발 과정에서 사전에 지정하지 않은 분석 방법론을 실제 데이터와 공학적 근거를 바탕으로 탐색하고, 적합한 분석 경로와 구체적인 후속 행동을 제시할 수 있어야 한다.

처음 보는 제조데이터에서도 해당 능력이 유지되어야 하며, 기존 LLM 기반 분석 방식과 비교하여 분석 효율 또는 판단 신뢰성의 개선을 입증해야 한다.

## Long-term Direction

ARC는 일회성 분석 프로젝트가 아닌 지속적인 공학 기술 자산으로 개발한다.

경진대회는 초기 기술 검증 환경이며, 장기적으로는 축적된 전문가 지식과 제조데이터 대응 능력을 독립적인 분석 소프트웨어 및 기업 대상 기술 서비스로 제공하는 것을 목표로 한다.



# ARC — Engine First Development Policy

## 1. 최우선 개발 원칙

ARC는 Engine First, Validation Driven 전략을 따른다.

사용자 인터페이스보다 공학적 분석 능력, 판단 정확성, 분석 성능 및 실증 결과를 우선한다.

## 2. 핵심 개발 대상

- Data Engine
- Analysis Engine
- Intelligence Core
- Engineering Knowledge Base
- Domain Expert System
- Evidence Registry
- Decision Engine
- Routing Engine
- Verification Engine

## 3. 인터페이스 개발 제한

Streamlit은 기존 기능 검토 및 보조적인 실증 인터페이스로 유지한다.

다음 개발은 엔진의 충분한 성능 검증 이후로 보류한다.

- 신규 GUI 개발
- UI 전면 재설계
- Desktop Application 전환
- Web Application 고도화
- SaaS 개발
- 사용자 계정 및 결제 시스템

모든 핵심 분석 기능은 UI 없이 Python API 또는 CLI를 통해 독립적으로 실행하고 검증할 수 있어야 한다.

## 4. 실증 중심 개발

실제 제조데이터를 기반으로 기능을 개발한다.

개발 순서는 다음과 같다.

1. 실제 데이터 분석
2. 기존 엔진의 한계 발견
3. 공학 지식 및 분석 방법론 조사
4. 엔진 기능 개선
5. 독립 검증
6. 동일 데이터 재실증
7. 새로운 데이터 일반화 검증
8. 이전 버전과 성능 비교
9. 검증된 결과의 기술 자산화

실증 결과가 없는 기능 확장을 지양한다.

## 5. 공학 지식 관리

검증된 전공지식, 물리적 관계식, 적용 조건, 분석 방법론, 경쟁 가설, 실증 결과를 재사용 가능한 구조로 축적한다.

지식 등록 수량보다 실제 판단 및 분석에 기여하는 정도를 우선한다.

## 6. 성능 향상 기준

- 분석 방법론 추천 정확도
- 적합 방법론 발견 능력
- 부적합 분석 차단 능력
- 수치 계산 정확성
- 분석 소요시간
- 사용자 개입 비용
- 공학적 분석 깊이
- 새로운 데이터 일반화 능력
- 실행 성능
- 재현성

성능 개선은 실제 비교 실험을 통해 입증한다.

## 7. 개발 완료 기준

기능 구현 및 테스트 통과만으로 개발 완료를 선언하지 않는다.

실제 제조데이터에서 유효한 분석 결과를 생성하고 기존 방식 또는 이전 버전보다 개선된 성능을 확인해야 한다.

검증되지 않은 공학적 판단이나 고장 원인은 확정하지 않는다.

## 8. 최종 제품화 전략

충분히 검증된 독립 분석 엔진을 확보한 이후 사용자 인터페이스와 배포 형태를 결정한다.

UI는 ARC의 핵심 기술 자산이 아니라 핵심 기술에 접근하기 위한 인터페이스로 취급한다.

# Next Development — v0.1.3

## 개발 목표

Engine Independence & KAMP Engineering Validation

## 이관 항목

- 전체 Approved Working Dataset 기반 Blind 검증
- 독립 엔진 및 CLI 실행 체계
- KAMP 저속 시계열 실증
- Evidence 무결성 경계조건 추가 검증
- 공학 지식 기반 전문가 추론
- 추천 정확도 및 재현율 측정
- LLM 대비 성능 비교
