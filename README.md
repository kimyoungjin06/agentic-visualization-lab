# agentic-visualization-lab

**인터랙티브 교보재 제작** · 연구 모델을 학생이 직접 조작하며 가설을 확인할 수 있는 웹 교보재로 만듭니다.

## 공개 기본값과 개인 설정

[기본 사용법과 스킬](HARNESS.md) · 설정 없이 바로 시작할 수 있습니다. 선택적으로 `python3 scripts/harness.py init`을 실행하면 Git에서 제외되는 개인 설정 파일이 생깁니다.

## 시작하기

[참가자 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/) · [시작 파일](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/start.zip) · [1부 복구본](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/resume.zip)

[용수철 가상 실험실](https://kimyoungjin06.github.io/agentic-visualization-lab/) · [수업용 실험 절차](examples/physics/spring-lab/README.md)

1. [공통 지침](AGENTS.md), [설계 기준](DESIGN.md)과 [현재 상태](HANDOFF.md)를 읽습니다.
2. [감쇠진동 교보재](examples/physics/damped-oscillation/README.md)을 확인합니다. HTML 한 파일로 실험할 수 있습니다.
3. 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. Python 3 표준 라이브러리만 사용합니다.

Codex는 AGENTS.md를 읽습니다. Claude Code와 Gemini CLI는 각각 CLAUDE.md와 GEMINI.md에서 같은 파일을 가져옵니다. 규칙 변경은 AGENTS.md에서만 합니다.

## 자료 관리

[Wiki](wiki/index.md)에 검증된 지식을 모읍니다. runs/는 로컬 작업 공간이고 archive/는 공개 가능한 과거 기록을 선별해 두는 곳입니다.

[연구](https://github.com/kimyoungjin06/agentic-research-lab) → [시각화](https://github.com/kimyoungjin06/agentic-visualization-lab) → [강의 백업](https://github.com/kimyoungjin06/agentic-workshop-studio)

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.

[교보재 제작과 실험 검증 요청문](.agents/skills/interactive-simulation/prompt.md)
