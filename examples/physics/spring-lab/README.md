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

## 실습 3 · 바람과 측정 잡음

자유 실험에서 초기 변위와 잡음을 0으로 설정한다. 공기저항을 켜고 유효 항력 면적 0.25 m²와 강한 바람을 선택하면 정지한 추도 움직인다. 바람을 끄고 센서 잡음만 키우면 관측점은 흩어져도 추는 정지한다. 회색 점선은 기존 선형 모델이다.

교육용 항력은 −ρ CᴅA u|u|/2이다. ρ = 1.2 kg/m³, u = 추의 속도 − 수직 풍속(m/s)이다. 항력을 켠 경우만 2 ms 간격으로 RK4 적분한다. 0.2초마다 생성한 유사난수를 매끄럽게 연결하며 같은 시드로 조건을 비교한다. 실제 장치에서 보정한 난류 모델은 아니다. 블라인드 실험은 기존 식별 가정을 유지한다.

검사는 이 폴더에서 `python3 tests/air.py`로 실행한다. 시간과 변위의 두 CSV 열은 유지하고 공기 옵션이 켜지면 파일명에 유효 면적과 풍속 상한을 기록한다.

## 공기저항 비교 화면

공기저항을 켜면 보조 그래프가 변위 차이로 전환된다. 시각 t에서 [공기 효과를 포함한 이론 변위 − 공기 효과를 제외한 이론 변위]를 µm 단위로 그린다. 최대 차이는 8초 전체에 대한 절댓값의 최댓값이다. 센서 잡음은 이 값에 포함하지 않는다.

측정 도중 공기 조건을 변경하면 직전 기록 한 건을 ‘이전 기록’으로 보관하고 0초부터 다시 측정한다. 일시정지 또는 종료 후에는 새 실험 준비 상태로 돌아간다. 페이지를 닫기 전에 CSV를 저장한다.

## ERICA 강의 기본 조건

기본 실험은 1 kg, 64 N/m, 0.6 N·s/m, 변위 8 mm, 50 Hz, 센서 잡음 0 mm다. 실험 시작을 누르면 끝점 포함 401점이다. 공기저항 비교는 바람 없이 항력 면적 0.10 m²를 적용한다. 2 ms 계산 간격의 최대 변위 차이는 약 10.87 µm다. 20 ms 간격의 센서 기록에서 계산한 최대 차이는 약 10.84 µm다. 측정 잡음 비교에서는 센서 표준편차만 0.04 mm로 변경한다. 미지의 실험에서는 강성과 감쇠계수를 추정한다.

[교보재 제작 요청문](../../../.agents/skills/interactive-simulation/prompt.md) · [강의실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/)
