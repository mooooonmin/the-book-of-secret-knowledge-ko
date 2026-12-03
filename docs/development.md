# 저장소 작업 방법

번역본은 루트의 [README.md](../README.md) 하나입니다. 이 문서는 번역을 이어 가거나 검사를 돌리는 방법을 다룹니다.

## 시작하기

필요한 것: Python 3.11 이상, `requirements-dev.txt`의 ruff·pytest

```bash
pip install -r requirements-dev.txt
python -I scripts/check_translation.py --progress   # 원문과 구조 대조 + 장별 번역 진행률
ruff format .                                       # 포맷
ruff check --fix .                                  # 린트
python -m pytest tests                              # 테스트 (번역본 구조 검사 포함)
python -I scripts/repo_checks.py --docs-exclude upstream   # 저장소 규칙 검사 (링크·앵커 포함)
```

`upstream/README.md`는 원문 그대로라 원본에만 있는 파일(`.github/CONTRIBUTING.md`)을 가리킵니다. 그래서 링크 검사에서 뺍니다. 훅(`.claude/settings.json`, `.codex/hooks.json`)과 CI(`checks.yml`)도 같은 옵션을 씁니다.

환경 변수는 쓰지 않습니다.

## 구조

```
README.md                    번역본 (원문 README와 같은 구조, 위쪽에 번역 안내 블록. 원본 운영 절은 뺌)
upstream/README.md           번역 기준 원문 (원본 커밋 7d37069). 고치지 않음
scripts/check_translation.py 번역본과 원문의 제목·코드·링크 대조, 진행률 출력
tests/                       check_translation 테스트
static/img/                  원본 이미지
TRANSLATION.md               문체·용어
NOTICE, LICENSE.md           번역 안내, 원본 MIT 라이선스
```

## 번역 이어 가기

1. `python -I scripts/check_translation.py --progress`로 남은 장을 확인합니다.
2. 장 하나를 [TRANSLATION.md](../TRANSLATION.md)에 맞춰 옮기고, 위 검사를 모두 돌립니다.
3. 작업 브랜치(`translate/<장>`)에 `docs(ko): <장 이름> 번역`으로 커밋하고 PR을 엽니다.

## 원문이 바뀌었을 때

원본은 2024-11-19 이후 바뀌지 않았습니다. 바뀌면 `upstream/README.md`를 새 커밋 기준으로 교체하고, `check_translation.py`가 알려 주는 차이를 번역본에 반영한 뒤 README 안내 블록과 NOTICE의 기준 커밋을 고칩니다.
