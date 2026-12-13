# 용수철 가상 실험실

[실험 시작](https://kimyoungjin06.github.io/agentic-visualization-lab/) · [기존 데이터 비교](https://kimyoungjin06.github.io/agentic-visualization-lab/fit/)

추를 끌어 놓거나 초기 변위를 설정하고 시작한다. 시작 전 점선은 예상 궤적이다. 기록은 8초 후 종료된다. 일시정지 중에도 현재까지의 CSV를 저장할 수 있다. 초기화와 모드 변경은 현재 기록을 지운다.

## 실습 1 · 승차감과 감쇠

차체를 질량 하나로 단순화한다. m = 1 kg, k = 64 N/m로 두고 b를 0, 2, 16, 30 N·s/m로 바꾼다. 에너지와 위상 공간을 비교하고 과감쇠가 임계감쇠보다 느린 이유를 설명한다. 여기서는 정지 상태에서 놓으며 외력은 없다.

## 실습 2 · 블라인드

질량을 1 kg으로 고정하고 무작위로 정한 두 계수를 추정한다. 같은 문제를 여러 번 측정할 수 있다. 정답은 실험 종료 후 확인한다. 이 기능은 학습용이며 소스 검사로부터 값을 감추지 않는다.

연구 저장소의 projects/damped-oscillation/analysis 폴더에서 아래 코드를 실행한다. CSV 경로를 내려받은 파일로 지정한다. 연구 예제의 의존성이 필요하다. 부족감쇠, 충분한 신호와 여러 주기가 관측되는 경우에만 결과를 해석한다.

```python
from pathlib import Path
from run import read, fit

t, x = read(Path.home() / "Downloads" / "spring-s.csv")
A, gamma, omega, phase, offset = fit(t, x)
m = 1
print("k (N/m)", m*(gamma**2 + omega**2))
print("b (N·s/m)", 2*m*gamma)
```

## 구현과 검사

[연구 모델](https://github.com/kimyoungjin06/agentic-research-lab/tree/5cd7be8/projects/damped-oscillation)의 감쇠 코사인을 평형점 기준의 자유진동으로 확장한다. 초기 속도 0을 적용한 해석해를 감쇠비별로 계산한다. 실제 센서가 아닌 모의 변위만 내보내며 매번 독립 잡음을 생성한다. CSV에는 time_s 또는 time_ms와 position_mm만 있다. 가속도와 속도는 이론값이다.

index.html을 단독 실행할 수 있다. Python Playwright 및 Chromium 환경에서 이 폴더의 `python3 tests/check.py`로 드래그, 터치, 에너지, 블라인드, 50 Hz 기록과 다운로드를 검사한다.
