# Machine Learning ownership

- 향후 협업 제안 담당: 정통맨 주도 (미합의). 루트 AGENTS.md를 함께 적용한다.
- 전처리/로딩/감사는 data_engine/에 둔다. 공학 가정·물리 해석은 engineering/ 및 knowledge/와 구분한다.
- 목표/보조 라벨·식별자·미래 정보의 누수를 검사한다. Test로 모델/임계값을 조정한 경우 독립 최종 평가로 표시하지 않는다.
- 기준 모델부터 실제 데이터로 검증한다. 현재 Planned인 모듈을 가짜 구현이나 결과로 채우지 않는다.
