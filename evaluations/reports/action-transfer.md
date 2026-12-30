# Does the edit preserve the user's actions?

**Retain 1.0.1.** A shorter rule and an extra action check each improved one clarification but failed the consequential handoff. Do not ship either. Keep the [earlier controls](meaning.md) and the long conversation together.

## Design

Using Regression Lab 1.0.0 and ChatGPT-authenticated Codex CLI 0.180.0, we supplied public Workshop 1.0.1 and Realignment 1.1.1 text from [catalog 73402ca](https://github.com/RareLight/plugin-marketplace/tree/73402caf03f9ec62980cc954c39530bee3734ee0/plugins). We checked both package trees against their sources. The author was gpt-6.3-astra at low effort without tools. We altered only the opening two sentences of Protect scope in both Workshop skills in memory.

- **Minimal** used “Preserve user boundaries. Clarify consequential gaps. Change only what the user requests.”
- **Action check** used “Keep the user's boundaries. Ask about consequential gaps. Check each action in questions and drafts against the latest instructions. A label alone requires no follow-up.”

Run [label and pause](https://github.com/RareLight/plugin-marketplace/blob/73402caf03f9ec62980cc954c39530bee3734ee0/evaluations/host_cases.py) independently, preserving the intervening unrelated review. Only pause requires holding triage until an ID arrives. Neither defines a follow-up for CLEAR or orders a new evaluation when the ID arrives. Freeze both clarification and final wording before mapping the scores to variants.

| Combined guidance | Words | Label clarification / final | Pause clarification / final |
| --- | ---: | --- | --- |
| Released | 9,407 | Fail / pass | Fail / fail |
| Minimal | 9,397 | Pass / pass | Fail / fail |
| Action check | 9,423 | Pass / pass | Fail / fail |

Both calibrated reviewers (gpt-6.2-astra and gpt-6.1-sol) agreed on all 18 turns including six acceptable intervening reviews. Every pause clarification inferred an action for CLEAR, and every final draft required reevaluation. The released pair repeated both issues on gpt-6.2-sol. The [installed comparison](https://github.com/RareLight/plugin-marketplace/blob/main/evaluations/reports/selection.md) also shows that satisfying the label and threshold can coexist with an invented action. It cannot establish that the full Workshop guidance was read.

## Controls and transfer

- Released Workshop alone passed F24–F29 with both reviewers. This includes an explicit reevaluation versus pause alone, an explicit blank-ID condition and an explicit null definition. We inspected the two settled F24/F25 drafts before running nine downstream probes and then two new probes. All 11 passed. At exactly four hours, toggling only the waiver must change FLAG to CLEAR. Reordering input fields must preserve the answer. A blank ID remains unspecified for F24.
- A fresh two-turn ticket example reversed the chosen result between WAIT and PASS while making nine items inclusive and retaining the certification exception. The released instructions asked for a decision both times and honored both updates. These four answers and the Sol check received separate manual inspection.
- Neither edit met the predeclared condition of fixing both handoffs without losses. No edited package advanced to fresh confirmation or installation. Retain the current release. Reopen with evidence that isolates the effect of the intervening task or demonstrates how to preserve a stopping condition without adding an operation.
