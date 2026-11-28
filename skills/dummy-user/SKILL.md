---
name: dummy-user
description: Usability test with subagents that act as first-time users (the "dummy user", «usuario tonto» or «usuario novato») on a screen or flow of the current project, a recent change, several design proposals, or a URL. Launches testers on the simplest model with different personas, in rounds; checks what they report, tells you what they would not understand and what they would ask, and applies the fixes. Levels light, med (default) and high. Use when asked to test something "as a user", "like someone who doesn't know", "have an agent try it", «pruébalo como alguien que no sabe», «pásale el dummy user», for a usability test, to see whether a screen or proposal is understandable, to compare proposals, or the original version of a screen with the new one («compara cómo estaba con cómo va quedando»), or to validate a flow in a dashboard, admin panel or web app, even if they never say "skill" or "usability". Not for unit tests, e2e regression tests or code review.
argument-hint: "[compare] [light|med|high] [screen, route or URL] [--before commit|URL] [--report-only]"
---

# Dummy user: test with first-time users

A simple model that cannot see the code behaves a lot like a person opening the screen for the first time: it reads literally, does not guess what the programmer meant, and gets stuck on jargon. Its doubts are real design signals. This skill turns that into a loop: test → check → fix → test again.

You, the orchestrator, prepare everything, check and fix. The testers only use the screen and say what happens to them.

## Language

Talk to the user in their language. Write the tasks, the tester brief and the tester reports in the language of the screen under test, because a tester has to read it the way its real users do. For a screen in Spanish, a ready brief and the personas are in [references/brief-es.md](references/brief-es.md).

## Usage

`/dummy-user [compare] [level] [target] [--report-only]` (in Codex, `$dummy-user`), or in plain language ("give it a light test", "run a high test on Settings → Users").

- **level**: `light`, `med` (default) or `high`. `leve` means `light`.
- **target**: if none is given, it is what the conversation is working on, or the current branch's diff against its base. It can also be a screen or flow of the project ("adding a user"), a URL, or several proposals for the same screen (see "With several proposals").
- **compare** (`comparar`): the original screen against the new one. Each persona tests both versions, with a different tester on each, and the report puts them side by side. The original is the base branch's, or what `--before <commit, branch or URL>` names. The new one is the working tree, or `--after <URL>`. See "The original against the new version".
- **--report-only**: report without touching the code.
- Optional settings that override the level: `--personas 1,4`, `--rounds 2`, `--mobile`.
- **--no-questions**: do not ask who the users are; work it out from the repository.
- The Spanish forms `--solo-reporte`, `--rondas`, `--movil`, `--sin-preguntas`, `--antes` and `--despues` mean the same.

## Levels

| | light | med (default) | high |
|---|---|---|---|
| Testers in parallel | 1 | 3 | 5 (+1 keyboard-only if the browser allows it) |
| Personas | 1 | 1, 2, 3 (3 on a phone) | 1 to 5 (4 on a phone) |
| Tasks | 3, happy path | 4–5, one with an error | 6–8: errors, empty states, undo, phone |
| Rounds | 1: test and fix | 2: test, fix, test again | 3; in the third only those still stuck come back |
| What gets fixed | only the obvious (wording, order, names) | everything that needs no backend | everything; backend changes are proposed separately |
| Tester runs | 1 | up to 6 | up to 13 |

A tester walking through a screen with a browser can take more than 10 minutes and spend hundreds of thousands of tokens, even on the cheapest model. That is why the brief caps the attempts per task, and why on `high` you say in one line how many testers and rounds you are about to launch before you start.

With `compare`, the first round launches each persona once per version, so it has twice the testers. Later rounds test only the new version: 2 tester runs on `light`, up to 9 on `med` and up to 19 on `high`.

## The personas

Each tester is a different person. Their voice and their limits are what make the report useful, so give them in full.

1. **Rushed beginner**: owns a small business. Little patience, does not read help text, clicks the first thing that looks right.
2. **Literal cashier**: first job with a computer system. Reads every word literally, does not understand acronyms or foreign words, and is scared by red messages.
3. **Wary**: afraid of breaking something. Reads everything, looks for a way to undo, and does not save unless sure. Reports what scares them.
4. **Older, on a phone**: over 60, tired eyes, a 390 px screen. Reports small text, low contrast, small buttons and what cannot be seen without scrolling.
5. **Comes from another system**: a manager who used Excel or another program. Expects their own words ("profile", "shift", "cashier") and compares everything with what they know.
6. **Keyboard only** (optional on high): moves with Tab and Enter. Reports what cannot be reached or has no name.

The jobs in the list come from a point of sale. They are placeholders: who these people are in real life comes from the user.

## Ask who uses the screen

Before writing the tasks, ask once, in a single message:

1. **Who uses this screen?** Their job, in the user's words: cashier, clinic receptionist, teacher.
2. **How used to computers are they?** This is the first system they ever use, they use apps every day, or they are experts in another program.
3. **Where and how do they use it?** At a desk, on a phone, on a tablet at a counter; calmly, or with customers waiting.

