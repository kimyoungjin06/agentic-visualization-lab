# agentic-visualization-lab

**스킬로 연구 결과를 설명할 예제, 시각화, 보고서를 만듭니다.** 질문, 입력 데이터, 조작할 변수와 검산값을 정해 다른 주제에도 같은 제작 절차를 적용합니다.

## 제작 사례 · 용수철 실험과 보고서

| 결과물 | 제작에서 확인하는 것 |
|---|---|
| [용수철 가상 실험실](https://kimyoungjin06.github.io/agentic-visualization-lab/) | 감쇠, 공기저항과 센서 잡음을 조작하고 그래프와 CSV를 대조합니다. 8초 동안 50 Hz로 기록하면 양 끝을 포함해 401점입니다. |
| [랩미팅용 웹 보고서](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/lab-meeting/) | 모형과 관측을 구분해 설명하고, 조건별 궤적과 CSV 적합 잔차를 본문에서 확인합니다. |
| [감쇠진동 교보재](examples/physics/damped-oscillation/README.md) · [커피 냉각 그래프](examples/physics/cooling/README.md) | 연구 모델을 브라우저 교보재와 정적 예측 그림으로 전달합니다. |

## 내 주제로 시작하기

```text
이 연구 모델에서 학생이 조작할 값 하나와 예측할 결과를 골라 줘.
단위가 표시된 그래프와 조작기를 만들고, 초기값과 경계값을 검산해 줘.
같은 근거로 보고서에 넣을 그림과 짧은 설명도 만들어 줘.
```

[제작 요청문](.agents/skills/interactive-simulation/prompt.md) · [학습 활동 설계](.agents/skills/educational-content/SKILL.md) · [브라우저 검증](.agents/skills/browser-validation/SKILL.md) · [용수철 구현과 검산](examples/physics/spring-lab/README.md)

[연구 분석과 CSV 예제](https://github.com/kimyoungjin06/agentic-research-lab)에서 입력과 검산값을 준비할 수 있습니다. [ERICA 참가자 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/)에서 이 예제를 사용한 강의 자료와 복구 ZIP을 찾을 수 있습니다.

## 작업 환경

Codex는 [AGENTS.md](AGENTS.md)를 읽습니다. Claude Code와 Gemini CLI도 같은 지침을 가져옵니다. [스킬과 개인 설정](HARNESS.md) · [설계 기준](DESIGN.md) · [현재 상태](HANDOFF.md)

- **시작 전 확인** — 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. 이 검사는 Python 3.9 이상 표준 라이브러리만 사용합니다. 개별 예제의 실행 환경은 해당 안내서를 따릅니다.
- **개인 설정** — 선택 사항입니다. `python3 scripts/harness.py init`으로 Git에서 제외되는 로컬 설정을 만듭니다.
- **기록** — 초안과 로그는 로컬 `runs/`에, 검증된 지식은 [Wiki](wiki/index.md)에 남깁니다. 이전 공개 판은 Git 이력에서 확인합니다.

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.
