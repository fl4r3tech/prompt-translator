# Test run: 8 rough prompts through the translator

Each case: the raw prompt, what the translator did, and the new words it taught. Full translated prompts are in `tests/translations/`.

**Mechanical check** (`tools/lint_prompt.py`): all 8 translations pass, and 7 of the 8 raw prompts are flagged. The one raw prompt that passes is case 5, which was already good. That's the intended result.

**What this test proves and doesn't:** it shows the translator follows its own rules on varied input, and that the checker can tell a rough prompt from a fixed one. It does *not* yet prove the translated prompts get better results from a model. That needs an A/B run: send the raw and translated versions of the same task to an agent, and compare what comes back.

---

### 1. Rage bug report
**Raw:** `WHY DOES MY LOGIN KEEP LOGGING ME OUT EVERY 5 MINUTES THIS IS SO STUPID FIX IT NOW AND DONT BREAK ANYTHING!!!`

**What changed:** extracted the real complaint (sessions end at ~5 min); named the likely mechanisms so the agent checks known causes first; turned "don't break anything" into one protected behaviour with a reason; added a fake-clock test as the finish line.

**New words:** *refresh token*: a long-lived credential used to get new short-lived access tokens without logging in again. *Fake clock*: a test tool that pretends time has passed, so a 5-minute bug can be tested in a second.

**Fill-ins:** framework and versions, intended session length, auth config.

### 2. Vague feature
**Raw:** `add dark mode to my app`

**What changed:** pointed at an existing style pattern; said how big to go; added an accessibility bar and a screenshot finish line.

**New words:** *prefers-color-scheme*: the browser setting that tells the app whether the OS is in dark mode. *Semantic color tokens*: named colors like `surface` and `text-muted`, so themes swap values instead of hunting hard-coded hex codes. *Flash of incorrect theme*: the page briefly showing light mode before dark loads. *WCAG AA*: the standard minimum text contrast for readability.

### 3. Voice-style ramble
**Raw:** a run-on paragraph about a broken scraper, slowness, email alerts and a Raspberry Pi.

**What changed:** restated the goal first; separated the three real asks and ordered them (fix, then speed, then alerts); added the Pi's limits as context; put credentials in environment variables; gave measurable targets.

**New words:** *client-side rendering*: the page builds itself in the browser with JavaScript, so the raw HTML has no prices. *XHR/JSON endpoint*: the hidden data request the page makes, which is usually easier to scrape than the page itself. *Headless browser*: a real browser with no window, used to scrape JavaScript pages.

### 4. Learning question
**Raw:** `explain async await to me i dont get it`

**What changed:** asked for the language you already know so concepts map across; named the four ideas that make it click; asked for one runnable before/after example. No verify line, because it's pure Q&A (marked `lint: qa`).

**New words:** *event loop*: the scheduler that resumes paused functions when their I/O finishes. *Promise/future/task*: a placeholder for a value that isn't ready yet.

### 5. Already good
**Raw:** the Rust tokenizer prompt.

**Result:** returned unchanged with "already a strong prompt". This checks that the translator doesn't pad good prompts.

### 6. Gemini target, long document
**Raw:** `for gemini: here's my 40 page api doc ..., tell me which endpoints ...`

**What changed:** applied the Gemini rules: role, constraints and output format at the top; the document next; "Based on the information above" before the question; a grounding rule so it won't invent endpoints; quoted evidence per endpoint.

**New words:** *sync token / incremental sync*: a bookmark the API gives you so the next sync fetches only what changed. *Exponential backoff*: waiting longer after each rate-limit error before retrying.

### 7. Swarm
**Raw:** `use a bunch of agents to make my whole website faster, its slow everywhere`

**What changed:** measure first, then split; numeric targets; each worker owns its own files; a final reviewer compares before and after.

**New words:** *Core Web Vitals*: Google's three speed metrics. *LCP* is how long until the main content shows, *INP* is how fast the page reacts to input, and *CLS* is how much the layout jumps around. *Code-splitting*: shipping only the JavaScript a page needs.

### 8. Rules file with bad habits baked in
**Raw:** asked for an AGENTS.md containing "ALWAYS ask me before doing anything", "think step by step", "read all the docs before every edit" and "run all tests after every change".

**What changed:** dropped all four habits: blanket ask-first, the outdated effort phrase, read-everything, and per-step re-testing. Replaced them with doc pointers that have triggers, asking only before risky actions, and standing permission for the safe test loop. The rewrite also explains to the user why these habits now backfire.

---

## Bugs this test found (and fixed)

The test found bugs in the checker, not in the translator:
1. It flagged real acronyms (WCAG, SMTP) as shouting. It now flags runs of capital words or emphasis words only.
2. It missed "run all tests after every change" when the words came in that order. It now catches both orders, plus "read all … before every …".

Both are now regression cases in `tests/run.py`, which CI runs on every change.
