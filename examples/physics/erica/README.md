# 실습실 배포 확인

[시작 페이지](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/)의 정적 원본은 gh-pages 브랜치의 erica/ 폴더에 있다. 복구본은 시작 파일과 다른 폴더에 푼다. 강의 저장소의 workshops/hanyang-erica-ai/instructor.md에 적은 1부 복구 명령으로 다시 만들 수 있다.

1. gh-pages를 별도 작업 폴더에 내려받아 루트에서 `python3 -m http.server 8000 --bind 127.0.0.1`을 실행한다.
2. Python Playwright와 Chromium을 준비한다. 비어 있는 임시 폴더에서 main 브랜치의 이 폴더에 있는 check.py를 절대 경로로 실행한다. 스크린샷과 다운로드한 CSV는 실행 위치에 저장된다.
3. 프로그램은 화면 폭 다섯 가지에서 19개 시간 구간, 첫 요청문 복사, 세 화면 전환, 반감기, 초기화와 가로 넘침을 검사한다. 배포 주소를 첫 인자로 주면 실제 사이트에서도 검사할 수 있다.
4. 다음 강의에서는 시간과 실습 경로를 바꾸고 새 QR을 생성한다. 수치와 그림은 새 연구 데이터에서 다시 계산한다. 다운로드 ZIP에 연락처나 개인 설정이 없는지 확인한다.
