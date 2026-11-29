# Engineering — 기계맨 담당

진동·신호처리·Cycle·SPC 등 공학 분석의 구현 위치이다. 현재 이 패키지에는 실행 가능한 분석 모듈이 없다. 기존 판단 지식은 knowledge/와 legacy/에 그대로 보존한다.

| 예정 파일 | 구현할 때 다룰 범위 | 상태 |
|---|---|---|
| vibration.py | 진동량·단위·측정 조건에 따른 해석 | Planned |
| fft.py | 샘플링·연속 구간·파형 전제를 확인한 FFT | Planned |
| psd.py | 기록 길이·창·정규화·단위에 따른 PSD | Planned |
| cycle.py | 반복 후보·경계·부분 Cycle 검증 | Planned |
| spc.py | 기준 구간·독립성·안정성에 따른 관리도 | Planned |

실제 제조데이터 분석 필요에 따라 파일을 추가한다. 등록된 `core.analysis_runner.AnalysisModule`의 `run(data, context, parameters)` 계약으로 연결하며 Streamlit 코드는 넣지 않는다. 표형 관측을 등간격 파형으로 간주하거나 미확인 물리 전제를 자동 충족 처리하지 않는다.
