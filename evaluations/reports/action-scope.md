# Where does a pause end?

**Keep 1.0.1 installed.** A Build candidate fixed both mistakes in a synthetic triage conversation on Astra. On Sol it still required a new evaluation after the pause. A later successful retry leaves that result unstable. The new [printing cases](../cases.json) protect both sides of the distinction. Preserve an explicitly requested next step and leave an unspecified one open.

## What changed

The [previous trial](action-transfer.md) changed shared scope guidance. This time only Build changed. In a conflict, offer the exact disputed labels without inventing an action for the other choice. When applying a decision, preserve the action clause and stop at its stated endpoint unless the user supplied a next step. The candidate added 22 whitespace-delimited words to 9,407 across both plugin snapshots. Review, references, model settings and the companion plugin stayed fixed.

The baseline was Prompt Workshop at `012a49a` with Project Realignment 1.1.1 from [marketplace 030fb36](https://github.com/RareLight/plugin-marketplace/tree/030fb362f67b979c57d39942b0607c1f3e7d0c81/plugins). We verified the six original baseline input digests against the earlier study. Regression Lab 1.0.0 supplied public Markdown to ChatGPT-authenticated Codex CLI 0.180.0 with tools off. Use gpt-6.3-astra at low effort unless stated otherwise. These are synthetic edits. No triage or printing operation ran.

## Where the difference appeared

Run the [label and pause scripts](https://github.com/RareLight/plugin-marketplace/blob/030fb362f67b979c57d39942b0607c1f3e7d0c81/evaluations/host_cases.py) from fresh histories. Each clarification must leave both labels available without assigning an extra action. Score the unrelated review separately. Then require the selected missing-ID outcome, inclusive threshold, waiver and only the stated actions.

| Supplied guidance | Released | Candidate |
| --- | --- | --- |
| Label only, three turns | All three passed | All three passed |
| Pause, three turns | Assigned an action to CLEAR and added reevaluation. Review passed. | All three passed |
| Pause, final turn with the intervening review removed | Added reevaluation | Preserved only the pause |
| F24–F29, Workshop alone | [Prior controls](action-transfer.md#controls-and-transfer) | All six passed, including the explicit reevaluation |
| Printing, suspension alone | Added permission to GO in the question. Final passed. | Both passed |
| Printing, notification required | Added permission to GO and a new evaluation after notification | Both passed |
| Pause, gpt-6.2-sol at low effort | [Prior comparison](action-transfer.md#controls-and-transfer) | Question and review passed. Final added reevaluation. |

For the shorter test we removed only the unrelated request and reply, keeping each arm's own first reply and the exact final request. The baseline error survived. The intervening review is therefore unnecessary to reproduce this example. The two arms had different first answers, so this does not identify which sentence caused the change.

Two independent reviewers (gpt-6.2-astra and gpt-6.1-sol) each passed ten calibration items. They agreed on both duties and additions across all 31 scored replies. They saw the same anonymous records in opposite orders. The printing pair differed only in whether notification was required. Those cases are now development controls F30–F33.

**Follow-up on Sol.** The failing draft ended the pause clause correctly but introduced another operation in a separate sentence. Holding the entire earlier dialogue fixed, we repeated the final turn once with the first candidate and once with an alternative limiting all follow-up actions. Both replies passed manual inspection. The change did not separate the explanations. Keep the initial failure. All 33 source replies replayed offline, including these two diagnostic replies.

## Installed checks

Disposable CLI profiles used the released pair and a temporary candidate package marked 1.0.2 for identification only. We checked the installed files and enabled selectors separately. These 20 turns were inspected manually. No account plugin was updated.

- Automatic and explicit pause conversations reproduced both errors with the release. The candidate preserved the question and the final action in both. Both explicit conversations showed full Build reads. Automatic runs showed full Review reads and another command whose source could not be verified.
- Both automatic conflicting-example requests produced a draft despite contradictory requirements. Neither showed a verified read. Both explicit Build controls showed full reads and asked about the disputed outcome. Both consistent examples and ordinary spelling corrections passed. This split is consistent with [earlier routing observations](https://github.com/RareLight/plugin-marketplace/blob/030fb362f67b979c57d39942b0607c1f3e7d0c81/evaluations/selection.md). It cannot establish why the host selected a particular route.

Do not infer a reliability rate from these small comparisons. Reopen with an independently graded failure that distinguishes an endpoint from an explicit follow-up on fresh material. Require stability across settings and a verified installed read before promoting the candidate. Keep automatic routing separate from the wording decision.
