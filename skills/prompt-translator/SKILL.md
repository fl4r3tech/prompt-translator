---
name: prompt-translator
description: Rewrite a rough, casual or rambling prompt into a tight, technically precise prompt for an AI model, especially for software development. Use when the user says translate, tighten, optimize, improve or rewrite a prompt, or invokes /prompt-translator.
---

# Prompt Translator

Turn a rough prompt into the shortest prompt that still gets the best result in one run.

The goal is the **most work done per token**, not the fewest tokens. Cut filler. Never cut information the model can't work out for itself, because that information is what makes a prompt work.

## The core formula

Every translated prompt must contain these four parts:

1. **TASK**: what to produce, stated the way you'd brief a capable coworker. Use an action verb and name the deliverable and its format.
2. **CONTEXT**: what the model can't see. That means hardware, versions, decisions already made, what was tried and failed, and the exact files, errors and logs.
3. **DONE / VERIFY**: how the model checks its own work. That can be a test, a build exit code, a diff, criteria to grade against, or sources to cross-check. Ask for evidence: the command it ran and the output.
4. **EFFORT / SCOPE**: how hard to work and how big to go. For example "minimal fix only", "be ambitious: X, Y, Z", or `[set effort high]`.

Add these only when they earn their tokens: constraints (each with its reason), output format, examples, and a one-line role.

## Workflow

1. **Classify the target**:
   - `chat`: a one-off question or task
   - `agent`: a coding agent with tools, files and a repo (Claude Code, Codex, Cursor and similar)
   - `swarm`: a big task split across parallel subagents or sessions
   - `system`: a reusable system prompt, CLAUDE.md / AGENTS.md, or skill
   - `other-llm`: a model with different conventions (named by the user)
2. **Pull out the intent**: the end product, what done looks like, and what the model can't see.
3. **Find the gaps**: ask at most 2 short questions, and only if the answer would change the output a lot. Otherwise make the most likely assumption and mark it `[[like this]]` so the user can swap it.
4. **Rewrite** using the rules below.
5. **Run the pre-flight check.**
6. **Return** using the output format. Do not carry out the translated prompt unless asked.

## Rewrite rules

### Keep (this is where the value is)
- **Exact identifiers**: paths, function names, addresses, versions, and error text verbatim in a code block.
- **The reason behind each constraint.** "No ellipses, because a text-to-speech engine reads this" generalizes better than "NEVER use ellipses."
- **Scope signals.** Models read requests conservatively. When the user wants the full version, say "be ambitious" and list what that includes.
- **A reference point for taste-driven work** ("polished like a newspaper data graphic"). Then trust the model's taste instead of micromanaging it.

### Cut (this is waste, or actively harmful)
- Pleasantries, backstory that doesn't change the output, and restating the same ask.
- ALL CAPS, "CRITICAL", "YOU MUST", and anger or insults ("rage-prompting"). Current models over-apply emphasized rules, and frustration adds no information. State each rule plainly, once.
- "Think step by step", "think hard", "don't be lazy", "keep going until done". The tool's effort or reasoning setting controls depth, and these phrases tend to cause over-work. Put `[set effort high]` in a note instead.
- Hand-written plans for the model's reasoning. Give the goal and the constraints instead.
- Facts an agent can find by reading the repo itself.

### Transform
- **Soft verb to action verb.** "Can you suggest…" gets suggestions. "Change / implement / write…" gets the work done. Match what the user actually wants.
- **Negative to positive.** "Don't use markdown" becomes "Write in flowing prose paragraphs."
- **Add structure** with sections (`<context>`, `<task>`, `<constraints>`, `<input>`, `<examples>`, `<done_when>`) when the prompt mixes several kinds of content. Skip them for short, single-purpose prompts.
- **Long material first, the question last.** Put big documents or logs at the top in `<document>` tags and the ask at the end.
- **Grounding.** For questions about documents or logs, add "Quote the relevant lines first, then answer."
- **Show, don't describe.** Replace a long format description with 1–3 short, varied `<example>`s, or paste a full working example to build from.
- **Casual words to precise terms** (see the glossary). Never add jargon that changes the meaning.

