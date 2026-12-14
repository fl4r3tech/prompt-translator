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

## Practitioners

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

## Community observations

**Live vibe-coding streams (December 2026).** A widely watched streamer built a game live with coding agents and asked industry engineers on air for help with prompting. What generalizes from the public coverage:
- Angry, all-caps "rage-prompting" wasted tokens without adding information. → *Cut anger and emphasis*
- Parallel agent "swarms" worked when each agent had a goal, context, a distinct job and its own files, with an orchestrator owning the critical path. A community-written skill (XQC-SWARM) codified this. → *swarm mode*
  - Coverage: https://agihunt.info/en/p/1a26d388e5ab3197f2bbdb616a7
- OpenAI's Codex product lead noted that GPT-6.3 Astra responds well to time-budget phrasing ("quick, 2 minutes" vs. "take 20 minutes, polish it"). → *other-llm mode*
  - https://x.com/xQc/status/2131722100394393608 (thread)

These are observations from public coverage, not endorsements of this project.
