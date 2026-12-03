# Model Match

**Is the large model really needed?** A Claude Code skill that gives your own tasks to a small, a medium and a large Claude model, scores the answers, and names the smallest one that passed everything. Then it gives you an agent file with that model pinned.

## Install

You need Claude Code. Claude's Free plan doesn't include it.

1. Download this repository: **Code → Download ZIP**, or the latest [release](../../releases/latest).
2. Copy the `skills/model-match` folder into `~/.claude/skills/`.
3. Optional: copy the example agents from `agents/` into `~/.claude/agents/` (create the folder if it's missing).
4. Start a new Claude Code session.

## Use it

**1. Run it** on 1 to 5 examples of one kind of work. Give the correct answer when you have one:

```text
/model-match Task 1: Fix the spelling only: "I definately agree." Correct answer: "I definitely agree."
Task 2: Write one SQLite query that ... Correct answer: ...
```

**2. Read the match.** You get a pass/fail table for small, medium and large, and the smallest model that passed every task.

**3. Save the agent** it shows you, for example as `~/.claude/agents/study-solver.md`. The `model:` line pins the model.

**4. Use it** in a new session:

```text
Use the study-solver agent to fix this query. Each student should appear only once: ...
```

A real example, step by step: [examples/sql-duplicates](examples/sql-duplicates).

**Run the test 3 times before you pin a model.** One run can mislead, as the results below show.

## What happened in our tests

All on 2 December 2026 with Haiku 5.5, Sonnet 5.5 and Opus 5.5.

**Student test:** 5 tasks (Python bug, SQL query, probability, strict summary, logic puzzle), run 3 times. Every answer was also graded with code written before the runs, and it agreed with the skill on all 45. The tasks, the grader and every answer are in [tests/student-test](tests/student-test): run `python3 grade.py` there to check them.

| | Small (Haiku) | Medium (Sonnet) | Large (Opus) | Skill picked |
|---|---|---|---|---|
| Run 1 | 5/5 | 5/5 | 5/5 | Haiku |
| Run 2 | 4/5 | 4/5 | 5/5 | Opus |
| Run 3 | 5/5 | 5/5 | 5/5 | Haiku |
| **Total** | 14/15 | 14/15 | 15/15 | |

In run 2, Haiku's SQL query listed tied students twice, and Sonnet answered the probability question with 5/54 (correct: 125/1296).

**Earlier counting puzzle** (right answer 227), run 3 times: Haiku was right 2 of 3 times, Sonnet 3 of 3, Opus 2 of 3. All three passed a spelling and an email task in those runs.

These are tiny tests and the gaps could be chance, so they don't rank the models. They do show why one run isn't enough.

## Good to know

- **It uses your plan's limits.** In our runs each tested model used about 50,000 to 64,000 tokens, mostly setup.
- **Claude is the judge, and it isn't blind.** It knows which model wrote each answer. Give correct answers where you can, and check important answers yourself.
- **It's only instructions, with no scripts.** The skill tells Claude not to touch files or run commands, but that isn't a hard lock. Keep permission prompts on.
- **Don't paste private data.** Use made-up examples.
- **The example agents are only examples.** Pin what wins your own test, and retest when the models change.

Made for the Instagram reel "3 AI models, 1 exam" by [@manushipsai](https://www.instagram.com/manushipsai/). Not affiliated with or endorsed by Anthropic.

[MIT licence](LICENSE)