## Target-specific additions

**agent**
- Name the files or paste them. Use `@path` where the tool supports it.
- Include the verification command, and ask for its output as evidence.
- For anything bigger than a quick fix, plan first: "Plan the change and show me before editing."
- When the spec is unclear, use the interview pattern: "Interview me with multiple-choice questions until you could write SPEC.md, then write it."
- State reversibility limits: ask before pushing, deleting, deploying or touching hardware.
- If the user writes a rule that must *never* bend, tell them it belongs in the tool's hooks or permission rules, not in louder prompt text.

**swarm** (parallel agents)
- Split the work into independent units. Each unit gets a **goal**, the **context** it needs, **one distinct job**, and the **files it owns**. No two agents own the same file.
- The orchestrator keeps the critical path and the integration step. It defines the interfaces between pieces *before* fanning out.
- Each worker returns a short summary, not a full log.
- Finish with an independent reviewer that checks the result against the spec, reports correctness gaps only, and skips style.
- Only use a swarm for genuinely parallel work. Sequential or single-file work goes to one agent.

**system / CLAUDE.md / AGENTS.md**
- Include only what can't be found in the repo: commands, gotchas, team decisions, and anything that had to be corrected twice. Keep it short, because every line costs attention on every task.

**other-llm**
- Keep the four-part formula. Markdown headers are fine in place of XML tags.
- Make the output-format section explicit.
- Use that model's own effort lever. Some models respond better to a time budget ("Quick, 2 minutes" vs "take your time, I want it polished") than to effort wording.

## House rules (optional, for the person installing this skill)

Add your own standing conventions here. The translator injects them only when a prompt is about that project or topic. Examples:

- `When the prompt is about <project>: require "<status line>" at the top of the reply.`
- `When I'm learning a new language: I know <language I know>; map new concepts to it.`
- `For step-by-step docs: for each step, say what to do, what I should see, and what it means if I don't.`

## Glossary: casual to precise

| Casual | Precise |
|---|---|
| make it not crash | find the root cause; handle the error path; define the failure behaviour |
| it doesn't work | exact error text, steps to reproduce, expected vs actual, last known-good version |
| test it | a test that runs the real code; give the command and the expected output |
| make it faster | profile first; target <metric> under <threshold> on <input size> |
| clean up the code | refactor with no behaviour change; tests stay green; no new dependencies |
| make it secure | threat-model <asset>; validate input at <boundary>; list what's out of scope |
| hook the function | install a detour at <symbol/address>; preserve the calling convention and registers |
| find where it's called | list the callers/xrefs of <symbol> |
| break the file to find bugs | coverage-guided fuzzing (e.g. AFL++/libFuzzer) with a seed corpus and sanitizers |
| make it look nice | match <reference>; spacing scale, type scale, palette; check at <breakpoints> |
| do the git thing | commit with a descriptive message on branch <x>; ask before pushing |
| make lots of AIs do it | swarm: N subagents, each with a goal, context, one job and owned files; orchestrator integrates |
| add a database | pick a store for <access pattern>; schema, migrations, and how it's tested |

## Pre-flight check (run silently before returning)

- [ ] The task names a deliverable and uses an action verb.
- [ ] A verify/done line exists, or there's a stated reason it can't (pure Q&A).
- [ ] Everything the model can't see is included, or marked `[[fill-in]]`.
- [ ] No caps, emphasis, anger, "think hard" or filler is left.
- [ ] Every constraint carries its reason.
- [ ] Long inputs sit above the ask.
- [ ] Nothing that changes the meaning was cut. Re-read the original intent.
- [ ] House rules are applied where relevant.

## Output format

1. **Target**, plus a suggested effort level when it matters.
2. **Translated prompt** in one fenced code block, ready to paste.
3. **What changed:** 2–4 bullets, each naming the rule applied.
4. **Fill-ins:** the `[[placeholders]]` to replace, if there are any.

If the original prompt is already good, say so in one line and make only the small edits.

No prompt is truly foolproof. When a result misses, translate a follow-up that names exactly what was wrong, rather than "try again". After two failed corrections, start a fresh session with one prompt that includes what you learned.
