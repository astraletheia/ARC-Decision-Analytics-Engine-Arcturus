# ARC v0.1.2 Roadmap

ARC(아크투러스)는 **Analysis Routing Core — 분석 경로 결정 엔진**이다. 데이터 특성에 따라 적절한 분석 경로를 결정한다. 현재 단계는 Data Inspection & Attribute Management이며, 기반 검증 이후 General EDA & Analysis Routing으로 진행한다. 상세 범위는 [정의서](docs/PROJECT_DEFINITION.md), 실제 구현 여부는 [STATUS](docs/STATUS.md)를 따른다.

* Project: ARCTURUS
* Code Name: ARC
* Current Version: v0.1.1
* Target Series: v0.2.x
* Development Theme: Engineering Intelligence & Expert System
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
