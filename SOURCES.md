# Sources

Each rule in the translator traces to one of these. They're paraphrased in our own words; follow the links for the originals. When guidance changes, update the rule and the entry here in the same pull request.

## Official model and tool documentation

**Anthropic: Prompting best practices**
https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Be explicit; the model doesn't infer extras you didn't ask for. → *Task*, *Scope signals*
- Explain why a rule exists so the model can generalize it. → *Keep the reason behind each constraint*
- Use 3–5 varied examples, and XML tags to separate kinds of content. → *Show, don't describe*, *Add structure*
- Put long documents at the top and the question at the end (Anthropic reports up to ~30% better quality in tests). → *Long material first*
- Ask for relevant quotes before the answer. → *Grounding*
- Say what to do rather than what to avoid. → *Negative to positive*
- Soften aggressive "CRITICAL / MUST" wording, which newer models over-apply. → *Cut emphasis*
- Explicit action verbs trigger action; "suggest" gets suggestions. → *Soft verb to action verb*
- Use effort settings rather than prompt wording to control thinking depth. → *Cut "think hard"*

**Claude Code: Best practices**
https://code.claude.com/docs/en/best-practices
- Tell the model what it can't see; a specific prompt names the file, the symptom and what "fixed" looks like. → *Context*
- Give the model a pass/fail check to run, and ask for evidence. → *Done / verify*
- "Be ambitious" helps when you want the fuller version. → *Effort / scope*
- The interview pattern for unclear specs. → *agent mode*
- Rules with zero exceptions belong in hooks or deny rules, not louder prompts. → *agent mode*
- CLAUDE.md should hold only what can't be found in the repo. → *system mode*
- Phrases like "think harder" and "don't be lazy" are outdated habits. → *Cut*
- After two failed corrections, start fresh with a better prompt. → *Honest limits*

**OpenAI: Codex best practices, Prompting GPT-6.2 in Codex, and "Rethinking skills and prompts for GPT-6 Astra"**
- https://developers.openai.com/codex/learn/best-practices
- https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra
- https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
- Describe the task like a colleague and say what you'll look for in review. → *Done / verify*
- Define "complete" up front, and drop "re-test at every step" (the model self-verifies and may over-test). → *Finish line, not checkpoints*
- Strong "ask first" wording makes newer models stop work they could safely do; grant standing permission for safe loops. → *agent mode boundaries*
- Point to docs with their trigger instead of "read everything before every edit". → *agent mode*
- Skill descriptions should say exactly when to use them. → *system mode*

**Google: Gemini prompt design strategies**
https://ai.google.dev/gemini-api/docs/prompting-strategies
- Gemini 3: put persona, critical constraints and output format first; documents next; the question last with an anchor phrase ("Based on the information above"); one structure format per prompt; terse by default; keep temperature at the default. → *other-llm table*
- Define ambiguous terms; use consistent few-shot formatting. → *Reframe*, *Show, don't describe*

**GitHub: Copilot cloud agent, get the best results**
https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results
- A well-scoped task has a problem description, acceptance criteria and the files to change; treat an issue as a prompt; repo instructions on how to build and test lead to more mergeable PRs. → *Core formula*, *other-llm table*

**Cursor: Rules**
https://cursor.com/docs/rules
- Rules should be focused, actionable and scoped; under 500 lines; with concrete examples or referenced files. → *system mode*

## Practitioners

**Lydia Hallie (Claude Code team), "Rethinking Claude Code Best Practices"**, AI Engineer talk, Nov 11 2026. Used via written notes, not the video: https://brycewatson.com/research/claude-code-best-practices
- Hard rules only for actions that can't be taken back, enforced with deny rules (examples: discarding uncommitted changes, reading `.env` or keys). → *agent mode, hard rules*
- Hooks for lint / tests / full suite; exit code 2 blocks and sends Claude back, exit code 1 doesn't. → *Fix the environment*
- A coordinator session that splits work, starts a thread per task and judges results without writing code; Projects handle context and parallel cloud sessions. → *swarm mode*
- Instruction files hold only what Claude can't see in the code; shouted reminders now make results worse; ask for evidence, not claims. (Already in the skill; independent confirmation.)
- Not used: the auto-mode block-rate percentages (the notes say they come from press coverage, not a study) and a `/doctor prompt-audit` command we haven't confirmed in the docs.
- Related docs: Claude Code agent view, https://code.claude.com/docs/en/agent-view, and Projects, https://code.claude.com/docs/en/claude-projects
- Seen via an X article, "The 7-Stage Agent Ladder" (@rcyxbt), and a quote-post about it. The article body wasn't readable, so nothing here comes from it.