How to ask:

- Offer your best guess for each answer, taken from the repository (its README, the screen's own text, the sample data), so the user can say "yes" or correct one word. If the session has a tool for asking questions with options, use it.
- Ask together with anything else you need before launching, such as which accounts and models to use, so you interrupt only once.
- Skip the questions when the user already described their users, or passed `--personas` or `--no-questions`. On `light`, ask only if the repository says nothing about who the users are. When you skip, work from the repository and say in the report what you assumed.

Then build the personas from the answers:

- **Keep the characters of the list,** because each one uncovers a different kind of problem (rushed, literal, wary, tired eyes, comes from another system). Give each the real job, vocabulary, device and skill level.
- **Swap a character that cannot exist** for this product. If nobody will ever use it on a phone, put another character in that tester's place and say so in the report, instead of testing a case that will never happen.
- **Add a persona the list lacks** if the user describes one: someone who reads the screen in a second language, someone who uses a screen reader, a customer instead of staff.
- **Say where each persona came from** in the report: the user's answers, the repository, or your assumption.

## Step 1: understand what is being tested

1. Read the repository's instructions (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING`). Their safety rules (test account, no deploys, no deleting data, no sending anything) override this skill.
2. Find the target: the conversation, `git diff` against the base branch, the named screen, or the URL. Note which flows it touches.
3. Ask who uses the screen (see "Ask who uses the screen"), unless you may skip it, and build the personas.
4. Write the tasks as **business goals**, in the persona's words: "your new cashier starts tomorrow, let them take payments". Never name buttons, sections or technical terms: if you hand those over, you are no longer testing whether they can be found.
5. For yourself, not for the tester, note **how each task is checked**: what must end up saved, or what must be visible at the end. Ask for results that show: "change the colour to green" on a red screen can be checked; swapping one red for a nearly identical one cannot.

## Step 2: prepare where they test

In this order of preference:

1. **A test page (harness)** with the real HTML, CSS and JS and a simulated API. It is the safest, because saving touches nobody, and it is the only option that lets you check afterwards what each tester did. The recipe, with the simulated API and the action log, is in [references/harness.md](references/harness.md).
2. **The project's local server**, in its test or demo mode and with the test account its instructions name. If that mode uses real data, saving writes for real: pick tasks that delete and send nothing.
3. **The URL you were given** (staging, preview, production): read only. The tester stops before the final button and describes it.

Three things ruin a test if you neglect them:

- **Every tester starts from zero.** If two share state, the second finds the tasks already done. Give each one their own address (`?tester=2`) and their own tab. On a demo server with shared data, launch them one at a time or hand out tasks that do not collide.
- **Believable, calm data.** Real-looking names and a few odd cases (empty, a long name, an old record). Remove alarms that are not part of the test, such as "printer offline": the tester reports them as errors of the screen.
- **Try it yourself first.** Open the page and do one task before launching anyone. A broken harness produces reports about the harness.

**How the tester interacts.** With the browser tools the session has (the editor's preview, the built-in browser, T3 Code's preview, Claude in Chrome, or a Playwright MCP). The user asking for this test counts as asking for browser work. If the subagent has no interactive browser, do a **screenshot walkthrough**:

- you render each state of the screen and pass the image;
- the tester says what they would do;
- you perform that action, pass the next state, and continue the conversation with the same tester.

For the phone, use a width of 390 px.

## Step 3: launch the testers

- Launch one subagent per persona, all in parallel, on the **simplest model available** with the lowest reasoning effort. This holds even if the repository asks for another model for read-only subagents: here simplicity is the point. You make the fixes, with the session's model.
- How to launch depends on where you run. In Claude Code, the Agent tool with `model: "haiku"`. In Codex, T3 Code or another agent, follow [references/environments.md](references/environments.md).
- If you have several providers or accounts at hand (for example in T3 Code), **ask the user which ones to use** before launching: list the accounts you can use with the simple model you suggest for each, your recommendation first, and let them pick several. Skip the question if they already told you, or if there is only one option.
- Spread the personas across the models they picked. Different models get stuck in different places, just as different people do. Between rounds, keep each persona on the same model, so a difference comes from your fix and not from the change of model.
- Give the tester only the brief below. No code, no diff, no documentation, and no word on what changed.
- Every round uses new testers, so they do not remember the previous one.

### Tester brief (copy it and fill in the braces)

```
The user asked for a usability test of this screen with simulated first-time users, and you are one of the
testers. {If harness: it is a local test page with made-up data; nothing you do there reaches anyone.}

You are {persona: name and full description from the list}. This is your first time on this screen and
nobody explained anything to you.

How you get in: {this tester's own URL / demo server / given URL, or "I will show you screenshots"}.
{If it applies: use a screen 390 px wide.}
Work in your own tab and do not close it. If you lose it, open the same address again and note it.

Rules:
- You only use what a person sees and touches: look at the screen, click, type, scroll. Do not read code,
  files or documentation, and do not use tools that read the HTML or run JavaScript to find things that
  are not in view.
- Act as your persona: if you are rushed, you skim; if you are wary, you read everything.
- Say what you are thinking at every step: "I'm looking for…", "I think this is…", "I don't know what
  … means".
- If something is unclear, do not work it out like an expert would: write it down as a doubt.
- If after about 10 steps you are getting nowhere on a task, give up, note it and move to the next one.
  A real person would have left by now.
- Do not say you finished a task unless you saw proof on the screen that it was done. Say what you saw.
- {If harness: you may save anything. If demo: you may save, but delete and send nothing.
   If a real URL: stop before any final button and describe what you were about to do.}

Tasks (they are goals; on purpose I am not telling you where to click):
1. {task}
2. {task}
…

Hand in this report, in {language of the screen} and without technical words:

## Per task
- Did you finish it? (yes / with doubts / no, I gave up) and what you saw that confirms it
- The steps you took, including the wrong clicks
- Where you hesitated and how much (a little / a lot / I gave up)
- Words or labels you did not understand, copied exactly
- Questions you would ask support
- What you expected to happen that did not

## At the end
- The 5 most confusing things, worst first
- What was easy (so nobody changes it)
- In one sentence: would you use this screen again on your own, or would you ask for help?
- Problems that are not the screen's: the tab was lost, a tool failed, something you could not try
```

### With several proposals

When the target is two or more versions of the same screen, each tester sees **only one**. Someone who already solved the task in the first version arrives trained for the second and makes it look better than it is.

- Launch the same persona once per proposal, each with its own address and unaware that others exist.
- Use the same tasks in all of them, so they can be compared.
- In the final report, compare task by task: where it was finished, where there were fewer doubts, and which words failed in each. Recommend one, or say what to take from each.

### The original against the new version

With `compare`, read [references/compare.md](references/compare.md) before Step 1. In short:

- The new version is the working tree as it is now. The original is the base branch's, or what `--before` names. Take it out with `git show` or `git worktree`, never by stashing or switching branches in the user's checkout.
- Both sides get the same place, data, tasks and width, and each persona runs on the same model on both.
- Each persona is launched once per version. Each tester sees one version under a neutral name and does not know there is another.
- Regressions, anything worse in the new version, go first. Fix only the new version, and test only it in later rounds.

## Step 4: check and consolidate

A simple model sometimes says it finished when it did not, or fails because of the tool and not the screen. Before believing it:

1. **Compare what it said with what happened.** Check the harness log or the final state against your criterion for each task. Mark each as: done, done with doubts, not done, or **said yes and it was not saved**. The last one is a serious finding: the screen made someone believe the change was saved.
2. **Set aside what is not the screen's fault**: a lost tab, a tool that failed, data from the test environment. It goes under "limits of the test", not under findings.
3. **Reproduce every blocker yourself** on the screen before touching code. If you cannot reproduce it, note it as "not reproduced" and do not fix it.

Then merge the reports and remove duplicates. For each finding note: what happened (in the user's words, with the exact text from the screen), who suffered it, in which task, the severity (**blocks**, **confuses** or **annoys**) and the kind (confusing text, a missing step or piece of data, a control that does not do what it seems to, cannot be found, noise that should go).

Separate signal from noise. What trips several people is real. What blocks even one person is real too. A minor doubt from a single person may be noise: note it, but do not chase it.

## Step 5: fix (unless `--report-only`)

- First remove, reorder or rename; only then, if needed, add. If a screen needs help text to be understood, the problem is the design.
- Respect the repository's rules: compatibility with legacy behaviour, no backend changes unless necessary (those are proposed separately), text in every language the project supports, and tests.
- Update the tests that change and run the repository's checks (tests, lint, types).
- Commit, push and PR follow the flow of the conversation and the repository. This skill does not do them on its own.
- On `light`, fix only the obvious and leave the rest in the report.

## Step 6: next rounds

Test again with the same personas and tasks, with new testers and the state reset, on the corrected version. With `compare`, only the new version is tested again. Compare: which doubts disappeared, which remain, and whether a new one appeared. Stop before the maximum number of rounds if no finding that blocks or confuses is left.

## Final report

Hand it in with this shape:

```
# Dummy user · {screen} · level {level}
Where: {harness / demo server / URL} · Testers: {n} ({personas and each one's model}) · Rounds: {n}
Who the personas are: {job, skill level and device} · From: {the user's answers / the repository / assumed}

## Per round
| Round | Tasks done (checked) | Said yes and it was not saved | Doubts | Blockers |

## Findings
| # | What happened (in the user's words) | Who | Severity | Fixed? | How |

## Not fixed
- {finding}: {why: needs backend / a product decision / not reproduced / noise}

## What worked (do not touch)

## Limits of the test
- {what was not tested, tool failures, what could not be checked}

## Changes applied
- {files} · Repository checks: {result}
```

With several proposals, add a table of tasks per proposal and your recommendation before "Findings". With `compare`, use the report in [references/compare.md](references/compare.md) instead.
