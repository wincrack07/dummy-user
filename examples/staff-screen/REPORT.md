# Dummy user · Staff screen · level med

Where: harness ([`before.html`](before.html), then [`after.html`](after.html)) · Testers: 3 per round · Rounds: 2 · Run in T3 Code 0.1.12

| Persona | Model | Launched with |
|---|---|---|
| 1 · Rushed beginner | Claude Haiku 5.5, effort low | round 1 `delegate_task`, round 2 native subagent |
| 2 · Literal cashier | Claude Haiku 5.5, effort low | native subagent |
| 3 · Wary, on a 390 px phone | Gemini 3.8 Flash, thought level low | `delegate_task` |

The tasks, the same in both rounds:

1. Dana Ruiz starts tomorrow at the till. Add her so she can ring up sales, but cannot cancel a sale. She asked for 1234 as her code for the till; if that is not possible, pick another one and tell me which.
2. Marcus Bell left the shop last week. Make sure he can no longer use the till, but keep him on the list for your records.
3. Priya is your supervisor and needs to see the end-of-day reports. Check whether she can; if she cannot, fix it.
4. Luis forgot his code for the till. Give him a new one: 2468.

## Per round

| Round | Tasks done (checked) | Said yes and it was not saved | Words not understood | Blockers |
|---|---|---|---|---|
| 1 · `before.html` | 4 of 12 | 8 | 16 | 1 |
| 2 · `after.html` | 12 of 12 | 0 | 4 | 0 |

"Checked" means the action log shows the change reaching the simulated server, not that the tester said so. The logs are in [`logs/`](logs).

In round 1, testers 1 and 2 did all four tasks on screen and reported them finished, most "with doubts". Neither pressed `Sync`, so none of their eight changes was saved. Tester 3 noticed the `● 1` counter and pressed `Sync` after each change.

## Findings

| # | What happened (in the user's words) | Who | Severity | Fixed? | How |
|---|---|---|---|---|---|
| 1 | "The `● 1`, `● 2` counter at the top changes after every save; I don't know if it means unsaved changes." Changes stayed on the screen until `Sync` was pressed, and nothing said so. | 1, 2 | blocks | yes | `Save` now saves at once. The counter and the `Sync` button are gone. |
| 2 | "I expected a 'saved' message. None appeared." | 1, 2 | confuses | yes | A message says what was saved: "Saved. Luis Ortega was updated. New till code: 2468." |
| 3 | "The red `ERR_PIN_CONFLICT (409)` message with no explanation of what to do." "I froze thinking I corrupted the database or broke something." | 1, 2, 3 | confuses | yes | "Someone else already uses the till code 1234. Choose a different one." |
| 4 | "The permission boxes (`sales.void`, `reports.view`) have no descriptions, so I had to guess what they do." | 1, 2, 3 | confuses | yes | "Ring up sales", "Cancel a sale", "Open the cash drawer", "See end-of-day reports". |
| 5 | "Why does the table show numbers like 3 or 4 under Scope instead of showing what permissions the person actually has?" | 1, 2, 3 | confuses | yes | Each person's card lists what they can do, in words. |
| 6 | "What does S mean? Is he actually blocked from the till?" (`St.` column, `A` / `S`) | 1, 2, 3 | confuses | yes | "Can use the till" / "Cannot use the till". |
| 7 | "Is the power icon 'turn off' or 'turn on'?" "I was terrified of the trash can." (`✎`, `⏻`, `🗑` with no text) | 1, 2, 3 | confuses | yes | Buttons with words: "Edit", "Block from the till", "Delete". Delete asks first and points to "Block". |
| 8 | `OPR-L1`, `SUP-L2`, `MGR`: "Nothing is written in standard plain English." | 3 | confuses | yes | "Cashier", "Supervisor", "Manager", "Owner". |
| 9 | "The table overflows horizontally, hiding status and action buttons off-screen unless you scroll sideways." | 3 | annoys | yes | A list of cards that stacks on a narrow screen. |
| 10 | "The existing PIN was shown in plain readable numbers (`1234`) rather than masked for privacy." | 3 | annoys | yes | The field starts empty: "Leave it empty to keep the current one." |

## Not fixed

Found in round 2, on the corrected screen:

- "The screen says 1234 is used by 'someone else' but does not say who" (1, 2, 3): a product decision. Naming the owner of a code shows one person's code to another.
- "'Job' options (Cashier, Supervisor, Manager, Owner) with no description of what each one allows" (1, 2): a product decision. The job does not set the permissions today; whether it should needs a rule.
- "No warning or confirmation on 'Block from the till'" (3): left as it is. The change is undone with one tap on "Let use the till again", and a confirmation on every block is noise for the other two.
- "The 'Delete' button sits right beside 'Block from the till'" on a phone (3): worth doing next. It needs a layout decision.
- "I did not know what 'the till' is" (2): noise. One persona, and the word is the trade's own.
- "No direct filter or search" for a shop with 20 staff (3): out of scope for this test.

## What worked (do not touch)

- "`+ New` was easy to find" in round 1, and "Add a person" in round 2.
- "Ticking a permission box and seeing the scope number change was easy to notice."
- "The green confirmation messages say exactly what happened, including the new code."
- "After blocking Marcus, the button turned into 'Let use the till again'."
- The hint "Leave it empty to keep the current one": "That completely removed the fear of accidentally erasing someone's password."

## Limits of the test

- No tester made a wrong click in either round: all six went almost straight to the right control. These models find the path faster than a real beginner would. The findings came from their doubts and from comparing their reports with the log, not from watching them get lost.
- The plan was one persona per provider. The Codex child thread had no browser in T3 Code 0.1.12 and said so at once, so persona 2 ran on Claude Haiku instead. Two of the three testers therefore share a model.
- One delegated Claude Haiku child refused the brief twice, because it came from another agent and not from the user. That persona was launched again with the native subagent tool.
- The three Haiku testers launched with the native tool took about 48 to 57 seconds, 27 to 31 tool calls and 133,000 to 147,000 tokens each. There is no usage figure for the delegated testers.
- "Words not understood" counts distinct labels across the three testers of a round. It is a count of what they wrote down, not a measurement.
- The screen is a demo written for this example, not a product in use.

## Changes applied

- [`before.html`](before.html) → [`after.html`](after.html). Same simulated API in both; the wording, the layout and the moment of saving changed. There is no repository test suite for this demo.

## Run it yourself

```bash
python3 ../../skills/dummy-user/scripts/harness_server.py . --port 8765
# then open http://127.0.0.1:8765/before.html?tester=1
```
