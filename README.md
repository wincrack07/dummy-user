<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="dummy-user: subagents that use your screen like first-time users and tell you what they didn't understand." src="assets/banner-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://skills.sh"><img alt="Agent skill" src="https://img.shields.io/badge/agent%20skill-usability-f1b82d?style=flat-square&labelColor=2b1b0f"></a>
  <img alt="Works with Claude Code, Codex and T3 Code" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20T3%20Code-dce7f5?style=flat-square&labelColor=2b1b0f">
  <img alt="Levels: light, med and high" src="https://img.shields.io/badge/levels-light%20%C2%B7%20med%20%C2%B7%20high-fdfcfa?style=flat-square&labelColor=2b1b0f">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-f1b82d?style=flat-square&labelColor=2b1b0f"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.es.md">Español</a>
</p>

<p align="center">
  <b>A simple model that can't see your code behaves a lot like someone opening your screen for the first time.</b>
</p>

```bash
npx skills add wincrack07/dummy-user
```

Then, in [Claude Code](https://claude.com/claude-code), Codex, or a [T3 Code](https://github.com/pingdotgg/t3code) thread: **"run the dummy user on this screen"**, or `/dummy-user`.

---

## ✦ What it does

|   |   |
|---|---|
| **Launches first-time users** | One subagent per persona, on the simplest model available. They use the screen without seeing the code, the diff or the docs. |
| **Asks who your users are** | Three short questions before it starts: who uses the screen, how used to computers they are, and where they use it. It offers its own guess from your repo, so a "yes" is enough. Then it shapes the personas to match. |
| **Mixes providers** | In T3 Code it asks which of your accounts and models to use, then spreads the personas across them (Claude, Codex, Gemini). Different models get stuck in different places, just as different people do. |
| **Gives them goals, not buttons** | Tasks read like "let your new cashier take payments". Tell them where to click and you are no longer testing whether they can find it. |
| **Tests without touching anyone** | It builds a page with the real HTML, CSS and JS and a simulated API. Saving writes nowhere, and every tester starts from zero. |
| **Checks before it believes** | It compares what each tester said with what they really did, sets aside tool failures, and reproduces every blocker before fixing it. |
| **Fixes and tests again** | It applies the changes and repeats with new testers, to see which doubts are gone and which remain. |
| **Compares proposals** | With several versions of a screen, each tester sees only one, and the report compares them task by task. |
| **Compares with the original** | With `compare`, the same personas use the screen as it was and as you are making it now, and the report says, task by task, whether the new one is better and what got worse. |
| **Respects your repo** | It reads `AGENTS.md` and `CLAUDE.md`. It does not deploy, delete data, send anything, or commit on its own. |

## ✦ A real run

A staff screen for a small shop's point of sale, written the way first drafts usually come out. Level `med`: three testers, four tasks, two rounds. Run in T3 Code 0.1.12.

<table>
<tr>
<td width="50%"><b>Before</b><br><img src="examples/staff-screen/before.png" alt="The staff screen before: role codes, a numeric Scope column, unlabelled icons and the error ERR_PIN_CONFLICT (409)"></td>
<td width="50%"><b>After round 1</b><br><img src="examples/staff-screen/after.png" alt="The staff screen after: plain words for each permission, labelled buttons and a message confirming what was saved"></td>
</tr>
</table>

| Round | Tasks really saved | Said "done" and it was not saved | Words not understood |
|---|---|---|---|
| 1 · before | 4 of 12 | 8 | 16 |
| 2 · after the fixes | 12 of 12 | 0 | 4 |

In round 1, two of the three testers did every task on screen and reported them finished. Neither pressed `Sync`, so nothing was saved. The action log showed it; their reports did not.

> *"The red `ERR_PIN_CONFLICT (409)` message with no explanation of what to do."* Literal cashier, round 1
>
> *"The green confirmation messages say exactly what happened, including the new code."* Rushed beginner, round 2

What the run did not show is as useful: no tester made a wrong click in either round, the Codex child had no browser, and one delegated child refused the brief. It is all in the report's limits.

The page, the corrected page and the full report are in [`examples/staff-screen`](examples/staff-screen).

## ✦ How a test runs

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#fdfcfa','primaryTextColor':'#2b1b0f','primaryBorderColor':'#2b1b0f','lineColor':'#6f6259','edgeLabelBackground':'#fdfcfa','fontFamily':'Figtree, ui-sans-serif, system-ui, sans-serif','fontSize':'16px'}}}%%
flowchart TB
  subgraph prep [" "]
    direction LR
    A([1 · Understand<br/>target · tasks · criterion]) --> B([2 · Prepare<br/>test page]) --> C{{3 · Launch<br/>one tester per persona}}
  end
  subgraph loop [" "]
    direction LR
    D([4 · Check<br/>said against done]) --> E([5 · Fix<br/>remove before adding]) -. still stuck .-> F([6 · Another round<br/>new testers]) -.-> G([Report<br/>findings · changes · limits])
    E --> G
  end
  prep --> loop

  classDef base fill:#fdfcfa,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  classDef lead fill:#f1b82d,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  classDef sky fill:#dce7f5,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  class A,B,D,E,G base;
  class C lead;
  class F sky;
  style prep fill:none,stroke:none;
  style loop fill:none,stroke:none;
```

## ✦ Levels

| | `light` | `med` (default) | `high` |
|---|---|---|---|
| Testers in parallel | 1 | 3 | 5 |
| Tasks | 3, happy path | 4–5, one with an error | 6–8: errors, empty states, undo, phone |
| Rounds | 1 | 2 | 3 |
| What it fixes | the obvious | everything that needs no backend | everything; backend is proposed separately |

```text
/dummy-user                         level med, on what you are working on
/dummy-user light                   a quick test
/dummy-user high adding a user
/dummy-user med https://staging.example.com/users --report-only
```

In Codex it is `$dummy-user`. Settings that override the level: `--personas 1,4`, `--rounds 2`, `--mobile`, `--report-only`, `--no-questions`.

## ✦ Compare with the original

```text
/dummy-user compare                       the base branch's screen against your working tree
/dummy-user compare light --before v2.3
/dummy-user compare --before https://app.example.com/users --report-only
```

- **Original and new.** The new version is your working tree as it is, uncommitted changes included. The original is the base branch's, or the commit, branch or URL you pass with `--before`. It is taken out with `git show` or a separate worktree, so your work in progress is never stashed or switched.
- **Same conditions.** Both versions get the same data, tasks and width, and each persona runs on the same model on both, so a difference comes from the screen.
- **Blind testers.** Each persona tests both versions, with a different tester on each. The versions have neutral names, so no tester knows which one is the old one, or that there is another.
- **Regressions first.** The report gives a verdict per task (better, same, worse) and lists first what got worse: a task that no longer gets done, a word that stopped making sense, more clicks for the same thing.
- **Fixes go to the new one.** The original is the measure and is never touched. Later rounds test only the new version, against the original's first results.

The first round launches twice the testers, one per persona and version. The details are in [`references/compare.md`](skills/dummy-user/references/compare.md).

## ✦ The personas

| # | Persona | How they behave | What they uncover |
|---|---|---|---|
| 1 | **Rushed beginner** | Reads no help, clicks the first thing that looks right. | What cannot be understood at a glance. |
| 2 | **Literal cashier** | Reads every word literally, no acronyms or foreign words. | Jargon and ambiguous text. |
| 3 | **Wary** | Afraid of breaking something, looks for undo. | Actions with no confirmation or way back. |
| 4 | **Older, on a phone** | Tired eyes, a 390 px screen. | Small text, low contrast, small buttons. |
| 5 | **Comes from another system** | Expects the words of their Excel or old program. | Names that do not match the trade's. |
| 6 | **Keyboard only** (optional) | Moves with Tab and Enter. | What cannot be reached or has no name. |

The jobs come from a point of sale and are placeholders. The skill asks who really uses your screen, keeps each persona's character, and gives it the real job, vocabulary and device. It can add a persona the list lacks, such as someone reading in a second language. Pass `--no-questions` to skip the questions and let it work from the repo.

## ✦ Where they test

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#fdfcfa','primaryTextColor':'#2b1b0f','primaryBorderColor':'#2b1b0f','lineColor':'#6f6259','edgeLabelBackground':'#fdfcfa','fontFamily':'Figtree, ui-sans-serif, system-ui, sans-serif','fontSize':'16px'}}}%%
flowchart LR
  P([test page<br/>save anything]) -- if it cannot be built --> S([demo server<br/>save, never delete])
  S -- if there is none --> U([real URL<br/>read only])
  P -. no browser for the subagent .-> K([screenshot<br/>walkthrough])

  classDef ok fill:#dce7f5,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  classDef mid fill:#f1b82d,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  classDef stop fill:#2b1b0f,stroke:#2b1b0f,stroke-width:2px,color:#fdfcfa;
  classDef off fill:#e7e0d6,stroke:#6f6259,stroke-width:2px,color:#4b3b2f,stroke-dasharray:5 4;
  class P ok;
  class S mid;
  class U stop;
  class K off;
```

1. **A test page.** The real HTML, CSS and JS with a simulated API. A small server that ships with the skill records each tester's clicks and calls, which is what makes it possible to check what each one did. The recipe is in [`references/harness.md`](skills/dummy-user/references/harness.md).
2. **The project's local server**, in its demo mode and with the test account its instructions name.
3. **A URL**, read only: the tester stops before the final button and describes what they were about to do.

## ✦ Install

<table>
<tr><td><b>skills CLI</b></td><td>

```bash
npx skills add wincrack07/dummy-user
```

</td></tr>
<tr><td><b>Manual</b></td><td>

Copy the `skills/dummy-user` folder into your agent's skills directory: `~/.claude/skills/`, `~/.codex/skills/` or `~/.agents/skills/`. To share it with a repository, into its `.claude/skills/` or `.agents/skills/`.

</td></tr>
</table>

T3 Code needs no separate install: the agent of each thread uses it, so it is enough to have it on the provider you orchestrate with.

**It also triggers on prompts like:**

> - *"Run the dummy user on this screen."*
> - *"Test it like someone who doesn't know."*
> - *"Compare these two proposals with first-time users."*
> - *"Is the new version of this screen easier than the old one?"*

The skill is written in English and works in the language of your screen: for a Spanish UI, the testers, the tasks and the report are in Spanish.

<details>
<summary><b>Requirements</b></summary>

- An agent that can launch subagents: Claude Code (testers use `haiku`), Codex, or T3 Code with its delegation tools. How to launch in each is in [`references/environments.md`](skills/dummy-user/references/environments.md).
- A browser tool the subagent can use: the editor's or T3 Code's preview, Claude in Chrome, or a Playwright MCP. Without one, the walkthrough is done with screenshots.
- Python 3 for the test page's server. Standard library only.

</details>

<details>
<summary><b>Notes and limitations</b></summary>

- A tester walking through a large screen can take more than 10 minutes and spend hundreds of thousands of tokens, even on the cheapest model. `high` says how many it will launch before it starts.
- A simple model is not a person. It finds confusing text, missing steps and controls that do not do what they seem to. It does not replace a test with your real users.
- The action log exists only on the test page. On a demo server or a URL, the check is manual.
- The test page catches calls made with `fetch`. If your screen uses something else, it has to be adapted.
- The T3 Code instructions were written against version 0.1.12 (November 2026). There, a Codex child thread had no browser, so that persona had to move to another provider. In Codex, picking a model per subagent depends on the version.

</details>

<details>
<summary><b>Files</b></summary>

```text
skills/dummy-user/
├── SKILL.md                    the test flow, the personas and the brief
├── agents/openai.yaml          name and description for Codex
├── scripts/harness_server.py   serves the test page and records each tester's actions
└── references/
    ├── harness.md              the test page: simulated API and action log
    ├── environments.md         how to launch testers in Claude Code, Codex and T3 Code
    ├── compare.md              compare: the original screen against the new one
    └── brief-es.md             the brief and personas in Spanish
examples/staff-screen/          the real run above: before, after and report
```

</details>

---

<p align="center">
  <a href="https://juliosaldana.com"><img src="assets/made-by.png" width="56" alt="Julio Saldaña logo"></a><br>
  <sub>Made by <a href="https://juliosaldana.com"><b>Julio Saldaña</b></a> · <a href="LICENSE">MIT</a></sub>
</p>
