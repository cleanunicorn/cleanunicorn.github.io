+++
title = "We Are Not Building Software Anymore"
slug = "we-are-not-building-software-anymore"
date = "2027-01-01T12:00:00+02:00"
draft = true
authorTwitter = "cleanunicorn" #do not include @
cover = ""
keywords = ["evals", "llm", "agent harness", "testing", "local models", "drove", "freehand", "software engineering"]
description = "A model inside your software does not run the same twice. Tests cover everything around it and nothing inside it, so the evaluation is the missing test suite."
showFullContent = false
readingTime = true
+++

<!--
DRAFT NOTES (delete before publishing)

Structure (docs/writing-articles.md):
  1. Proof        — "Ten months, counted" (drove git history; tools added then bounded)
  2. Results      — drove intro (3 paragraphs, agreed) + the eval habit shown
  3. Contradiction— "Good software is tested software" breaks; Freehand as the
                    external evidence (crutch/cage; figure; $72.68/545 turns; 10/10 refusals)
  4. Progression  — mocks -> golden cases -> scored harness; harness tested too
  5. Re-hook      — one JSONL line is a test case; compaction request-count check
  6. Getting started — the approach: name the core, write cases, score per model,
                    test the harness, re-run on swaps
  7. Constraints  — cost, speed, availability, SOTA-experience paradox (honest: unsolved)
  8. Recap        — return to the opening; one action: write the first case
  9. P.S.         — optional: the model-swap ladder / Clef-2 as decision model

