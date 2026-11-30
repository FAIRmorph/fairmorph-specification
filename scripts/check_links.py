#!/usr/bin/env python3
"""Check the links, anchors and version of the FAIRmorph Specification.

Every relative link in the repository's Markdown must point to an existing file inside
the repository, and every fragment to a heading of its target, using the anchors GitHub
generates (the website generates the same). Links to this repository on GitHub are
checked the same way; other absolute links are not fetched. The version in the title of
spec/README.md must be the one named in 1.7 and have an entry in CHANGELOG.md.

Usage: python scripts/check_links.py
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/FAIRmorph/fairmorph-specification/"
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
LINK = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
CODE_SPAN = re.compile(r"(`+)(.+?)\1")


def markdown_files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.relative_to(ROOT).parts)


def prose_lines(path: Path) -> list[tuple[int, str]]:
    """Lines outside fenced code blocks, with their line numbers."""
    lines, fenced = [], False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            lines.append((number, line))
    return lines


def slug(heading: str) -> str:
    """The anchor GitHub (github-slugger) gives a heading."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # links and images: their text
    text = CODE_SPAN.sub(lambda m: m.group(2), text)
    text = re.sub(r"<[^>]+>", "", text).replace("*", "")
    kept = [c for c in text.lower() if c in " -_" or unicodedata.category(c)[0] in "LNM"]
    return "".join(kept).replace(" ", "-")


def anchors(path: Path) -> set[str]:
    found: set[str] = set()
    counts: dict[str, int] = {}
    for _, line in prose_lines(path):
        match = HEADING.match(line)
        if not match:
            continue
        base = slug(match.group(2))
        number = counts.get(base, 0)
        counts[base] = number + 1
        found.add(base if number == 0 else f"{base}-{number}")
    return found


def resolve(source: Path, target: str) -> tuple[Path, str] | None:
    """The local file a link points to and its fragment, or None for links not checked."""
    address, _, fragment = target.partition("#")
    if address.startswith(REPOSITORY):
        match = re.match(r"(?:blob|tree)/main/(.*)$", address[len(REPOSITORY):])
        if not match:
            return None
        return ROOT / match.group(1), fragment
    if re.match(r"^[a-z][a-z0-9+.-]*:", address, re.IGNORECASE) or address.startswith("/"):
        return None
    if not address:
        return source, fragment
    return (source.parent / address).resolve(), fragment


def check_links(files: list[Path]) -> tuple[list[str], int]:
    errors: list[str] = []
    checked = 0
    cache: dict[Path, set[str]] = {}
    for source in files:
        name = source.relative_to(ROOT).as_posix()
        for number, line in prose_lines(source):
            for target in LINK.findall(CODE_SPAN.sub("", line)):
                resolved = resolve(source, target)
                if resolved is None:
                    continue
                checked += 1
                path, fragment = resolved
                where = f"{name}:{number}: {target}"
                if not path.is_relative_to(ROOT):
                    errors.append(f"{where}: leaves the repository")
                elif not path.exists():
                    errors.append(f"{where}: no such file")
                elif fragment:
                    if path.suffix != ".md":
                        errors.append(f"{where}: anchor in a file that is not Markdown")
                    elif fragment not in cache.setdefault(path, anchors(path)):
                        errors.append(f"{where}: no heading with this anchor")
    return errors, checked


def check_version() -> tuple[list[str], str | None]:
    files = {name: ROOT / name for name in ("spec/README.md", "spec/01-overview.md", "CHANGELOG.md")}
    missing = [f"{name}: missing" for name, path in files.items() if not path.is_file()]
    if missing:
        return missing, None
    index, overview, changelog = (path.read_text(encoding="utf-8") for path in files.values())
    title = re.search(r"^# FAIRmorph Specification (v\d+\.\d+)\s*$", index, re.MULTILINE)
    if not title:
        return ["spec/README.md: the title does not name a version (# FAIRmorph Specification vX.Y)"], None
    version = title.group(1)
    errors = []
    if f"This document is *FAIRmorph Specification {version}*" not in overview:
        errors.append(f"spec/01-overview.md: 1.7 does not name {version}")
    if not re.search(rf"^## {re.escape(version)}\b", changelog, re.MULTILINE):
        errors.append(f"CHANGELOG.md: no entry for {version}")
    return errors, version


def main() -> int:
    files = markdown_files()
    errors, checked = check_links(files)
    version_errors, version = check_version()
    errors += version_errors
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    if errors:
        print(f"{len(errors)} error(s)", file=sys.stderr)
        return 1
    print(f"Checked {checked} links and anchors in {len(files)} Markdown files; version {version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
