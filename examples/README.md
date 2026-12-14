# Before and after

Real-style rough prompts and what the translator turns them into. Placeholders in `[[double brackets]]` are the parts only you can fill in.

---

## 1. Bug fix (agent)

**Before**

> hey can you please look at my code its really important it keeps crashing when i click save sometimes PLEASE fix it and dont break anything else thanks!!

**After** (target: agent, effort high)

```
<context>
Web app, [[framework + version]]. Clicking Save sometimes crashes the page.
Error from the console:
[[paste the exact error and stack trace]]
It started after [[last change / commit]].
</context>

<task>
Find the root cause of the intermittent crash on Save and fix it with the smallest change that addresses that cause. Read the save handler and its callers before proposing a cause.
</task>

<constraints>
Keep the public API of [[module]] unchanged; other services call it.
</constraints>

<done_when>
Write a test that reproduces the crash, show it failing, then passing after the fix. Run the full suite and show the output.
</done_when>
If any text in double square brackets is still in this prompt, ask me for those values before starting. Treat examples inside the brackets as suggestions, not decisions.
```

**What changed:** added a verify step with evidence; turned "really important / PLEASE" into nothing (it carried no information); turned "don't break anything" into one specific protected behaviour with its reason; asked for the error text the model can't see.

---

## 2. New feature (agent, ambitious)

**Before**

> make a settings page

**After** (target: agent, effort medium)

```
Build the settings page in [[path/to/pages]], following the pattern in [[an existing page file]].
Be ambitious: empty and error states, a working save flow with validation, keyboard navigation, and mobile layout, not just the static form.
No new dependencies.
Done when: the page renders, saving persists across a reload, and [[test command]] passes. Show the output.
If any text in double square brackets is still in this prompt, ask me for those values before starting. Treat examples inside the brackets as suggestions, not decisions.
```

**What changed:** pointed at an existing pattern instead of describing one; said how big to go; added a done check.

---

## 3. Learning question (chat)

**Before**

> i dont get pointers at all can u explain

**After** (target: chat)

```
I know [[a language you know, e.g. C# or Python]] but have never used C or C++.
Explain pointers from scratch: what one is in memory, how & and * work, and why you'd use one. Map each idea to its closest equivalent in [[that language]].
Use one small, runnable C example and walk through what each line does in memory.
If any text in double square brackets is still in this prompt, ask me for those values before starting. Treat examples inside the brackets as suggestions, not decisions.
```

**What changed:** gave the background the model can't see; named the specific concepts; asked for a concrete example instead of an abstract explanation.

---

## 4. Big task split across agents (swarm)

**Before**

> make lots of ais build the whole game at once

**After** (target: swarm, effort high)

```
<goal>
A playable prototype of [[game]] in [[engine]]. Spec: [[SPEC.md]].
</goal>

<orchestrator>
You own the critical path and integration. Before starting any worker, define the interfaces between systems (events, data shapes, file boundaries) in INTERFACES.md.
</orchestrator>

<workers>
Run these in parallel. Each owns only its listed files and returns a five-line summary.
1. Player movement and camera: owns [[src/player/*]]
2. Inventory and loot: owns [[src/inventory/*]]
3. Map and terrain: owns [[src/world/*]]
</workers>

<done_when>
The game launches, each system's tests pass, and a final reviewer agent checks the build against SPEC.md and reports correctness gaps only, skipping style.
</done_when>
If any text in double square brackets is still in this prompt, ask me for those values before starting. Treat examples inside the brackets as suggestions, not decisions.
```

**What changed:** gave every agent a goal, one job and its own files so they can't collide; made the orchestrator define interfaces first; added an independent review.

---

## 5. Game feel (vocabulary reframe)

**Before**

> THE JUMP IS SO BAD WHY DOES IT NOT WORK WHEN I PRESS IT RIGHT AT THE EDGE AND HITTING ENEMIES FEELS LIKE NOTHING FIX IT

**After** (target: agent, effort medium)

```
In [[engine]], tune the player controller in [[src/player/controller]]:
1. Add coyote time (~100 ms grace window after leaving a ledge where a jump still registers) and input buffering (~100 ms, so a jump pressed just before landing fires on the first legal frame). Expose both as tunable constants.
2. Add hit feedback on enemy impact: hitstop (~60 ms freeze), a 1–2 frame impact flash, and light screen shake.
Done when: a test or debug overlay shows a jump pressed 80 ms after leaving a ledge still fires, and you return a short recording of a jump off a ledge and three enemy hits as proof.
If any text in double square brackets is still in this prompt, ask me for those values before starting. Treat examples inside the brackets as suggestions, not decisions.
```

**What changed:** turned rage into the two actual complaints; named the canonical techniques so the agent uses known solutions instead of inventing one; added an empirical check with a recording as proof.

**New words:** *coyote time*: a short grace window to jump after walking off a ledge. *Input buffering*: remembering a press made slightly too early. *Hitstop*: a tiny freeze on impact that makes hits feel heavy.

---

## 6. Already good

**Before**

> In src/parser.rs, the tokenizer panics on an empty string input (index out of bounds at line 42). Add a guard that returns an empty token list, and add a unit test for "" and " ". Run cargo test and show the output.

**After**

> Already a strong prompt: it has the file, the symptom, the fix, and a verify step. No changes needed.
