# Changelog

## 0.5.0 (2026-12-14)

First public release.

**What's in it**
- The translator skill (`skills/prompt-translator/SKILL.md`): the four-part formula (task, context, done/verify, effort/scope), vocabulary reframing, and modes for chat, coding agents, agent swarms, system prompts and non-Claude models.
- Portable builds in `dist/` for ChatGPT, Gemini and other models, and for agents that read `AGENTS.md`.
- `tools/lint_prompt.py`, which catches the mechanical mistakes in a translated prompt, and a regression suite that checks it both ways.
- Six before-and-after examples, and SOURCES.md, which traces every rule to where it came from.

**Fixed after testing on real prompts**
- Prompts sent with blank fill-ins came back full of "TBD", or with the example text treated as a decision. Any translation with fill-ins now ends with a line telling the model to ask for them first, and the linter checks for it.
- A prompt that demanded code citations got confident, wrong section numbers. Citations to codes and standards are now requested as number plus title, so a wrong one is easy to spot.

**Not done yet**
- A blind A/B test: the same tasks run raw and translated, judged by someone who doesn't know which is which.
- Trimming SKILL.md. It's long, and it loads every time it's used.
