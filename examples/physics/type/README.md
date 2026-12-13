# 실험실 서체와 수식

본문은 [Pretendard Variable 1.3.9](https://github.com/orioncactus/pretendard/tree/v1.3.9) 원본을 사용한다. [SIL Open Font License 1.1](OFL.txt)이 적용된다. 제목과 핵심 수치는 900, 본문 강조는 740으로 지정한다.

수식은 .equation 요소마다 LaTeX 한 줄을 작성한다. HTML의 부등호와 앰퍼샌드는 이스케이프한다. equations.js가 [KaTeX 0.16.22](https://github.com/KaTeX/KaTeX/tree/v0.16.22)의 displayMode로 렌더링한다. 정적 배포에 필요한 스크립트와 CSS, WOFF2 글꼴은 math/에 있으며 [라이선스](math/LICENSE)를 동봉한다.

배포 시 type 폴더를 gh-pages 루트에 복사하고 용수철 실험실의 ../type/ 경로를 ./type/으로 바꾼다. fit/ 화면은 ../type/을 유지한다.
