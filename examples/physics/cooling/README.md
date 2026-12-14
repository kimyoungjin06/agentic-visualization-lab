# 커피가 식는 동안

> 실온이 20 °C일 때 84 °C의 커피가 60초 뒤 52 °C가 된다. 같은 조건에서 180초 뒤의 온도를 먼저 예상한 뒤 아래 그림과 비교해 보자.

![0초부터 180초까지 합성 모형으로 예측한 커피 온도. 점선은 실온이다.](prediction.svg)

점과 점선 사이의 거리가 60초마다 절반으로 줄어든다. 연구 저장소 `agentic-research-lab/exports/cooling/model.json`을 복사해 만든 0~180초 수업용 예측 그림이다. 저장소 루트에서 `python3 examples/physics/cooling/chart.py`를 실행해 SVG를 재현한다.
