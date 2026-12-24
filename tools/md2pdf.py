#!/usr/bin/env python3
"""Render a hand-written markdown document to a multi-page A4 PDF.

    python tools/md2pdf.py INPUT.md OUTPUT.pdf [--css FILE] [--lang en]

pandoc builds the HTML, WeasyPrint prints it, and every typographic decision
lives in the stylesheet, so the same source re-renders with a different look.

Two conventions are applied on the way to pandoc, because they are how these
documents are actually written by hand:

  * The first block (everything before the first blank line) is the title
    block: line 1 is the title, line 2 the subtitle, line 3 the byline. A
    byline of the form "Name — Date" is split into author and date.
  * A run of lines starting with an em dash ("— ") becomes a bullet list, so
    the dash reads as a marker instead of running into the previous line.
    Continuation lines keep their indent.

Nothing else is rewritten — the input file is never modified.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from weasyprint import CSS, HTML

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"

DASH = "— "
CONTINUATION = (" ", "\t")


def split_title_block(lines: list[str]) -> tuple[list[str], dict[str, str]]:
    """Take the leading block as title / subtitle / byline metadata."""
    end = 0
    while end < len(lines) and lines[end].strip():
        end += 1

    block = [line.strip() for line in lines[:end]]
    if not 1 <= len(block) <= 3:
        return lines, {}

    meta = {"title": block[0]}
    if len(block) >= 2:
        meta["subtitle"] = block[1]
    if len(block) == 3:
        author, sep, date = block[2].partition("—")
        if sep:
            meta["author"] = author.strip()
            meta["date"] = date.strip()
        else:
            meta["author"] = block[2]

    return lines[end:], meta


def dash_bullets(lines: list[str]) -> list[str]:
    """Turn runs of em-dash lines into a markdown list."""
    out: list[str] = []
    in_run = False

    for line in lines:
        if line.startswith(DASH):
            # Blank line only before the run: blank lines between items make a
            # loose list (<li><p>…</p></li>), which breaks the hanging marker.
            if not in_run and out and out[-1].strip():
                out.append("")
            out.append("- " + line[len(DASH):])
            in_run = True
        elif in_run and line.startswith(CONTINUATION) and line.strip():
            out.append(line)
        else:
            in_run = False
            out.append(line)

    return out


def normalise(lines: list[str]) -> list[str]:
    """Mark numbered all-caps section titles and deliverable lines."""
    out = []
    for line in lines:
        stripped = line.strip()
        number, dot, rest = stripped.partition(". ")
        if dot and number.isdigit() and rest[:1].isupper():
            out.append(f"## {number}. {rest}")
        elif stripped.startswith("Deliverable ") and "—" in stripped:
            out.append(f"**{stripped}**")
        else:
            out.append(line)
    return out


def front_matter(meta: dict[str, str]) -> str:
    if not meta:
        return ""
    lines = ["---"]
    lines += [f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in meta.items()]
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def render(source: Path, output: Path, css: Path, lang: str) -> int:
    lines = source.read_text().splitlines()
    body, meta = split_title_block(lines)
    body = normalise(dash_bullets(body))

    BUILD.mkdir(exist_ok=True)
    markdown = BUILD / f"{source.stem}.proposal.md"
    markdown.write_text(front_matter(meta) + "\n".join(body).strip() + "\n")

    html_path = BUILD / f"{source.stem}.proposal.html"
    subprocess.run(
        [
            "pandoc", str(markdown),
            "--from", "markdown+smart",
            "--to", "html",
            "--standalone",
            "--template", str(ROOT / "templates" / "proposal.html"),
            "--metadata", f"lang={lang}",
            "-o", str(html_path),
        ],
        cwd=ROOT,
        check=True,
    )

    document = HTML(filename=str(html_path)).render(stylesheets=[CSS(filename=str(css))])
    document.write_pdf(str(output))
    return len(document.pages)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path, help="input markdown file")
    parser.add_argument("output", type=Path, help="output PDF file")
    parser.add_argument("--css", type=Path, default=ROOT / "styles" / "proposal.css")
    parser.add_argument("--lang", default="en")
    args = parser.parse_args()

    if not args.source.exists():
        sys.exit(f"ABORT: no such file: {args.source}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    pages = render(args.source, args.output, args.css, args.lang)
    print(f"OK: {args.output} ({pages} pages)")


if __name__ == "__main__":
    main()
