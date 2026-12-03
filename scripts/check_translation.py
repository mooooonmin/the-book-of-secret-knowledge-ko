"""번역본 README.md가 원문(upstream/README.md)과 구조가 같은지 검사하고 번역 진행률을 보여 줍니다.

같아야 하는 것:
- 제목 수준의 순서
- 코드 블록 개수와 코드 줄 (주석 줄과 줄 끝 주석은 번역할 수 있으므로 빼고 비교)
- 외부 링크와 이미지 주소의 순서
  (앵커 링크 `#...`는 제목 번역으로 바뀌므로 빼고, 링크 검사에서 따로 확인)

번역 안내 블록(`<!-- ko-note:start -->` ~ `<!-- ko-note:end -->`)은
번역본에만 있으므로 비교에서 뺍니다. 원본 프로젝트 운영에 관한 원문 구간(OMIT)은
번역본에서 지웠으므로 원문 쪽에서 빼고 비교합니다.

사용법:
    python -I scripts/check_translation.py              # 구조 검사, 다르면 종료 코드 1
    python -I scripts/check_translation.py --progress   # 장별 번역 진행률도 출력
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_BLOB = "https://github.com/trimstray/the-book-of-secret-knowledge/blob/master/"

NOTE_BLOCK = re.compile(r"<!-- ko-note:start -->.*?<!-- ko-note:end -->\n?", re.DOTALL)
# 번역본에서 지운 원문 구간. 원본 저장소 운영(기여, 후원, 커밋 피드, 할 일)에 관한 내용입니다.
OMIT = [
    # "PRs welcome" 배지
    re.compile(
        r'^  <a href="https://github\.com/trimstray/the-book-of-secret-knowledge/pulls">\n'
        r".*?\n  </a>\n",
        re.MULTILINE | re.DOTALL,
    ),
    # Contributing, Code/Financial Contributors, RSS Feed & Updates, ToDo
    re.compile(
        r"^## :information_source: &nbsp;Contributing\n.*?(?=^## :anger: )",
        re.MULTILINE | re.DOTALL,
    ),
]
HEADING = re.compile(r"^(#{1,6}) ")
FENCE = re.compile(r"^\s*```")
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
HTML_LINK = re.compile(r"""(?:href|src)="([^"]+)\"""")
TRAILING_COMMENT = re.compile(r"\s{2,}#.*$")
HANGUL = re.compile(r"[가-힣]")
LIST_ENTRY = re.compile(r"^&nbsp;&nbsp; <a href=")


@dataclass
class Structure:
    headings: list[tuple[int, int]] = field(default_factory=list)  # (줄 번호, 수준)
    code: list[tuple[int, str]] = field(default_factory=list)  # (줄 번호, 코드 줄)
    fences: int = 0
    links: list[tuple[int, str]] = field(default_factory=list)  # (줄 번호, 주소)


def normalize_link(target: str) -> str | None:
    """비교할 주소를 돌려줍니다. 앵커만 있는 링크는 None."""
    if target.startswith("#"):
        return None
    if target.startswith(("http://", "https://", "mailto:")):
        return target
    # 원문의 상대 경로는 원본 저장소 주소로 바꿔 비교합니다(번역본은 없는 파일을 원본 주소로 링크).
    if Path(ROOT / target.split("#")[0]).exists():
        return target
    return UPSTREAM_BLOB + target


def code_line(line: str) -> str | None:
    """비교할 코드 줄을 돌려줍니다. 주석만 있는 줄과 빈 줄은 None."""
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return None
    return TRAILING_COMMENT.sub("", line).rstrip()


def parse(text: str) -> Structure:
    result = Structure()
    in_code = False
    for no, line in enumerate(NOTE_BLOCK.sub("", text).splitlines(), start=1):
        if FENCE.match(line):
            in_code = not in_code
            result.fences += 1
            continue
        if in_code:
            kept = code_line(line)
            if kept is not None:
                result.code.append((no, kept))
            continue
        if match := HEADING.match(line):
            result.headings.append((no, len(match.group(1))))
        for target in MD_LINK.findall(line) + HTML_LINK.findall(line):
            if (normalized := normalize_link(target)) is not None:
                result.links.append((no, normalized))
    return result


def without_omitted(original: str) -> str:
    """원문에서 번역본이 일부러 뺀 구간(OMIT)을 지운 글을 돌려줍니다."""
    for pattern in OMIT:
        original = pattern.sub("", original, count=1)
    return original


def compare(original: str, translated: str) -> list[str]:
    a, b = parse(without_omitted(original)), parse(translated)
    errors: list[str] = []
    if a.fences != b.fences:
        errors.append(f"코드 블록 경계(```) 개수가 다릅니다: 원문 {a.fences}, 번역 {b.fences}")
    for kind, left, right in (
        ("제목 수준", a.headings, b.headings),
        ("코드 줄", a.code, b.code),
        ("링크 주소", a.links, b.links),
    ):
        for (no_a, val_a), (no_b, val_b) in zip(left, right, strict=False):
            if val_a != val_b:
                errors.append(
                    f"{kind}가 처음 달라지는 곳: 원문 {no_a}줄 {val_a!r} / 번역 {no_b}줄 {val_b!r}"
                )
                break
        else:
            if len(left) != len(right):
                errors.append(f"{kind} 개수가 다릅니다: 원문 {len(left)}, 번역 {len(right)}")
    return errors


def progress(translated: str) -> list[tuple[str, int, int]]:
    """장(#### 제목)별로 (장 이름, 번역된 항목 수, 전체 항목 수)를 돌려줍니다.

    항목은 도구 목록의 한 줄(설명에 한글이 있으면 번역됨)과 one-liner 제목(######)입니다.
    `</a>`가 다음 줄에 있는 목록 항목은 두 줄을 하나로 봅니다.
    """
    rows: list[tuple[str, int, int]] = []
    in_code = False
    lines = NOTE_BLOCK.sub("", translated).splitlines()
    for i, line in enumerate(lines):
        if FENCE.match(line):
            in_code = not in_code
            continue
        if in_code:
            continue
        if line.startswith("#### "):
            rows.append((line[5:].split("&nbsp;")[0].strip(), 0, 0))
            continue
        if LIST_ENTRY.match(line):
            if "</a>" not in line and i + 1 < len(lines):
                line += lines[i + 1]
            text = line.split("</a>", 1)[-1]
        elif line.startswith("###### "):
            text = line[7:]
        else:
            continue
        if rows:
            name, done, total = rows[-1]
            rows[-1] = (name, done + bool(HANGUL.search(text)), total + 1)
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--original", type=Path, default=ROOT / "upstream" / "README.md")
    parser.add_argument("--translated", type=Path, default=ROOT / "README.md")
    parser.add_argument("--progress", action="store_true", help="장별 번역 진행률 출력")
    args = parser.parse_args(argv)

    translated = args.translated.read_text(encoding="utf-8")
    errors = compare(args.original.read_text(encoding="utf-8"), translated)
    for error in errors:
        print(f"[구조] {error}")
    if args.progress:
        for name, done, total in progress(translated):
            if total:
                print(f"{name}: {done}/{total}")
    if errors:
        return 1
    print("구조 검사 통과: 제목·코드 블록·링크가 원문과 같습니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
