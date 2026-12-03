# 변경 이력

이 프로젝트의 주요 변경 사항을 기록합니다. 형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 따릅니다.

## [Unreleased]

### 추가

- 원본 커밋 `7d37069` 기준 원문(`upstream/README.md`)과 번역 안내 블록을 넣은 README, NOTICE, MIT 라이선스
- 번역본과 원문의 제목·코드·링크를 대조하고 장별 진행률을 보여 주는 `scripts/check_translation.py`
- 문체·용어를 정한 TRANSLATION.md
- README 번역: 앞부분(소개·기여 안내·목차)과 장 제목 15개
- README 번역: CLI 도구 장(절 제목 18개, 목록 176개)
- README 번역: GUI 도구 장(절 제목 7개, 목록 24개)과 웹 도구 장(절 제목 19개, 목록 170개)
- README 번역: 시스템/서비스, 네트워크, 컨테이너/오케스트레이션, 매뉴얼/사용법/튜토리얼 장(절 제목 25개, 목록 172개)
- README 번역: 영감을 주는 목록 장(절 제목 4개, 목록 58개)과 블로그/팟캐스트/영상 장(절 제목 11개, 목록 75개)
- README 번역: 해킹/침투 테스트 장(절 제목 9개, 목록 202개)
- README 번역: 매일 보는 지식과 뉴스 장(목록 16개)과 그 밖의 치트시트 장(제목 10개, 목록 13개, 표·본문)
- README 번역: 셸 원라이너 1부(terminal~system-other 도구의 one-liner 제목 151개, 코드 주석, 옵션 설명)
- README 번역: 셸 원라이너 2부(curl~network-other 도구의 one-liner 제목 64개, 코드 주석, 옵션 설명)
- README 번역: 셸 원라이너 3부(git~perl 도구의 one-liner 제목 47개), 셸 트릭, 셸 함수. README 전체 번역 완료
- `check_translation.py`의 `OMIT`: 번역본에서 일부러 뺀 원문 구간을 구조 검사에서 제외

### 삭제

- README에서 원본 프로젝트 운영에 관한 내용(PRs welcome 배지, 기여하기, 코드 기여자, 후원자, RSS 피드와 업데이트, 할 일) 삭제. `*` 표시 설명은 번역 안내 블록으로 옮김

### 수정

- `check_translation.py --progress`가 두 줄로 나뉜 목록 항목(sslyze)을 번역된 것으로 세도록 수정
