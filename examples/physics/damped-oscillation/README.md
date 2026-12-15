# 감쇠진동

## 학습 질문

진폭의 감쇠율 γ를 두 배로 올리면 진폭 반감기와 주기는 각각 어떻게 달라질까?

- 모델은 x(t) = A exp(−γt) cos(ωt + φ) + c 를 사용한다. 이 실습에서는 감쇠 각진동수 ω를 고정한다.
- model.json에 원본 커밋과 파라미터를 기록한다. index.html에는 동일한 값을 내장해 로컬 파일로 열리게 한다.
- γ = 0이면 포락선은 일정하다. γ가 0.30에서 0.60 s⁻¹로 바뀌면 ln(2)/γ는 약 2.31초에서 1.16초로 줄어든다. 주기 2π/ω는 유지된다.
- 초기화 후 시작값과 그림이 복원되는지 확인하고 tests/에 근거를 보관한다.

## 실행

저장소를 내려받고 [index.html](index.html)을 브라우저에서 연다. 데이터와 모델은 HTML에 들어 있고, 서체와 수식은 옆의 [type 폴더](../type/README.md)를 사용한다. 2배 버튼은 기준 γ의 두 배를 적용하고 현재 진동수를 유지한다. 적합값 버튼은 γ와 f를 모두 복원한다. 관측점 401개는 고정한다.

[연구 원본](https://github.com/kimyoungjin06/agentic-research-lab/tree/5cd7be82ef85a39f356d8f5b5cc4296d87e600270dfc26702cc89877426e316b/exports/damped-oscillation)을 같은 상위 폴더의 agentic-research-lab에 복제한 후 이 디렉터리에서 실행한다.

```sh
python3 build.py
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/check.py
```

template.html을 수정하고 다시 빌드한다. build.py가 지정 커밋의 모델과 데이터 해시를 대조한다. 테스트는 Chromium에 HTML을 직접 로드해 1280, 390, 320px에서 조작과 다운로드를 확인한다.
