# How to launch the testers in each environment

The test is the same everywhere: one tester per persona, the simplest model, only the brief. What changes is the tool that launches them and the browser they have. Read only the section for where you are running.

If the environment's own instructions say something different about how to call its tools, they win: they are up to date with the installed version.

## What "the simplest model" means

Each provider's fast, cheap tier, with its reasoning option at the lowest value.

- Hints in the name: `haiku`, `flash`, `mini`, `lite`, `nano`.
- If the name is a codename that says nothing, do not guess: read the description the environment or the provider gives for each model, or ask which one is the fast model.
- Use subscription accounts. An API instance that bills per token, only with the user's permission.

## Claude Code

- The `Agent` tool, with `model: "haiku"` and the brief as `prompt`. Launch them all in one message so they run in parallel.
- Browser: the editor's preview, Claude in Chrome, or a Playwright MCP. The subagent inherits the session's tools. If one is loaded on demand, say in the brief how to load it.
- Screenshot walkthrough: continue the conversation with the same tester using `SendMessage` and its id.

## Codex

- Use its subagent tool (`spawn_agent`) with the fastest model it offers and the lowest reasoning effort, and wait for them to finish.
- If your version does not let you pick a model per subagent, lower only the effort and leave the brief untouched. Say so under the limits of the test: a strong model guesses more and finds less.
- Browser: whatever the session has (Codex's browser or a Playwright MCP). Without one, a screenshot walkthrough.

## T3 Code

T3 Code can send each tester to a different provider. Use it: it is the closest thing to having different people.

1. **See what is there.** Call `orchestrator_capabilities` once. Usable instances have `canRunChildTask` true and empty `constraints`. To send a tester to a provider other than yours, that instance needs `canRunCrossProviderChildTask`.
2. **Pick each instance's simple model** and the lowest value of its reasoning option. The option's name changes per provider (`effort` on Claude, `reasoningEffort` on Codex, `thought_level` on Gemini): use the `id` and `values` listed under that model's `options`. Always write it, because if you leave it out the tester inherits your effort.
3. **Ask the user which accounts and models to use.** Show the usable instances by their `displayName` (for example "Claude Personal", "Codex Work"), each with the simple model you suggest, and put your recommendation first: one account per provider, the one that matches the repository's owner. Let them pick several. The accounts and their quota are theirs, so do not choose in silence. Skip the question only if they already said which to use, or if there is a single usable instance.
4. **Spread the personas** across what they picked. With three testers and three providers, one on each. Several accounts of the same provider count as one for spreading.
5. **Launch each tester** with `delegate_task`:
   - `task`: the full brief. The child does not see your conversation.
   - `target`: `providerInstanceId`, `model` and `options` from step 1.
   - `role: "test"`, `isolation: "shared"` (the tester edits no files), `mode: "async"`.
   - `title` with the persona, and a fixed `clientRequestId` per tester and round, so a retry does not duplicate it.
6. **Do not check status in a loop.** T3 wakes you when a tester finishes or asks something. Then read its report with `task_status`.
7. **If the tester is on your own provider** and your native subagent tool can use the simple model, use it instead of `delegate_task`. It is also more reliable: a delegated child sometimes refuses a brief because it came from another agent and not from the user. The first line of the brief, which says the user asked for the test, is there for that. If a child still refuses, do not argue with it: launch that persona with the native tool.

Browser in T3 Code: the `preview_*` tools. Ask in the brief that each tester open their own new tab with their address (`?tester=N`), not touch anyone else's, and close it at the end. A child on another provider may have no browser: add to the brief "if you have no tool to open and use web pages, say so at once and stop". With that tester, do the screenshot walkthrough, or move the persona to a provider whose children do have a browser and say so under the limits of the test.

Screenshot walkthrough in T3 Code: continue with the same tester by sending each screenshot with `t3_thread_send` to its `childThreadId`. Each send to a child thread that already finished starts a new task and returns its `taskId`.

## Other agents

- **With subagents** (Cursor, OpenCode and the like): the fastest model they offer, with the brief and nothing else.
- **Without subagents:** do not play the tester yourself. You have already seen the code, so you cannot see the screen as someone new. Launch another agent as a separate, non-interactive process with the brief and a screenshot walkthrough (for example `claude -p --model haiku` or `codex exec`). If that is not possible either, say so and hand over only the tasks and the brief for someone to run.
