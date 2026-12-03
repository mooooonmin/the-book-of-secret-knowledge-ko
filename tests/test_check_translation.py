from pathlib import Path

import check_translation as ct

ROOT = Path(__file__).resolve().parent.parent

ORIGINAL = """\
## :anger: &nbsp;Table of Contents

- **[CLI Tools](#cli-tools-toc)**

#### CLI Tools &nbsp;[<sup>[TOC]</sup>](#anger-table-of-contents)

<p>
&nbsp;&nbsp; <a href="https://www.zsh.org/"><b>Zsh</b></a> - is an interactive shell.<br>
</p>

###### Create a directory and change into it

```bash
# make it and cd
mkd() { mkdir -p "$@" && cd "$@"; }
ls -la  # list
```
"""

TRANSLATED = """\
## :anger: &nbsp;목차

<!-- ko-note:start -->
> [!NOTE]
> 번역 안내 [NOTICE](https://example.com/notice)
<!-- ko-note:end -->

- **[CLI 도구](#cli-도구-toc)**

#### CLI 도구 &nbsp;[<sup>[TOC]</sup>](#anger-목차)

<p>
&nbsp;&nbsp; <a href="https://www.zsh.org/"><b>Zsh</b></a> - 대화형으로 쓰도록 설계한 셸.<br>
</p>

###### 디렉터리를 만들고 바로 이동하기

```bash
# 만들고 이동
mkd() { mkdir -p "$@" && cd "$@"; }
ls -la  # 목록 보기
```
"""


def test_번역해도_구조가_같으면_통과():
    assert ct.compare(ORIGINAL, TRANSLATED) == []


def test_외부_링크가_바뀌면_실패():
    broken = TRANSLATED.replace("https://www.zsh.org/", "https://zsh.example/")
    errors = ct.compare(ORIGINAL, broken)
    assert any("링크 주소" in e for e in errors)


def test_코드가_바뀌면_실패():
    broken = TRANSLATED.replace("ls -la", "ls -l")
    errors = ct.compare(ORIGINAL, broken)
    assert any("코드 줄" in e for e in errors)


def test_제목이_빠지면_실패():
    broken = TRANSLATED.replace("###### 디렉터리를 만들고 바로 이동하기\n", "")
    errors = ct.compare(ORIGINAL, broken)
    assert any("제목 수준" in e for e in errors)


def test_코드_블록_경계가_깨지면_실패():
    broken = TRANSLATED.replace("```bash\n", "", 1)
    errors = ct.compare(ORIGINAL, broken)
    assert any("```" in e for e in errors)


def test_장별_진행률을_센다():
    # 목록 한 줄 + one-liner 제목 하나. 코드 블록 안의 주석은 세지 않는다.
    assert ct.progress(TRANSLATED) == [("CLI 도구", 2, 2)]
    assert ct.progress(ORIGINAL) == [("CLI Tools", 0, 2)]


def test_두_줄로_나뉜_목록_항목도_번역으로_센다():
    # 원문의 sslyze 항목처럼 </a>가 다음 줄에 있는 경우
    text = (
        "#### CLI 도구 &nbsp;\n"
        '&nbsp;&nbsp; <a href="https://example.com/x"><b>x\n'
        "</b></a> - 빠른 도구.<br>\n"
    )
    assert ct.progress(text) == [("CLI 도구", 1, 1)]


def test_번역본에서_뺀_원문_구간은_비교하지_않는다():
    contributing = (
        "## :information_source: &nbsp;Contributing\n\n"
        "Read [guide](https://example.com/contributing).\n\n"
        "### Code Contributors\n\n"
    )
    badge = (
        '<p align="center">\n'
        '  <a href="https://github.com/trimstray/the-book-of-secret-knowledge/pulls">\n'
        '    <img src="https://img.shields.io/badge/PRs-welcome.svg" alt="Pull Requests">\n'
        "  </a>\n"
        "</p>\n\n"
    )
    assert (
        ct.compare(badge + contributing + ORIGINAL, '<p align="center">\n</p>\n\n' + TRANSLATED)
        == []
    )


def test_뺄_구간이_원문에_모두_있다():
    # 원문을 새 커밋으로 바꿨을 때 OMIT 표시가 어긋나면 여기서 알려 줍니다.
    original = (ROOT / "upstream" / "README.md").read_text(encoding="utf-8")
    for pattern in ct.OMIT:
        assert pattern.search(original), pattern.pattern


def test_저장소의_번역본이_원문과_구조가_같다():
    original = (ROOT / "upstream" / "README.md").read_text(encoding="utf-8")
    translated = (ROOT / "README.md").read_text(encoding="utf-8")
    assert ct.compare(original, translated) == []