Numbers and sources:
  - 732 commits, first 2026-03-24 (drove git log) — "ten months" as of Jan 2027.
  - 110 test files: ls tests/*.py | wc -l in drove (2027-01-01).
  - 10 tools: count of "name" in src/drove/tools.py TOOL_DEFINITIONS (2027-01-01).
  - 2 golden cases: CASES in scripts/bench_chat.py; --instances takes JSONL.
  - Freehand: arXiv 2612.02442 (Microsoft). Figure data: Table 7 (lower-tier) and
    Table 2 (frontier), 5-round means. Recreated as crutch-to-cage.svg (-m for phones).
    License: check arXiv license before publishing the recreation; if unclear, keep
    the recreation (our own SVG from the tables) and cite the paper.
  - "$72.68 over 545 turns for 0.00" — Codex, OSWorld task 038 (paper section 5.4).
  - "10/10 turn-1 refusals" — Codex system prompt, benign protein task (paper 5.3).
  - "+68% cost, -3.8pp" — Freehand + Codex prompt/tools vs Freehand alone (ALE, paper 5.2).
  - Tool-addition commits in drove: explore_codebase subagent, todo_write, doom-loop
    circuit breaker, syntax gate, fuzzy edit_file, truncation, line numbers, then bounds:
    output limits, out-of-root refusal, fetch scoping (git log src/drove/tools.py).

Open items before publish:
  - Title is picked last per the guide. Alternatives considered:
    "You Can't Test It, You Have to Measure It" / "Your Harness Is a Crutch or a Cage" /
    "Tests Cover the Plumbing, Evals Cover the Skill".
  - Demo (optional): bench_chat flip, small model -> frontier model, full vs reduced
    toolset. Environment being set up; can land post-draft or become the P.S.
  - Eval range: which cheap model stands in for which frontier model (unsolved).
  - Make sure the description stays <= 160 chars (currently ~150).
-->

## Ten months, counted

Drove has 732 commits so far. It started on 24 March 2026, and every one of them was written by me or by an agent I was steering. Around the agent loop sit 110 test files: the proxy, the model lifecycle, the tool policy, compaction.

The tool suite is ten tools today. It did not start as ten tools. It accreted, one feature at a time — `explore_codebase` here, `todo_write` there, a doom-loop circuit breaker after a loop happened, a syntax gate after an edit broke a file, fuzzy matching after an edit missed, line numbers after an edit landed on the wrong line. Then it was bounded, one constraint at a time: output limits after an output flooded the context, a refusal after the agent read outside the root, scoped approvals after `fetch` got too generous.

Here is the part that bothers me. **Across nine months of adding and bounding tools, I had no way to tell whether any of it helped.** I could not say whether the tenth tool made the agent better or worse. I could not say whether the syntax gate saved tokens or burned them. The tests kept passing the whole time, because the tests never looked at the thing the tools were for.

## Drove, in three paragraphs

Drove is my local model server: one OpenAI-compatible endpoint in front of llama.cpp and local speech engines. You point any SDK at `localhost:8080/v1`, ask for a model by name, and it wakes the model on first use and puts it back to sleep when idle to free the GPU. Text, vision, speech-to-text and text-to-speech share one port and one lifecycle.

It also grew an agent: a chat and coding loop where the model's tool calls decide what actually executes on the machine — files read and edited, commands run, permissions granted. The loop is maybe 940 lines. The model sits in the middle of it, deciding, and every decision the model makes becomes real: a file written, a command run, a permission asked.

Around that loop sit the 110 test files. They all pass. And when the model at the center changes, or the tool list changes, the tests keep passing no matter whether the software got better or worse.

**That gap is what this article is about.**

## Good software is tested software

Every one of us learned this: if it matters, it has tests. Unit tests for the logic, integration tests for the seams, an end-to-end test for the thing the user does. The test suite is how you know the software still works after you change it. It is the confidence machine.

Now put a model inside your software. Not as a feature you call — as a component that decides. In drove, the model's tool calls decide what executes. In a coding agent, the model's edits decide what ships. In a support bot, the model's replies decide what the customer believes. The component:

- does not run the same way twice,
- is swappable — you change it when a better model appears, or a cheaper one,
- decides how to use everything around it, so the rest of the system is only as good as the model's use of it.

A test suite needs a fixed behavior to assert against. This component does not have one. **So the tests cover everything around the model and nothing inside it.** They pass. They always pass. And the software can get better or worse without the suite ever knowing.

This is not a drove problem, and it is not a new problem. It is a 2027 problem wearing old clothes: the model is not the majority of the project, so you cannot test it like the product. It is a part of the project. Parts need a different kind of confidence.

## The harness is a crutch or a cage

A paper came out in late 2026 that measured this gap from the outside. [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442) (Microsoft) asked a simple question: what happens when you stop prescribing the agent and let the model decide everything — give it a shell, its own memory, a token meter, and get out of the way?

The answer has a shape. Every harness decision — the workflow it prescribes, the tools it offers, the timeouts it sets, the compaction it triggers — is fixed *before the model sees the task*. For a weaker model, those presets are a **crutch**: they carry it past decisions it would get wrong alone. For a frontier model, the same presets are a **cage**: they force a model that would decide better on its own into decisions someone made for it.

The paper ran both harnesses — first-party ones (Codex, Claude Code, DeepSeek Harness, Gemini CLI) against Freehand — across six models on the same benchmark, Terminal-Bench 4, five rounds each. On the three lower-tier models, the first-party harness won by 5.1 to 6.7 points. On the three frontier models, the order reversed completely: Freehand won by 2.5 to 7.6 points. Same harnesses, same benchmark, opposite sign, depending on the model.

{{< diagram src="crutch-to-cage.svg" alt="Bar chart titled From crutch to cage: six model groups, each comparing a first-party harness (orange bar) against Freehand (stone bar) on Terminal-Bench 4. Left side, three lower-tier models where the harness bar is taller: GPT-6 Sol 34.9 vs 29.2, Claude Sonnet 5.5 41.6 vs 34.9, DeepSeek V4.1 Flash 28.9 vs 23.8. Right side, three frontier models where Freehand is taller: GPT-6-astra 54.6 vs 57.1, Claude Opus 5.5 54.9 vs 61.9, Gemini 4 Carbon 49.5 vs 57.1." caption="Recreated from the Freehand paper (arXiv 2612.02442), Tables 2 and 7 — 5-round means. The same harnesses help the weak models and cage the strong ones." >}}

And the tools are where the cage bites hardest. The paper's ablation: take Freehand and add back Codex's prompt and specialized tools. Accuracy goes *down* — 3.8 points on the ALE benchmark, 2.5 on Terminal-Bench 4 — while cost goes *up* 68%. The authors' conclusion: prescriptive prompts and specialized tools are the primary driver of both the score loss and the cost inflation.

Smaller details, same direction:

- Codex's system prompt — with zero biosecurity clauses in it — made the agent refuse a benign protein-folding task on turn 1 in 10 out of 10 runs.
- A hardcoded 30-second tool timeout in mini-swe-agent interrupted 60% of tasks before they could finish.
- On one OSWorld task, Codex spent $72.68 over 545 turns and scored 0.00. Freehand passed a similar task in 25 turns for $2.00.

**The harness you built to help the model is the thing you have to evaluate.** Because whether it helps is a property of the model you put inside it, and the model is swappable.

## From mocks to goldens to a scored harness

So what do you do instead of tests? Three steps, and drove walked all of them, in roughly this order.

**Mocks.** The first instinct is to fake the model: return a canned tool call, assert the loop executes it. The tests pass. The loop works. And the agent can be completely useless — wrong tool, wrong order, wrong file — and the suite never blinks. Mocks test the plumbing. They are necessary and they are not enough, because the thing that changed is the part you mocked.

**Golden cases.** The second step is to stop mocking and start scoring: write down a task, the expected outcome as a checkable artifact, and let the real model run the real loop. In drove this is `scripts/bench_chat.py` — a `CASES` list where each case is a prompt, a starting state, and the expected file contents. The harness runs the actual `AgentLoop`, lets the actual model decide, and checks the actual files. Two cases today. Two is thin — I know — but the shape is right: the case is the spec, and the model has to earn the pass.

**A scored harness you also test.** The third step is the one that surprised me: the harness itself needs tests, because the harness is the thing that decides whether you passed. Drove's `tests/test_bench_chat.py` checks that the harness verifies edits on disk rather than trusting the model's claim that it edited, that it enforces the tool budget, and that a failing case fails for the right reason. **The eval harness does not trust the model's completion claims, and its own tests make sure the harness does not either.** That is the layer most projects skip, and it is the layer that tells you whether your eval is telling you the truth.

The progression is good, better, best, and it is also the order of trust: mocks trust the model's *interface*, goldens trust the model's *output*, and a tested harness trusts *neither* — it checks.

## One JSONL line is a test case

The re-hook, small and everyday: in drove, `bench_chat.py --instances` takes a JSONL file. Your eval suite is not code. It is data. Adding a case to the eval is writing one line of JSON — a prompt, a starting state, an expected result — with no script changes and no new test file.

That is the whole difference between "I have an eval" and "I have an eval I actually run". The compaction check is the same idea in miniature: the exact count of model requests, asserted. No extra summary request, no silent re-run. One number, one assertion, run every time.

The everyday version of the article is this: **your eval is a list of lines you add to, one per bug, one per model swap, one per "I think this got better" that you want to stop guessing about.**

## How to approach it

Not a toolset — an approach, in the order I would do it:

1. **Name the non-deterministic core.** Point at the component that decides. In drove it is the model inside the loop. In yours it might be the model behind a router, a classifier, a summarizer, a planner. If you cannot name it, you do not know what you are evaluating.
2. **Write cases with checkable outputs.** Not "the reply sounds good" — a file that exists, a command that exits zero, a count that matches, a diff that is empty. If the output is not checkable, the case is a vibe.
3. **Score every change, per model.** A prompt edit, a tool added, a timeout changed — run the cases and look at the table. The table is the confidence machine you lost when you put a model in the middle.
4. **Test your harness.** Verify the edit on disk. Enforce the budget. Make a failing case fail for the right reason. The harness is the judge; judge the judge.
5. **Re-run when you swap models.** The crutch-or-cage result says the harness's value is a property of the model. When the model changes, the eval is the only thing that tells you whether your presets still fit.

Each step has a drove command behind it — `bench_chat.py` for cases and scoring, `score_chat.py` for the official SWE-bench scoring, `drove tune --bench` for the sweep — but the steps are the article, not the tool.

## What I still do not know

Honesty, because the guide says so and because these are real:

- **The eval is thin.** Two golden cases in drove. The shape is right; the coverage is not. A real suite is cases per behavior, and I have not built it yet.
- **Compute cost.** You cannot run frontier models all the time. Every eval round has a price, and the price is why you run three cases instead of thirty.
- **Speed.** An eval that takes an hour does not get run. An eval that takes ten seconds gets run every commit, and that is the difference between an eval and a habit.
- **Access.** Models you can actually run whenever you want, without high costs, are not the same models you want to score against. Local, small, swappable — and you still want the experience to feel state-of-the-art.
- **The paradox inside my own constraint.** I do not want to run state-of-the-art models all the time, but I want them to produce the best experience. The eval is what tells you when the cheap component is enough, and which one to wake — that is literally what drove does for memory, wake on demand, evict when idle, applied to capability. But building the eval range that cheap is the part I have not solved. I do not know how to make a small model's eval predict a frontier model's behavior. I know it has to exist, because the crutch-or-cage result says the answer changes with the model.

That last one is the honest open question of this article: **the eval tells you when it is enough, but the eval range that makes "enough" cheap is the unsolved part.**

## The short version

Software is built differently now, and we are not actually building software anymore. Not even harnesses — a harness is something you wrap around a horse and hold onto while it speeds up through the field. The model is not the whole animal. It is a component of a system, swappable, non-deterministic, and deciding how the rest of the system gets used.

So the tests cover the plumbing and the evals cover the skill. The harness is a crutch or a cage, and you find out which by running it. You write cases with checkable outputs, you score every change per model, you test your harness the way you test everything, and you re-run when you swap.

One action, if you take one: **write the first case.** One JSON line, one checkable output. It is the first thing that will tell you the truth about your software.

<!-- P.S. candidates:
  - The model-swap ladder: local small -> mid -> frontier, and which eval cases each tier must pass.
  - Clef-2/systemone as a decision model inside the loop — the model that decides how the model is used.
  - SWE-bench as the shared yardstick: score_chat.py runs the official scoring on drove's own cases.
-->

*P.S. If you want the yardstick behind all of this: the paper's numbers are SWE-bench and Terminal-Bench, and drove scores its own cases with the official SWE-bench harness via `score_chat.py`. Same benchmark, same scoring, your own cases — that is the whole trick.*