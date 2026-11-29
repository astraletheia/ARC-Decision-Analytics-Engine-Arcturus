# ARC-EXP-001 v0.1.2-dev 테스트 보고서

## 실행 명령

```powershell
python -m unittest discover -s tests -p "test_*.py"
node tests/engine.cjs
python tools/generate_exp001_artifacts.py
python tools/verify_exp001_reference.py --evidence docs/experiments/ARC-EXP-001/actual_exp001_evidence.json --fail-on-mismatch
```

## 결과

- 전체 Python 회귀: 136개 PASS
- AI4I 독립 수치 비교: PASS
- Blind Track 범위 격리: PASS
- D06 회귀: PASS
- D07 정적/시간 축 분기: PASS
- Method ID 사전 지정 없는 후보 탐색: PASS
- Evidence 매칭: PASS
- 허용 오차 초과/해시 불일치 실패: 합성 테스트 PASS

## 미검증

- 전체 방법론의 실제 실행 모듈 성능
- 추천 적합성 precision/recall
- AI4I 공개 고장 규칙을 사용한 모델 성능
- 현장 제조 데이터 일반화
