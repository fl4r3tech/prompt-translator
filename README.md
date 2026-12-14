# Prompt Translator

**Paste in a rough prompt. Get back one an AI can act on.**

> **v0.5: early release.** I've tested it on real prompts and fixed what broke. The blind A/B test that would prove it beats a raw prompt hasn't run yet. See [CHANGELOG.md](CHANGELOG.md).

Most bad AI results come from the prompt, not the model. The model doesn't know your setup, which approach you already tried, what "done" means, or how big you wanted it, so it guesses. Prompt Translator rewrites what you typed into a precise, technical prompt that gives the model what it's missing and drops what it doesn't need.

It's built for people doing software development who never learned "prompt engineering" and don't want to.

The core idea comes from a piece of advice that went around during a widely watched live vibe-coding stream in December 2026: **you can only ask for what you can name.** The fix for a weak prompt is usually a better word, not a longer sentence. Prompt Translator finds those words for you, and teaches them back, so every translation leaves you with a bigger vocabulary for next time.

```
you:   hey can you fix my code its crashing when i click save PLEASE dont break anything
       ↓
       Prompt Translator
       ↓
out:   <context> framework, exact error, when it started </context>
       <task> find the root cause, smallest fix </task>
       <constraints> the one thing that must not change, and why </constraints>
       <done_when> failing test → passing test, full suite output shown </done_when>
```

See [examples/](examples/README.md) for full before-and-after rewrites.

## What it does

Every translated prompt is built on four parts:

| Part | Why it matters |
|---|---|
| **Task** | An action verb and a named deliverable, so the model builds instead of just suggesting |
| **Context** | Versions, errors, files, what you already tried: everything the model can't see |
| **Done / verify** | A test or check the model can run itself, so "done" means done |
| **Effort / scope** | How hard to work and how big to go: minimal fix vs. the full version |

It also cuts what hurts: ALL-CAPS warnings, "think step by step", angry rewrites, and long backstory. It turns "don't do X" into "do Y", puts long logs above the question, and swaps vague words for the right technical terms. It has modes for one-off chat questions, coding agents, parallel "swarms" of agents, reusable system prompts, and non-Claude models.

The output is the rewritten prompt, ready to paste, plus a short list of what changed and why. It also defines every new technical term it used, so you learn the patterns and the vocabulary as you go.

## Install

Pick the one that matches how you use AI.

### Claude (claude.ai, the Claude apps, Claude Code)
The skill lives at [`skills/prompt-translator/SKILL.md`](skills/prompt-translator/SKILL.md).

- **Claude Code:** copy the `skills/prompt-translator` folder to `~/.claude/skills/` (for all your projects) or `.claude/skills/` (for one repo). Then run `/prompt-translator <your prompt>`.
- **claude.ai / Claude apps:** zip the `prompt-translator` folder and upload it as a skill in your settings, if your plan supports skills. Then say "translate this prompt: …".

### Any other AI (ChatGPT, Gemini, Grok, local models)
Copy all of [`dist/system-prompt.md`](dist/system-prompt.md) into the model's custom instructions, system prompt, or a custom GPT/Gem. Then paste rough prompts into that chat.

### Coding agents that read AGENTS.md (Codex, Cursor and others)
Copy [`dist/AGENTS.md`](dist/AGENTS.md) into your repo root, or append it to your existing one. Then ask the agent to "translate this prompt".

## Make it yours

Open `SKILL.md` and fill in the **House rules** section with your own standing conventions. For example: a status line your project needs at the top of every reply, the language you already know so new concepts get mapped to it, or a step-by-step format for docs. The translator applies them only when a prompt is about that topic.

## Where the rules come from

Every rule traces back to published guidance from the people who build and use these models daily: Anthropic's prompting docs, the Claude Code team, Lauren Tan (@poteto) on vocabulary and empirical verification, Andrej Karpathy on context engineering, Simon Willison's agentic engineering patterns, and lessons from public live vibe-coding streams. See [SOURCES.md](SOURCES.md) for links, and for which rule came from where.

This project is independent and not affiliated with or endorsed by Anthropic, OpenAI or anyone else cited.

## Honest limits

- No prompt is foolproof. The translator can't supply facts only you know. It marks those as `[[fill-ins]]` instead of making them up.
- Model behaviour changes between versions. The rules target current frontier models (late 2026), and SOURCES.md is the place to update when guidance changes.
- Fewer tokens isn't the goal. A good translation is sometimes *longer* than your original, because it adds the context and the check that were missing.

## Contributing

Rule changes need a source; example additions just need to be real. Run `python tests/run.py` and `python tools/lint_prompt.py <your-translation.txt>` before opening a PR. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Written by **FL4R3 (Sean Hill)**.

## License

[MIT](LICENSE)
