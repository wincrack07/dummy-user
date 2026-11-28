# Compare: the original screen against the new one

Read this when the user passes `compare` (`comparar`), or asks whether the new version of a screen is easier to use than the one it replaces, or whether a change made anything worse.

The test is the usual one, with the same personas, tasks, brief and checks. What changes is that the same personas use two versions of one screen, each tester sees only one, and the report puts them side by side.

## What is compared with what

- **The new version** is the screen as it is in the working tree now, unfinished and uncommitted changes included. With `--after <URL>` (`--despues`), a preview or staging address.
- **The original**, in this order:
  1. What `--before` (`--antes`) names: a commit, branch or tag, a URL such as production, or a file or folder.
  2. Otherwise, the commit where this branch left the default one: `git merge-base HEAD <default branch>`, with the remote's default branch when there is one. That leaves out this branch's commits and the uncommitted changes. On the default branch itself, or on a branch with no commits of its own, it is `HEAD`, and only the uncommitted changes are new.
- Check that the screen's files really differ between that commit and the working tree: `git diff <original> -- <the screen's files>`. If they do not, or the screen did not exist in the original, stop and say so. A new screen gets the usual test.
- Say in the report which commit or address was the original.

## Take out the original without touching the user's work

The working tree is the new version, often half done. Never `stash`, `checkout`, `reset` or switch branches in it.

- **For a test page**, take each file the view needs with `git show <commit>:<path>` and build the original's page next to the new one, in the session's scratch folder.
- **For a project that has to run**, `git worktree add --detach <scratch folder>/original <commit>`, give it its dependencies and start it on another port. When the test is over, `git worktree remove <scratch folder>/original`.
- **For a URL**, nothing to take out. Read "Same conditions" first.

## Same conditions on both sides

The screen is the only thing that may differ.

- **The same kind of place.** Both on test pages, or both on demo servers. If one side can only be read, like a production URL, test both read only: a version where saving works cannot be compared with one where it does not.
- **The same data and the same simulated API.** When the two versions call different routes, simulate the routes of both over one starting state, so a record looks the same from either side.
- **The same personas and tasks,** the same criterion for each task, and the same width for each persona on both versions.
- **The same model for each persona on both versions.** Persona 1 on the original and persona 1 on the new one run on the same account and model, so a difference comes from the screen.
- **Tasks that both versions allow.** A task only the new version allows, like a new feature, goes only to its testers and is reported apart. A task the new version no longer allows is a finding in itself.

## Each tester sees one version and does not know which

- Launch every persona twice, once per version, all in parallel. They are different testers, and none knows the other version exists.
- Give the two versions neutral names, like `a.html` and `b.html` or two ports, and choose at random which one is the original. Nothing the tester can reach says old, new, before, after, draft or v2: not the address, the tab title, a comment in the page's source, or the brief. Change it in the test copies when it does.
- Write down which one is the original outside the folder the testers are served from, with your other notes.
- Tester ids carry the version, `?tester=a1` and `?tester=b1`, so each log is kept apart.
- The brief is the usual one, word for word. It says nothing about a comparison.

## Read the two side by side

Check each tester as in Step 4, then pair persona with persona and task with task. For each pair, compare:

- the result, checked: done, done with doubts, not done, or said yes and it was not saved;
- how many clicks came before the call that proves the task, from the action log. Without a log, the steps in the tester's report;
- the words not understood, and the questions for support.

Give each task one verdict: **better**, **same**, **worse**, **only in the new one** or **only in the original**.

- **A regression** is anything worse in the new version: a task done on the original and not on the new one, a word that was understood and now is not, more clicks for the same task, or a "said yes and it was not saved" that the original did not have. Regressions go first in the report.
- **One tester per persona and version is little.** A difference in one persona is a hint, and the same difference in several is a finding. Do not call a version better on the word of one tester.
- **What confused people on both versions** was not caused by the change, and the change did not solve it either. Report it apart.
- What improved goes under what worked, so nobody undoes it.

## Fix, then test the new version again

- Fix only the new version. The original is the measure and is never touched.
- Fix the regressions first, then what confuses in the new version.
- Later rounds test only the new version, with new testers and the same personas, models and tasks, and compare it with the original's results from the first round. The original does not change, so it is not tested again.
- With `--report-only`, stop after the first round.

## Report

For a screen in Spanish, the same report is in [brief-es.md](brief-es.md).

```
# Dummy user · compare · {screen} · level {level}
Original: {commit, branch or URL} · New: {working tree on {branch}, with uncommitted changes / URL}
Where: {test pages / demo servers / URLs, read only} · Testers: {n} per version ({personas and each one's model}) · Rounds: {n}
Who the personas are: {job, skill level and device} · From: {the user's answers / the repository / assumed}

## Verdict
{One or two sentences: is the new version easier to use than the original, and where is it worse.}

## Task by task
| Task | Original | New, round 1 | New, last round | Verdict |
| 1. {task} | {1 of 3 done · 14 clicks} | {3 of 3 · 6 clicks} | {…} | {better} |

## Regressions
| # | What happened (in the user's words) | Who | Severity | Fixed? | How |

## On both versions
- {what confused people on the original and still does on the new one}

## What improved (do not touch)

## Not fixed
- {finding}: {why}

## Limits of the test
- {including anything that was not the same on both sides}

## Changes applied
- {files} · Repository checks: {result}
```
