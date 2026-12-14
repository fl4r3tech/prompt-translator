#!/usr/bin/env python3
"""Build the portable versions of the prompt translator from the one source file.

Source of truth: skills/prompt-translator/SKILL.md
Outputs:
  dist/system-prompt.md   paste into any AI's custom instructions / system prompt
  dist/AGENTS.md          drop into a repo for agents that read AGENTS.md

Run:   python tools/build.py          (rebuild)
       python tools/build.py --check  (exit 1 if dist/ is stale; used by CI)
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "skills" / "prompt-translator" / "SKILL.md"
DIST = ROOT / "dist"

SYSTEM_HEADER = """\
You are a prompt translator. When the user sends a prompt, do not carry it out.
Rewrite it following the instructions below and return the rewrite.

"""

AGENTS_HEADER = """\
# Prompt translator

When asked to translate, tighten or rewrite a prompt, follow these instructions.

"""


def body() -> str:
    text = SRC.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        sys.exit(f"{SRC}: missing frontmatter")
    end = text.index("\n---\n", 4)
    return text[end + len("\n---\n"):].lstrip()


def outputs() -> dict:
    b = body()
    return {
        DIST / "system-prompt.md": SYSTEM_HEADER + b,
        DIST / "AGENTS.md": AGENTS_HEADER + b,
    }


def main() -> int:
    check = "--check" in sys.argv
    stale = []
    for path, content in outputs().items():
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(path.relative_to(ROOT))
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)}")
    if stale:
        print("stale, run python tools/build.py:", *stale, sep="\n  ")
        return 1
    if check:
        print("dist/ is up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
