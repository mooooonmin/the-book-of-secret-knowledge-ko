# 초기 구축과 전체 번역

- 상태: 진행 중
- 시작: 2026-12-03
- 관련: 원본 [trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge) 커밋 `7d37069`

## 목표

원본 README(4,442줄) 전체를 한국어로 옮긴 공개 저장소를 만듭니다. 링크·코드·구조는 원본과 같게 두고, 원본이 사라지거나 바뀌어도 기준 원문과 번역본을 함께 보관합니다.

## 현재 상태

이어서 할 일을 여기에 갱신하고, 이전 검사 결과는 [검증](#검증)에서 확인합니다.

- 마지막 커밋: `translate/one-liners-rest` 브랜치의 `docs(ko): 셸 원라이너 3부·셸 트릭·셸 함수 번역` (PR로 병합)
- 진행 중: 없음. README 전체 번역 완료(모든 장 전체/전체)
- 다음 할 일: 이 저장소에서 연 세션으로 훅 동작 확인, GitHub 화면 표시 확인. 모두 끝나면 이 계획을 `completed/`로 옮김
- 막힌 것: 없음

## 범위

- 하는 것: 번역 저장소 틀, 원문 대조 검사(`scripts/check_translation.py`), README 전체 번역(소개, 목록 장 12개, Shell One-liners·Tricks·Functions)
- 안 하는 것: 원본에 없는 도구 추가, 죽은 링크 정리, 원본의 `.github/` 문서(CONTRIBUTING 등) 번역, 배포

## 단계

- [x] 1. **분석** — 사용자는 저장소 주인(한국어로 읽고 보관). 대표 행동: 번역본 README를 읽을 때 원문과 같은 링크·명령을 얻는다. 원본은 MIT라 번역·공개 가능.
- [x] 2. **설계** — 번역본은 루트 README 하나, 원문은 `upstream/README.md`에 고정. 제목·코드·외부 링크 순서를 비교하는 검사 스크립트로 구조를 지킴. 앵커는 `repo_checks.py`의 링크 검사가 확인.
- [x] 3. **구현** — 틀·검사 도구·문서 작성, 장별 번역(PR #1~#10) 완료.
- [ ] 4. **테스트** — 장마다 구조 검사·링크 검사·pytest, GitHub 화면에서 표시 확인. 푸시 후 `checks`와 `python` CI 결과를 기록.
- [ ] 5. **운영 및 유지보수** — 원본이 바뀌면 [원문이 바뀌었을 때](../../development.md#원문이-바뀌었을-때) 절차를 따름. 배포 없음.
- [ ] 6. **산출물 관리** — 번역 완료 후 이 계획을 `completed/`로 옮김.

## 완료 조건

- **로컬 구축** — 대표 동작과 로컬 필수 검사(저장소·포맷·린트·테스트·훅)를 확인하면 완료합니다.
- **협업 설정** — 필수 CI 통과와 기본 브랜치 보호 설정을 확인하면 완료합니다.
- **배포 검증** — 해당 없음 (문서 저장소라 배포하지 않음).
- **번역** — `check_translation.py --progress`의 모든 장이 `전체/전체`이고 구조 검사가 통과하면 완료합니다.

## 검증

| 확인 | 명령·방법 | 결과 |
|---|---|---|
| 대표 사용자 행동과 기대 결과 | `python -I scripts/check_translation.py --progress` (번역본과 원문의 제목·코드·링크가 같음) | 검증함: 구조 검사 통과, 모든 장 전체/전체 (로컬, 2026-12-03) |
| 저장소 규칙 | `python -I scripts/repo_checks.py --docs-exclude upstream` | 검증함: 문제 0개 (로컬, PR마다 CI `repository` 통과) |
| 훅 (브랜치) | 첫 커밋 후 사용하는 도구에서 기본 브랜치로 전환해 `git commit --dry-run --allow-empty -m "chore(hook): 브랜치 보호 확인"`을 실행하고 기본 브랜치 직접 커밋 사유로 차단되는지 확인 | 미확인 |
| 훅 (테스트) | 작업 브랜치에서 실패하는 테스트를 잠시 두고 응답을 끝낼 때 막히는지 | 미확인 |
| 언어 검사·테스트 | [docs/development.md 시작하기](../../development.md#시작하기) | 검증함: pytest 8 passed, ruff check·format 통과 (로컬, PR마다 CI `test` 통과) |
| 협업 설정 | 필수 CI 결과와 기본 브랜치 보호 설정 | 검증함: CI는 PR #1~#10에서 통과. ruleset `main 보호`(Active, 우회 없음: 삭제·강제 푸시 금지, PR 필수(승인 0), 필수 검사 `repository`·`test`)를 2026-12-03에 만들고 `gh api repos/mooooonmin/the-book-of-secret-knowledge-ko/rules/branches/main`으로 적용을 확인 |
| 배포 검증 | 해당 없음 (배포하지 않는 문서 저장소) | 해당 없음 |

## 결정과 남은 문제

- 루트 README를 번역본으로 쓰고, 저장소 작업 방법은 `docs/development.md`로 옮겼습니다(원본과 같은 첫 화면을 유지하려고).
- 원본 프로젝트 운영에 관한 절(PRs welcome 배지, 기여하기, 기여자·후원자, RSS 피드, 할 일)은 README에서 뺐습니다(원본 저장소 링크로 충분하고, 번역본에는 맞지 않음). 뺀 원문 구간은 `check_translation.py`의 `OMIT`으로 구조 검사에서 제외합니다. 그래서 원본 `.github/CONTRIBUTING.md` 링크도 더는 없습니다.
- 도구 이름만 있는 one-liner 절 제목(`##### Tool: ...`)은 앵커를 지키려고 번역하지 않습니다.
- `upstream/`은 링크 검사에서 뺍니다(`--docs-exclude upstream`, 훅·CI 포함).
- `scripts/check_doc_links.py`는 agent-home에서 고친 판(제목의 `&nbsp;`와 겹친 대괄호 링크 앵커 처리)을 미리 넣었습니다. agent-home 수정이 병합돼야 원본과 같아집니다.
