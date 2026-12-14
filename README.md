# agentic-visualization-lab

**연구 결과와 수업 개념을 직접 조작해 볼 수 있는 그래프와 웹 교보재로 만듭니다.** 학습자가 값을 예측하고, 조건을 바꾸고, 결과를 설명할 수 있도록 화면과 검증 방법을 함께 설계합니다.

## 내 주제로 시작하기

저장소를 Codex에서 열고 학습자가 바꿀 값 하나와 관찰할 결과를 알려 주세요. 연구 모델이 있으면 공개 가능한 입력과 단위, 계산식, 검산값을 함께 제공합니다.

아래는 **가상 설문을 활용한 교보재 제작 요청 예시**입니다.

```text
두 집단의 초대 인원이 전체 응답률에 미치는 영향을 보여 주는 웹 교보재를 만들어 줘.
A는 100명에 응답률 80%, B는 300명에 응답률 20%로 시작해.
B의 인원을 100명에서 500명까지 100명씩 바꾸는 슬라이더를 넣어 줘.
조작 전에 전체 응답률을 예측하게 하고, 조작 후에는 단순 평균과 전체 응답률을 나란히 보여 줘.
```

처음에는 전체 응답률이 **35%**입니다. B도 100명으로 바꾸면 전체 응답률이 50%가 됩니다. 단순 평균은 두 경우 모두 50%입니다. 이 두 상태를 화면 검사의 기준으로 쓰면 됩니다.

[제작 요청문](.agents/skills/interactive-simulation/prompt.md) · [학습 활동 설계](.agents/skills/educational-content/SKILL.md) · [브라우저 검증](.agents/skills/browser-validation/SKILL.md)

## 완성된 예제

| 예제 | 확인할 내용 |
|---|---|
| [커피가 식는 동안](examples/physics/cooling/README.md) | 그래프로 온도 예측을 확인하는 정적 교보재 |
| [용수철 가상 실험실](https://kimyoungjin06.github.io/agentic-visualization-lab/) · [수업용 실험 절차](examples/physics/spring-lab/README.md) | 공기저항과 측정 잡음을 바꿔 보고 실시간 그래프와 CSV를 비교하는 웹 실험 |
| [감쇠진동 교보재](examples/physics/damped-oscillation/README.md) | 한 파일에서 합성 관측값과 적합 결과를 살펴보는 HTML 예제 |

### ERICA 세미나 참가자용

[참가자 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/) · [시작 파일](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/start.zip) · [1부 복구본](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/resume.zip)

## 함께 쓰는 저장소

[연구 분석](https://github.com/kimyoungjin06/agentic-research-lab) · [시각화·교보재](https://github.com/kimyoungjin06/agentic-visualization-lab) · [강의 제작](https://github.com/kimyoungjin06/agentic-workshop-studio)

각 저장소는 따로 사용할 수 있습니다. 위의 설문 예시는 한 주제를 연구 분석, 교보재 제작, 강의 설계로 이어 가는 방법을 보여 줍니다.

## 작업 환경

Codex는 [AGENTS.md](AGENTS.md)를 읽습니다. Claude Code와 Gemini CLI도 같은 지침을 가져옵니다. [스킬과 개인 설정](HARNESS.md) · [설계 기준](DESIGN.md) · [현재 상태](HANDOFF.md)

- **시작 전 확인** — 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. 이 검사는 Python 3.9 이상 표준 라이브러리만 사용합니다. 개별 예제의 실행 환경은 해당 안내서를 따릅니다.
- **개인 설정** — 선택 사항입니다. `python3 scripts/harness.py init`으로 Git에서 제외되는 로컬 설정을 만듭니다.
- **기록** — 초안과 로그는 로컬 `runs/`에, 검증된 지식은 [Wiki](wiki/index.md)에 남깁니다. 공개 가능한 이전 자료는 `archive/`에 선별해 보관합니다.

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.
