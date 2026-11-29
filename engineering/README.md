# ARC Engineering

`features.py`는 확인된 회전속도, 토크, 온도 단위를 기반으로 Mechanical Power, Temperature Difference, Shaft Frequency를 생성한다. 생성값은 Derived Feature이며 원본 CSV를 변경하지 않는다.

물리 전제·단위·연속 구간·표본 조건에 기반한 공학 분석 확장 영역이다. vibration.py, fft.py, psd.py, cycle.py, spc.py는 향후 실제 분석 요구와 검증 근거에 따라 추가할 후보이며 현재 구현 모듈이 아니다.

v0.0.1은 핵심 EDA와 분석 경로 추천에 집중한다. 공학적 심화분석의 전면 자동 실행은 후속 범위다. 기계맨 중심 담당은 향후 협업 시 검토할 제안이다.
