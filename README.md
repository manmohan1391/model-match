# Model Match

**Don't fire a cannon at a mosquito.** A Claude Code skill that gives your own tasks to a small, a medium and a large Claude model, scores the answers, and names the smallest one that passed everything.

## Install

You need Claude Code.

1. Copy `skills/model-match` into `~/.claude/skills/`.
2. Optional: copy the example agents from `agents/` into `~/.claude/agents/`. Create the folder if it's missing.
3. Start a new Claude Code session.

## Use

```text
/model-match Task 1: Fix the spelling only: "I definately agree." Correct answer: "I definitely agree."
Task 2: Summarise this paragraph in 20 words: ...
```

Give the correct answer when you have one. At the end you get an agent file for the winning model, which you can save yourself.

## What happened in our test

The same 3 tasks, run 3 times on 2 December 2026 with Haiku 5.5, Sonnet 5.5 and Opus 5.5. All three passed the spelling and email tasks every time. The third was a counting puzzle (right answer: 227):

| | Small (Haiku) | Medium (Sonnet) | Large (Opus) |
|---|---|---|---|
| Run 1 | 227 | 227 | **226** |
| Run 2 | **228** | 227 | 227 |
| Run 3 | 227 | 227 | 227 |

This is a tiny test of one puzzle. It doesn't show which model is better in general. It does show why one run isn't enough: **run your test at least 3 times before you pin a model.**

## Good to know

- **It uses your plan's limits.** In our runs each tested model used about 50,000 to 64,000 tokens, mostly setup.
- **The judge isn't blind.** Claude knows which model wrote each answer.
- **It's only instructions, with no scripts.** The skill tells Claude not to touch files or run commands, but that isn't a hard lock. Keep permission prompts on.
- **Don't paste private data.** Use made-up examples.
- **The example agents are only examples.** Pin what wins your own test, and retest when models change.

Not affiliated with or endorsed by Anthropic.
