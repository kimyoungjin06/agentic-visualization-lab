# 세션 인계

[감쇠진동 교보재](examples/physics/damped-oscillation/README.md)는 연구 커밋 5cd7be8의 합성 관측값과 모델을 사용한다. build.py로 생성하고 tests/check.py로 Chromium 세 화면 크기에서 검증했다. 초기 RMSE는 0.038 mm이다.

배포 파일은 gh-pages 브랜치 루트의 index.html이다. 이후에는 연구 원본 변경 시 버전과 해시를 갱신하고 재검증한다. Bayesian Machine Scientist는 개념 소개에만 사용한다.

## 용수철 실험실

[실습 절차](examples/physics/spring-lab/README.md). gh-pages 루트에는 spring-lab/index.html, fit/에는 기존 damped-oscillation/index.html을 둔다. 320, 390, 1280px 검사와 연구용 read/fit 연동을 확인했다. 다음에는 실제 수업에서 확보한 익명 피드백으로 초기 조건을 조정한다.

## 공기저항과 화면 색상

자유 실험에만 정지 공기의 항력과 반복 가능한 수직 바람을 추가했다. 두 화면의 남색과 파란색은 ERICA에서 착안한 교육용 팔레트다. 두 tests/check.py와 spring-lab/tests/air.py를 3개 너비에서 검증했다. 다음에는 실제 장치와 비교하려면 유효 항력 면적과 기류부터 측정한다.

## 공기 효과 비교 UI

자유 실험에서 공기 옵션을 바꾸면 변위 차이를 µm로 표시한다. 측정 중 변경은 이전 기록 한 건을 보관하고 새 시계열을 시작한다. tests/air.py로 측정 중, 일시정지, 완료 후 터치 전환 및 이전 CSV 다운로드를 확인했다.

## 실험실 텍스트 스타일

두 실습은 examples/physics/type의 공통 서체와 CSS를 사용한다. 320, 390, 768, 1024, 1280px에서 글꼴 로딩과 가로 넘침을 확인했다. 배포 경로는 type/README.md를 따른다.

## 수식과 강조

본문용 Pretendard 원본과 KaTeX를 자체 호스팅한다. 두 화면의 수식 17개는 320~1280px에서 확인했다. 수식 수정과 배포 시 examples/physics/type/README.md를 참조한다.

## 설계 기준 인계

[설계 기준](DESIGN.md)을 추가하고 지침 연결과 필수 파일 검사를 확인했다. 화면 변경은 없었다. 다음 배포에서 공기저항과 잡음의 효과를 따로 검증한다.

- 새 본문은 Pretendard의 부분 굵기로 강조한다. DESIGN.md의 예시와 지침 연결을 확인했다. 기존 화면과 발표 원본은 변경하지 않았다.

## 공개 기본값과 개인화

[사용 안내](HARNESS.md)에서 시작한다. 공통 스킬 네 개와 분야별 절차를 연결했다. 설정 유무와 중복 생성 방지를 별도 복사본에서 검사했다. 다음 프로젝트는 scripts/harness.py new로 작업 기록을 만들고 원본 예제를 보존한다.

## ERICA 현장판

gh-pages 브랜치의 erica/ 폴더에 참가자 페이지, 파일 두 개, 실습별 요청문과 세 독립 세션의 HTML을 배포했다. 루트 실험과 fit/을 갱신할 때 erica/ 및 type/을 유지한다. Figma에서 표시한 포락선의 절반 지점은 1.16초와 2.31초이다. 연구용 scripts/check_transfer.py로 모델과 실습 데이터의 일치를 확인했다.

## ERICA 실험 프리셋

[제작 요청문](.agents/skills/interactive-simulation/prompt.md)과 [용수철](examples/physics/spring-lab/README.md)을 연결했다. spring-lab이 Pages 루트이며 기존 피팅은 fit/이다. 강의 시연은 erica/에서 시작한다.

## 재현 검사와 공개 전 검토

[냉각 예제](examples/physics/cooling/README.md)로 주제가 바뀌어도 단위와 검산값을 인계하는지 확인한다. [독립 검토](HARNESS.md#독립-검토)는 스테이지에 올린 파일을 기준으로 한다. 로컬 검토 기록은 커밋하지 않는다.

공기저항과 잡음은 python scripts/check_browser.py로 분리해서 검사한다. Chromium에서 너비 320·390·768·1024·1280px와 CSV 401행을 대조했다. 실제 모바일 기기 검증은 별도다.

## ERICA 용수철 랩미팅 웹 보고서

[웹 보고서](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/lab-meeting/)의 정적 원본은 `examples/physics/erica/lab-meeting/`에 있다. KRISS 데이터북의 장별 목차와 절 바로가기를 참고했다. 자유진동 조작, 항력과 잡음의 모의 기록 비교, 블라인드 추정과 공통 합성 데이터 잔차를 제공한다.

Chromium의 320·390·600·768·1024·1280·1440px 화면에서 가로 넘침과 탐색을 점검했다. 키보드 조작, 재생·정지·초기화, CSV 401행, 항력 차이 10.84 µm, 공통 데이터 잔차 RMSE 0.038 mm를 검산했다. 배포할 때 같은 파일을 gh-pages의 `erica/lab-meeting/`에 복사하며 참가자 페이지의 용수철 실습 단계에서 연결한다.
