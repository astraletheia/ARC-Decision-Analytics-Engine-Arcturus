# ALT roadmap

## 개발 우선순위와 범위

[ALT Core Development Principles](AGENTS.md#alt-core-development-principles)를 모든 로드맵 작업에 적용한다.

- 실제 제조데이터 분석, 공학적 해석 능력, 결과 검증을 우선한다.
- 신규 기능은 경진대회·실무에서 확인한 분석 문제와 기대하는 시간 절감·신뢰성 개선을 근거로 선정한다.
- 방법론 개수와 시스템 완성도보다 실제 활용성과 검증 수준으로 진행 상황을 평가한다.
- 제한된 시간에 실전 투입 가능한 범위를 먼저 구현하고, 미검증 사항과 해석 한계를 함께 기록한다.
- 실제 분석을 막는 문제가 확인되지 않은 인프라 확장과 과도한 최적화는 우선순위에서 제외한다.
- 대용량 데이터 엔지니어링은 별도 협업 과제로 보류한다.
- 주요 기능은 실제 제조데이터로 검증한다. 단위 테스트·모의 응답만 통과한 기능은 실제 데이터 검증 완료로 표시하지 않는다.
- 

## Research Integrity & Intellectual Property

- ALT는 독립적인 엔지니어링 분석 시스템으로 개발한다.
- 외부 연구 논문은 이론적 근거 및 설계 참고자료로 활용한다.
- 외부 프로젝트의 소스코드를 무단 복제하거나 편입하지 않는다.
- GPL 등 Copyleft 라이선스가 적용된 외부 코드는 사용자 승인 없이 ALT에 편입하지 않는다.
- 논문에 제시된 수학적 방법론은 이론을 이해한 후 독립적으로 구현한다.
- 참고한 논문, 알고리즘 및 외부 라이브러리의 출처를 명시한다.
- 기존 연구의 방법론과 ALT의 독자적인 개선사항을 명확하게 구분한다.
- 외부 코드와 자체 개발 코드를 혼동하여 개발 성과를 주장하지 않는다.
- 경진대회 참가 시 외부 코드, 사전 개발 도구 및 AI 활용에 관한 대회 규정을 확인한다.

아래 버전별 계획은 분석 필요에 따라 순서와 범위를 조정한다. 실전 분석을 시작하기 위해 V3.0.0까지의 시스템 완성을 기다리지 않는다. V2.8.0의 Validation 계획과 별개로 각 버전에서 필요한 검증을 수행한다.

## 버전별 계획

V2.2.5는 담당 패키지 분리와 import 호환을 위한 파일 정리판이다. 공학/ML 기능은 실제 데이터의 분석 필요에 따라 해당 담당 폴더에서 구현한다. [파일 관리 및 담당 경계](docs/FILE_MANAGEMENT.md)를 적용한다.

현재 수정판 **V2.2.4 / ALT-002**: CSV 등록 직후 자동 감사와 결과 중심 화면을 구현했으며, 실제 AI4I·KAMP 파일의 자동 경로 및 결과 재사용을 검증했다. 세부 내용은 [V2.2.4.md](docs/V2.2.4.md)를 참조한다.

| Version | Development ID              | Objective                                   | Status                                                                               |
| ------- | --------------------------- | ------------------------------------------- | ------------------------------------------------------------------------------------ |
| 2.1.0   | ALT-001                     | Architecture Refactoring                    | Implemented; browser regression pending                                              |
| 2.2.0   | ALT-002                     | Automated Data Audit                        | Implemented core; acceptance validation pending                                      |
| 2.2.2   | ALT-002 extension           | AI-authored index specification             | Implemented; simulated transport/UI tests pass; live inference pending configuration |
| 2.2.3   | ALT-002 semantic correction | 데이터 구조·역할·라벨 감사 및 보고서 정정 | Implemented; AI4I/KAMP acceptance and regression checked                             |
| 2.3.0   | ALT-003                     | Baseline & EDA                              | Planned                                                                              |
| 2.4.0   | ALT-004                     | DSP & Cycle Analysis                        | Planned                                                                              |
| 2.5.0   | ALT-005                     | SQC & SPC                                   | Planned                                                                              |
| 2.6.0   | ALT-006                     | Mechanical Vibration                        | Planned                                                                              |
| 2.7.0   | ALT-007                     | Adaptive Decision Workflow                  | Planned                                                                              |
| 2.8.0   | ALT-008                     | Validation                                  | Planned                                                                              |
| 2.9.0   | ALT-009                     | Report Generation                           | Planned                                                                              |
| 3.0.0   | ALT-010                     | Integrated Engineering Platform             | Planned                                                                              |