**Boris Cherny (creator of Claude Code)**: three things to tell the model: the task, the effort it deserves, and how to verify its work; talk to it like a coworker rather than over-scaffolding. → *The core formula*
- Reported by Calcalist: https://www.calcalistech.com/ctechnews/article/xsem3l91w
- InfoQ on his workflow (plan first, verify, parallel sessions): https://www.infoq.com/news/2026/01/claude-code-creator-workflow

**Andrej Karpathy and Tobi Lütke: context engineering**: the real skill is giving the model the right information for the next step, not clever wording. → *Context*, *Keep vs. Cut*
- Summary and links: https://the-decoder.com/shopify-ceo-and-ex-openai-researcher-agree-that-context-engineering-beats-prompt-engineering/

**Simon Willison: Agentic Engineering Patterns**: coding agents work best with a validation mechanism they can run; pasting full working examples as inspiration is one of the strongest techniques. → *Done / verify*, *Show, don't describe*
- https://simonwillison.net/guides/agentic-engineering-patterns/

**Lauren Tan (@poteto)**: vocabulary is capability (you can only ask for what you can name); reframe vague asks into expert terms, including terms from adjacent fields; have the agent restate your goal in its own words before acting; be empirical and demand receipts; ask for root-cause fixes over quick patches; turn every bug into a test; check for vacuously true assertions; build and demo rather than ask permission; fix the environment, not the agent, with deterministic checks ranked above prose (her "pyramid": codebase design, then static analysis and tests, then runtime and formal verification, then prose, then human review). → *Vocabulary is capability*, *Reframe*, *Restate*, *agent mode*, *New words* output, much of the glossary
- Her collected prompt guidance: https://poteto.fyi/en/prompts/
- She coached xQc on live prompting in December 2026. Clips: https://youtu.be/3IQHJRR7Fhw, https://youtu.be/eHJsHiJgPNM, https://youtu.be/unC6Yds2mv0
- Community skill sets built on her principles: https://github.com/mattppal/xqc-skills, https://github.com/aeopress/poteto-skill

**Thariq (on the same call)**: rage-prompting is entropy, noise with no information. → *Cut anger and emphasis*

**"Harness, Loops and Graphs: How to Build AI Agents That Actually Finish the Job"**, an X article by @thedelost (Dec 2026)
- The model proposes actions and the surrounding system owns the conditions: harness (tools, permissions, state), loop (attempt, evaluate, repair, stop), graph (dependencies and handoffs). → *LIMITS / STOP STATES*, *agent mode*, *swarm mode*
- Specific ideas used: a per-run contract with required/forbidden/limits; three stop states (accepted, blocked, exhausted); feedback as a list of specific defects rather than "try again"; keep valid work and repair only what failed; persist run state outside the transcript; treat retrieved text as data; edges as output contracts; parallelism only when inputs are ready and outputs don't conflict; invalidate only what depends on a bad input.
- Also used: separate preparation from external commitment and reconcile status before retrying a consequential action; approval as an evidence package (artifact, sources, checks, caveats, exact version); debug the layer that owns the failure before touching the prompt; evaluate with failure cases and cost per accepted artifact; change one component at a time; the build order from one contract-backed task up to graphs and approval gates. → *evidence package*, *Make retries safe*, *failed-result triage*, *harness build order*
- The post that shared it attributed a quote about "systems that prompt themselves" to an Anthropic engineer's AI DevCon talk ("Learning while you Sleep: Beyond Memory to Dreaming"). We haven't verified that quote or its statistics, so nothing here relies on them.

## Real-prompt testing (December 2026)

Five real prompts were translated and run in the AIs they were written for (Claude, Gemini, ChatGPT image generation). Each result was checked against the prompt's own finish line.
- Two of the prompts went out with their fill-ins still blank. One model filled the answer with "TBD" placeholders, and the other used the example text inside the brackets as if it were the user's choice. → *the fill-in guard*
- A prompt that demanded a code citation for every design decision got one for every decision, and several were wrong: section numbers from an older edition of the same code, and numbers whose sections cover a different topic. Checked against published code summaries. → *Citations as number and title*

## Community observations

**Live vibe-coding streams (December 2026).** A widely watched streamer built a game live with coding agents and asked industry engineers on air for help with prompting. What generalizes from the public coverage:
- Angry, all-caps "rage-prompting" wasted tokens without adding information. → *Cut anger and emphasis*
- Parallel agent "swarms" worked when each agent had a goal, context, a distinct job and its own files, with an orchestrator owning the critical path. A community-written skill (XQC-SWARM) codified this. → *swarm mode*
  - Coverage: https://agihunt.info/en/p/1a26d388e5ab3197f2bbdb616a7
- OpenAI's Codex product lead noted that GPT-6.3 Astra responds well to time-budget phrasing ("quick, 2 minutes" vs. "take 20 minutes, polish it"). → *other-llm mode*
  - https://x.com/xQc/status/2131722100394393608 (thread)

These are observations from public coverage, not endorsements of this project.
