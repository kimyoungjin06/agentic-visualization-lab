# 실습실 배포 확인

[시작 페이지](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/)의 정적 원본은 gh-pages 브랜치의 erica/ 폴더에 있다. 복구본은 시작 파일과 다른 폴더에 푼다. 강의 저장소의 workshops/hanyang-erica-ai/instructor.md에 적은 1부 복구 명령으로 다시 만들 수 있다.

1. gh-pages를 별도 작업 폴더에 내려받아 루트에서 `python3 -m http.server 8000 --bind 127.0.0.1`을 실행한다.
2. Python Playwright와 Chromium을 준비한다. 비어 있는 임시 폴더에서 main 브랜치의 이 폴더에 있는 check.py를 절대 경로로 실행한다. 스크린샷과 다운로드한 CSV는 실행 위치에 저장된다.
3. 프로그램은 화면 폭 다섯 가지에서 21개 시간 구간, 첫 요청문 복사, 세 화면 전환, 반감기, 초기화와 가로 넘침을 검사한다. 배포 주소를 첫 인자로 주면 실제 사이트에서도 검사할 수 있다.
4. 다음 강의에서는 시간과 실습 경로를 바꾸고 새 QR을 생성한다. 수치와 그림은 새 연구 데이터에서 다시 계산한다. 강의 저장소의 `python scripts/check_participant_packages.py 배포_폴더/erica`로 세 ZIP의 허용 파일과 재개 절차를 확인한다.

## 용수철 랩미팅 보고서

[웹 보고서](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/lab-meeting/)에서 감쇠계수를 조작하고, 공기저항과 잡음의 효과 및 두 CSV 검산 경로를 확인합니다. 원본 실험은 같은 GitHub Pages의 루트에서 열립니다.

배포할 때 이 디렉터리의 `lab-meeting/`을 `gh-pages` 브랜치의 `erica/lab-meeting/`에 복사합니다. HTML, 서체, JavaScript와 이미지를 GitHub Pages에서 자체 제공하며 빌드 단계는 없습니다. 공통 데이터의 출처는 ERICA `start.zip`의 `lab/data/01.csv`입니다. 항력·잡음·블라인드 자료는 배포 실험의 50 Hz 모의 기록입니다.
