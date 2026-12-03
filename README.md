<div align="center">

<img src="docs/images/banner.png" alt="Model Match: test your own tasks on small, medium and large Claude models, and keep the smallest one that passes" width="100%">

<br>

[![Claude Code skill](https://img.shields.io/badge/Claude_Code-skill-b06bff?style=flat-square)](https://code.claude.com/docs)
[![Release](https://img.shields.io/github/v/release/manmohan1391/model-match?style=flat-square&color=ffc44d)](https://github.com/manmohan1391/model-match/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-43dcff?style=flat-square)](LICENSE)
[![No scripts](https://img.shields.io/badge/scripts-none-35e6a4?style=flat-square)](skills/model-match/SKILL.md)

**Don't fire a cannon at a mosquito.** Find out which Claude model your work really needs, by testing it on your own tasks.

[Install](#-install) · [How to use](#-how-to-use) · [Example](#-real-example) · [Test results](#-what-happened-in-our-tests) · [FAQ](#-faq)

</div>

---

## ✨ What it does

| | |
|---|---|
| 🧪 **Tests** | Gives the same 1 to 5 tasks to a small (Haiku), a medium (Sonnet) and a large (Opus) Claude model |
| ✅ **Scores** | Sets pass rules before it reads any answer, then marks each answer pass or fail |
| 🎯 **Picks** | Names the **smallest model that passed every task** |
| 📌 **Pins** | Gives you a ready agent file with that model in it, so you don't have to choose again |

It is one text file with instructions. No scripts, no installs, no API keys.

> [!NOTE]
> You need [Claude Code](https://code.claude.com/docs). Claude's Free plan doesn't include it.

---

## 📦 Install

<img src="docs/images/step-1-install.png" alt="Copy the skills/model-match folder from this repository into ~/.claude/skills/ on your computer" width="100%">

**macOS / Linux**

```bash
git clone https://github.com/manmohan1391/model-match
mkdir -p ~/.claude/skills && cp -R model-match/skills/model-match ~/.claude/skills/
```

<details>
<summary><b>Windows (PowerShell)</b></summary>

```powershell
git clone https://github.com/manmohan1391/model-match
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse model-match\skills\model-match "$HOME\.claude\skills\"
```

Not tested on Windows yet. If something goes wrong, please [open an issue](../../issues).
</details>

<details>
<summary><b>No git? Download the ZIP</b></summary>

1. Download the [latest release](../../releases/latest) and unzip it.
2. Copy the `skills/model-match` folder into `~/.claude/skills/` (create the folder if it's missing).
</details>

Then **start a new Claude Code session**. Skills load when a session starts.

---

## 🚀 How to use

### 1. Run it on your own tasks

<img src="docs/images/step-2-run.png" alt="Typing /model-match with five tasks in Claude Code; all three models pass and the match is haiku" width="100%">

Type `/model-match`, then 1 to 5 short examples of **one kind of work**. Add the correct answer when you have one:

```text
/model-match Task 1: Fix the spelling only: "I definately agree." Correct answer: "I definitely agree."
Task 2: Summarise this paragraph in 20 words: ...
Task 3: Write one SQLite query that returns ... Correct answer: ...
```

You get a pass/fail table for each model and the **match**: the smallest model that passed everything.

> [!TIP]
> **Run it 3 times before you pin a model.** In our own test, run 1 picked Haiku and run 2 picked Opus.

### 2. Save the agent it gives you

<img src="docs/images/step-3-save.png" alt="The agent file study-solver.md with the line model: haiku highlighted" width="100%">

At the end, the skill shows an agent file. It doesn't save anything itself: you save it, for example as `~/.claude/agents/study-solver.md`. The `model:` line pins the winner. Make one agent per kind of work.

### 3. Use it on real work

<img src="docs/images/step-4-use.png" alt="Asking the study-solver agent to fix a query; it returns a fixed query and the duplicate students disappear" width="100%">

In a new Claude Code session, ask for the agent by name:

```text
Use the study-solver agent to fix this query. Each student should appear only once: ...
```

---

## 🔍 Real example

The images above come from a real run. The full prompt, the agent file and the answer, with our check of the result, are in [examples/sql-duplicates](examples/sql-duplicates).

The [`agents/`](agents) folder has three more example agents (`chappal` on Haiku, `sword` on Sonnet, `cannon` on Opus). They are only examples: pin whatever wins **your** test.

---

## 📊 What happened in our tests

<img src="docs/images/results.png" alt="Student test results: Haiku 14 of 15, Sonnet 14 of 15, Opus 15 of 15; the skill picked Haiku, then Opus, then Haiku" width="100%">

All on 2 December 2026 with Haiku 5.5, Sonnet 5.5 and Opus 5.5.

**Student test:** 5 tasks (Python bug, SQL query, probability, strict summary, logic puzzle), run 3 times. We also graded every answer with code written before the runs, and it agreed with the skill on all 45. In run 2, Haiku's SQL query listed tied students twice, and Sonnet answered the probability question with 5/54 (correct: 125/1296).

Check it yourself: the tasks, the grader and every answer are in [tests/student-test](tests/student-test).

```bash
cd tests/student-test && python3 grade.py
```

**Earlier counting puzzle** (right answer 227), run 3 times: Haiku was right 2 of 3 times, Sonnet 3 of 3, Opus 2 of 3. All three passed a spelling and an email task in those runs.

> [!IMPORTANT]
> These are tiny tests, and the gaps could be chance, so they don't rank the models. They show why one run isn't enough.

---

## ⚠️ Good to know

| | |
|---|---|
| 💳 **It uses your plan's limits** | Each tested model used about 50,000 to 64,000 tokens in our runs, mostly setup |
| 👀 **Claude is the judge** | It knows which model wrote each answer. Give correct answers where you can, and check important ones yourself |
| 🔒 **Instructions only** | The skill tells Claude not to touch files or run commands, but that isn't a hard lock. Keep permission prompts on |
| 🙈 **No private data** | Use made-up examples, not real names, numbers or company code |
| 🔁 **Models change** | `haiku`, `sonnet` and `opus` point to the current version of each. Retest when they change |

---

## ❓ FAQ

<details>
<summary><b><code>/model-match</code> doesn't appear</b></summary>

Check that this file exists: `~/.claude/skills/model-match/SKILL.md`. Then start a **new** Claude Code session. The skill only runs when you type `/model-match`; Claude won't start it on its own.
</details>

<details>
<summary><b>It says a model isn't available</b></summary>

Some plans or organisations limit which models you can use. The skill leaves that model out and tells you.
</details>

<details>
<summary><b>None of the models passed</b></summary>

The skill says so. Check that your pass rules and correct answers are right, try clearer tasks, or test a bigger model.
</details>

<details>
<summary><b>How many tasks should I give it?</b></summary>

Up to 5 short tasks of the **same kind** of work: what you would actually ask Claude to do every day. Mixed tasks give a less useful match.
</details>

---

<div align="center">

Made for the Instagram reel **"3 AI models, 1 exam"** by [@manushipsai](https://www.instagram.com/manushipsai/)

[MIT licence](LICENSE) · Not affiliated with or endorsed by Anthropic

</div>
