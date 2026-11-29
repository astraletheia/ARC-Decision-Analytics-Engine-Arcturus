# ARC-EXP-001 실행 결과

**버전:** 0.1.1  
**실행일:** 2026-11-29  
**대상 데이터:** AI4I 2020, 10,000행 / 14열

## 판정 요약

| 방법 | 상태 | 근거 |
|---|---|---|
| D06 기술통계·분포·효과 크기 | **RECOMMENDED** | 수치 데이터와 결측 검사 완료 사실이 전달됨 |
| D07 운전 Regime·변화점 탐색 | **CONDITIONAL** | 정적 운전영역은 검토 가능; 제어변수·Segment는 미확인 |
| S15 Detrending·Median·Savitzky–Golay | **UNKNOWN** | 필터 유효성·구간 정보 미확인 |
| V06 OMA 주파수·감쇠 후보 | **BLOCKED** | Timestamp, 원파형, 취득조건 미확인 |
| S14 FIR·IIR·Butterworth 필터 | **BLOCKED** | Timestamp와 센서 취득 전제 미확인 |

## 검증된 실제 사실

- 결측 셀: 0
- 완전 복제행: 0
- 정상 / 고장: 9661 / 339
- 회전속도와 토크 Pearson: -0.875027
- 회전속도와 토크 Spearman: -0.916474
- 공기온도와 공정온도 Pearson: 0.876107
- 공기온도와 공정온도 Spearman: 0.864217
- 회전동력 평균: 6279.744953 W
- 공정온도 - 공기온도 평균: 10.000630 K
- 고장군 회전속도 평균: 1496.486726 rpm
- 정상군 회전속도 평균: 1540.260014 rpm
- 고장군 토크 평균: 50.168142 Nm
- 정상군 토크 평균: 39.629655 Nm

## 계산 후보와 제한

회전동력과 온도차는 단위가 확인된 계산 후보입니다. 정상·고장 차이는 기술적 비교이며 고장 원인이나 임계값을 증명하지 않습니다. P-value, 관측 독립성, 잔차 전제와 추가 독립 검증은 미완료입니다.

Timestamp가 없는 자료이므로 FFT, PSD, bearing diagnosis, envelope analysis, order tracking과 시간 변화점 추정은 실행하지 않습니다. 군집분석과 속도·토크 운전영역 분석은 행 기반으로 별도 검토할 수 있습니다.

## Blind Track

목표 라벨과 모든 보조 고장 라벨 및 식별자는 Feature에서 제외했습니다. Blind 범위 검사는 통과했으며 공개 AI4I 고장 생성 규칙은 평가 외에 사용하지 않았습니다.

## 산출물

- [Evidence 및 전체 Decision Trace](actual_exp001_evidence.json)
- [독립 AI4I 수치 기준](../../validation/exp001-independent-reference.json)
- [전체 테스트 로그](../../validation/exp001-full-tests.log)
- [Reference Analysis](REFERENCE_ANALYSIS.md)
