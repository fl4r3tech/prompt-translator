#!/usr/bin/env python3
"""Mechanical checks for a translated prompt.

The translator's pre-flight checklist mixes judgement calls with things a script
can catch. This catches the mechanical ones, so they never depend on someone
remembering to look.

Usage:
  python tools/lint_prompt.py translated.txt        # one prompt per file
  python tools/lint_prompt.py tests/translations/   # every .txt in a folder
Exit code 1 if any check fails.
"""
import pathlib
import re
import sys

CHECKS = [
    # (name, predicate returning an error string or None)
    ("no shouting",
     lambda t: shouting(t)),
    ("no emphasis words",
     # Case-sensitive on purpose: "CRITICAL:" is emphasis, "critical path" is a term.
     lambda t: hit(t, r"\b(CRITICAL|IMPORTANT|YOU MUST|NEVER EVER)\b|!!+", flags=0)),
    ("no outdated effort phrases",
     lambda t: hit(t, r"think (step by step|hard|harder)|don'?t be lazy|keep going until (it'?s )?done|take a deep breath")),
    ("no per-step re-testing",
     lambda t: hit(t, r"(after|before) (every|each) (edit|change|step)[^.\n]*\b(test|check|verify)"
                      r"|\b(test|check|verify)\w*\b[^.\n]*(after|before) (every|each) (edit|change|step)"
                      r"|read (all|every)[^.\n]*(before|after) (every|each)")),
    ("no blanket ask-first",
     lambda t: hit(t, r"always ask (me )?(first|before)|stop (and wait )?for (my )?review after")),
    ("has a finish line",
     lambda t: None if re.search(r"done[_ ]when|done when|finished when|acceptance criteria|<done|verify|show (the|both) output|prove|evidence", t, re.I)
     else "no done/verify criteria found (fine only for pure Q&A; add `lint: qa` to skip)"),
    ("placeholders are well-formed",
     lambda t: hit(t, r"\[\[\s*\]\]|\[\[[^\]]*$")),
    ("fill-ins are guarded",
     # Real-prompt testing: blanks sent unfilled came back as "TBD" everywhere, or the
     # example inside the brackets was taken as the user's decision.
     lambda t: None if not re.search(r"\[\[[^\]\n]+\]\]", t) or FILL_IN_GUARD in t
     else "has [[fill-ins]] but no fill-in guard line (see Output format in SKILL.md)"),
]

FILL_IN_GUARD = ("If any text in double square brackets is still in this prompt, ask me for "
                 "those values before starting. Treat examples inside the brackets as "
                 "suggestions, not decisions.")

EMPHASIS_CAPS = {"ALWAYS", "NEVER", "MUST", "NOW", "DONT", "DON'T", "NOT", "DO",
                 "STOP", "PLEASE", "WHY", "FIX", "ONLY", "ANY", "ANYTHING", "EVERYTHING"}


def shouting(t: str):
    """Shouting = a run of 2+ all-caps words, or a caps emphasis word.
    A lone acronym (WCAG, SMTP, LCP) is not shouting."""
    body = strip_code(t)
    runs = re.findall(r"\b[A-Z']{2,}(?:\s+[A-Z']{2,})+\b", body)
    runs = [r for r in runs if not all(w in ALLOWED_CAPS for w in r.split())]
    words = [w for w in re.findall(r"\b[A-Z']{2,}\b", body) if w in EMPHASIS_CAPS]
    found = runs[:2] + words[:3]
    return f"found {', '.join(repr(x) for x in found)}" if found else None


ALLOWED_CAPS = {"JSON", "HTML", "HTTP", "HTTPS", "YAML", "TODO", "README", "SPEC",
                "AGENTS", "CLAUDE", "GEMINI", "UTF8", "ASAN", "UBSAN", "NOTE",
                "WCAG", "AA", "AAA", "SMTP", "API", "CSS", "JS", "TS", "URL", "SQL", "UI",
                "UX", "LCP", "INP", "CLS", "CI", "CD", "PR", "SSR", "CPU", "GPU", "RAM", "OS"}


def strip_code(t: str) -> str:
    return re.sub(r"`[^`]*`", "", t)


def hit(t: str, pattern: str, flags=re.I):
    m = re.search(pattern, strip_code(t), flags)
    return f"found {m.group(0)!r}" if m else None


def lint(text: str):
    skip_finish = "lint: qa" in text
    errors = []
    for name, check in CHECKS:
        if skip_finish and name == "has a finish line":
            continue
        err = check(text)
        if err:
            errors.append(f"{name}: {err}")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    target = pathlib.Path(sys.argv[1])
    files = sorted(target.glob("*.txt")) if target.is_dir() else [target]
    failed = 0
    for f in files:
        errors = lint(f.read_text(encoding="utf-8"))
        status = "FAIL" if errors else "ok"
        print(f"[{status}] {f.name}")
        for e in errors:
            print(f"       {e}")
        failed += bool(errors)
    print(f"\n{len(files) - failed}/{len(files)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
