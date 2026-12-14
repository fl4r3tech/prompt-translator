# Contributing

Thanks for helping make AI tools easier to use well.

## The one rule

**Edit only `skills/prompt-translator/SKILL.md`.** Everything in `dist/` is generated from it. After editing, run:

```
python tools/build.py
```

and commit the regenerated `dist/` files with your change. CI runs `python tools/build.py --check` and fails if `dist/` is out of date.

## What makes a good pull request

**New or changed rule**
- Link a source in SOURCES.md: official docs, a practitioner's published writing, or a reproducible before/after test you ran.
- Say which model(s) and version(s) you tested on. Advice that helps one model can hurt another.
- Keep SKILL.md tight. It's loaded into the model's context every time it runs, so every line costs attention. Prefer replacing a rule over adding one.

**New example**
- Add it to `examples/README.md`: the rough prompt, the translation, and the "what changed" line.
- Use realistic prompts. Remove anything private: names, internal paths, keys, customer data.

**Measuring a change**
- Test both directions: a change that stops bad prompts must not start flagging good ones (false rejections count as much as false acceptances). `tests/run.py` checks both.
- Change one rule at a time, so it's clear which change helped.

**Glossary entry**
- A casual phrase people actually type, paired with the precise version a model can act on.

## What we won't merge

- Jailbreaks, or rules meant to get around a model's safety behaviour.
- Rules with no source, or "this worked once for me" without a before/after.
- Copied text from other people's guides. Paraphrase and link instead.
