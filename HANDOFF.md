# 교보재와 배포 인계

| 공개 경로 | 원본 | 확인할 값 |
|---|---|---|
| [용수철 실험](https://kimyoungjin06.github.io/agentic-visualization-lab/) | [spring-lab](examples/physics/spring-lab/README.md) | 8초, 50 Hz, 401점. 항력 차이 10.84 µm, 잡음 표준편차 0.04 mm |
| [감쇠진동 적합](https://kimyoungjin06.github.io/agentic-visualization-lab/fit/) | [damped-oscillation](examples/physics/damped-oscillation/README.md) | 0.30에서 0.60 s⁻¹로 바꿀 때 반감기 2.31에서 1.16초. 초기 RMSE 0.038 mm |
| [ERICA 실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/) | [배포 절차](examples/physics/erica/README.md) | 세 ZIP과 21개 일정, 요청문 복사, 자료 전환 |
| [용수철 랩미팅 보고서](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/lab-meeting/) | [정적 원본](examples/physics/erica/lab-meeting/) | 키보드·목차·401점 CSV·공통 데이터 잔차 |

용수철은 `python scripts/check_browser.py`로 검산한다. 감쇠진동 적합은 연구 커밋 `5cd7be8`의 입력으로 다시 빌드하고 예제 검사를 실행한다. 배포 시 [공통 서체와 수식](examples/physics/type/README.md), `fit/`과 `erica/`의 경로를 확인한다.
