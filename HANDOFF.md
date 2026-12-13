# 세션 인계

[감쇠진동 교보재](examples/physics/damped-oscillation/README.md)는 연구 커밋 5cd7be8의 합성 관측값과 모델을 사용한다. build.py로 생성하고 tests/check.py로 Chromium 세 화면 크기에서 검증했다. 초기 RMSE는 0.038 mm이다.

배포 파일은 gh-pages 브랜치 루트의 index.html이다. 이후에는 연구 원본 변경 시 버전과 해시를 갱신하고 재검증한다. Bayesian Machine Scientist는 개념 소개에만 사용한다.

## 용수철 실험실

[실습 절차](examples/physics/spring-lab/README.md). gh-pages 루트에는 spring-lab/index.html, fit/에는 기존 damped-oscillation/index.html을 둔다. 320, 390, 1280px 검사와 연구용 read/fit 연동을 확인했다. 다음에는 실제 수업에서 확보한 익명 피드백으로 초기 조건을 조정한다.
