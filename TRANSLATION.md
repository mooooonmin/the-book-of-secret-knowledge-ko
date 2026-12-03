# 번역 가이드

[trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge)를 한국어로 옮길 때 지키는 원칙과 용어입니다. 공통 번역 규칙(`.claude/rules/translation.md`)보다 이 파일이 우선합니다.

## 원칙

- **문체**: 소개 같은 본문 문단은 "~합니다"체로 쓴다.
- **목록 설명**: 도구·자료 목록의 설명(`<a ...><b>이름</b></a> - 설명`)은 명사형으로 끝낸다. 원문의 "is a ...", "a ..."는 옮기지 않는다.
  - 예: `is a fast reimplementation of Powerlevel9k ZSH theme.` → `Powerlevel9k ZSH 테마를 빠르게 다시 구현한 것.`
- **one-liner 제목**(`######`): "~하기" 형태로 쓴다.
  - 예: `Create a directory and change into it at the same time` → `디렉터리를 만들고 바로 그 안으로 이동하기`
- **제목**: 장(`####`)과 절(`#####`) 제목은 한국어로 옮긴다. 도구 이름만 있는 제목(`##### Tool: [curl](...)`)은 앵커(`#tool-curl`)를 지키려고 그대로 둔다. 다른 제목을 옮기면 앵커가 바뀌므로 목차 링크를 함께 고친다.
- **용어**: 아래 용어집을 따른다. 본문 문단에서는 처음 나올 때만 `한국어(English)` 형태로 원어를 함께 적는다. 목록 설명처럼 짧은 글에서는 원어를 생략해도 된다.
- **고유명사**: 사람·책·제품·라이브러리·도구 이름은 영어 그대로 둔다.
- **코드**: 코드, 명령어, 옵션, 경로, 문자열 리터럴은 바꾸지 않는다. 코드 블록 안의 주석(`#`로 시작하는 줄, 두 칸 이상 띄운 뒤의 줄 끝 `#` 주석)만 한국어로 옮긴다.
- **구조**: 제목 수준, 목록, HTML 태그(`<p>`, `<br>`, `&nbsp;`), 이미지는 원본과 똑같이 유지한다.
- **뺀 부분**: 원본 프로젝트 운영에 관한 내용(PRs welcome 배지, 기여 안내, 기여자·후원자, 커밋 RSS 피드, 할 일)은 옮기지 않고 번역 안내 블록에서 원본 저장소를 가리킨다. 뺀 원문 구간은 `scripts/check_translation.py`의 `OMIT`에 적어 구조 검사에서 제외한다.
- **링크**: 외부 링크는 원본 그대로 둔다. 일시적으로 접속할 수 없다는 `*` 표시도 그대로 둔다.
- **굵은 글씨와 조사**: `**...)**를`처럼 닫는 `**` 앞이 문장 부호이고 바로 뒤에 한글이 붙으면 GitHub에서 굵게 표시되지 않는다. `**[기여 안내](...)** 문서를`처럼 띄우거나 문장을 바꾼다.
- **원문 오류**: 명백한 오타는 바로잡아 옮기고, 링크가 죽은 것 같아도 지우지 않는다.

`python -I scripts/check_translation.py`가 제목·코드·링크가 원문과 같은지 검사한다.

## 용어집

| 영어 | 한국어 |
|---|---|
| cheatsheet | 치트시트 |
| one-liner | 원라이너 (제목에서는 one-liner) |
| shell | 셸 |
| prompt (셸) | 프롬프트 |
| framework | 프레임워크 |
| wrapper | 래퍼 |
| proxy | 프록시 |
| reverse proxy | 리버스 프록시 |
| load balancer | 로드 밸런서 |
| penetration testing, pentest | 침투 테스트 |
| pentester | 침투 테스터 |
| security researcher | 보안 연구자 |
| vulnerability | 취약점 |
| exploit | 익스플로잇 |
| payload | 페이로드 |
| reconnaissance, recon | 정찰 |
| OSINT | OSINT(공개 출처 정보 수집) |
| fuzzer | 퍼저 |
| sniffer | 스니퍼 |
| packet | 패킷 |
| traffic | 트래픽 |
| resolver (DNS) | 리졸버 |
| certificate | 인증서 |
| hardening | 하드닝(보안 강화) |
| container | 컨테이너 |
| orchestration | 오케스트레이션 |
| manual | 매뉴얼 |
| howto | 사용법 |
| repository | 저장소 |
| open source | 오픈소스 |
| command-line | 명령줄 |
| file system | 파일 시스템 |
| subdomain | 하위 도메인 |
| load testing | 부하 테스트 |
| brute forcer (디렉터리·DNS) | 무차별 탐색 도구 |
| swiss army knife | 맥가이버 칼 |
