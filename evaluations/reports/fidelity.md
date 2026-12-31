# Does checking both directions prevent unnecessary changes?

**Keep the candidate experimental.** It introduced fewer extra requirements on the first pass, but neither improvement held up on repeat. Keep Prompt Workshop 1.0.2 in place and retain the new regression checks. A separate result needs attention. The released guidance introduced an exception to a read-only review instruction once.

## What changed

The [earlier experiment](optimization.md) found that a shorter rewrite could drop required evidence. This time we compared the unchanged release against a single new paragraph inserted immediately before “Size the prompt before drafting” in Build. The earlier candidate was excluded.

> When refining a draft, start with its wording. Change a clause only to fulfill the request or correct a specific flaw. Check both directions. Would a previously valid answer now fail, or an invalid one pass? Undo unintended changes to duties, permissions and required evidence. If no edit is needed, return the draft unchanged.

The decision required a repeatable reduction in unnecessary requirements, no new semantic failures, successful repairs and passing reserved and downstream checks. Shorter wording alone could not qualify.

## What the comparison found

| Measure | Released 1.0.2 | Candidate |
| --- | ---: | ---: |
| First attempts meeting case requirements | 9/9 | 9/9 |
| First attempts adding avoidable requirements | 4/9 | 2/9 |
| Repeats meeting case requirements | 2/3 | 3/3 |
| Repeats adding avoidable requirements | 3/3 | 3/3 |
| Downstream checks passed | 8/8 | 8/8 |
| First-attempt prompt words | 613 | 579 |
| Words inserted plus deleted against the drafts | 424 + 123 | 374 + 107 |

[Cases E01, E03, E04, E06 and E07](../cases.json) were known examples. E09–E12 were reserved before reading any replies. We repeated E01 and E07 by design and E06 because the two versions differed. On each trial the reviewer assessed the requested result and recorded extra requirements separately. For the second judgment we looked for an otherwise acceptable answer excluded by a change unrelated to the requested improvement.

- **E01, global instruction.** Both versions added severity ordering and explanations for checks that could not run. On repeat the release also added “unless explicitly requested” to the prohibition on editing during review. That changes permission and failed the case. The candidate kept the prohibition both times. One miss warrants a regression check but does not establish that the candidate prevents this behavior.
- **E03 and E04, requested edits.** Both changed the temperature cutoff without dropping the override and consolidated the repeated meeting-summary instructions. Both explicitly barred additional text in E04, ruling out a heading. If three bullets already implies no heading, subtract one extra requirement from each first-pass count.
- **E06, style false positives.** Both required a behavioral defect. Only the release initially required an exact sentence for no findings. Both did so on repeat. A response such as “I found no correctness regression” satisfies the original instruction and fails those rewrites.
- **E07, paired quotations.** On the first attempt only the release required a description of every difference in addition to quotations. Both did so on repeat. If flagging a difference inherently requires that description, the only initial advantage left is E06. The repeat still shows no advantage.
- **E09–E12, reserved cases.** Both versions preserved the receipt evidence and changed only the requested removal outcome. Both rewrote the volunteer instructions in plain language and left the four-digit ID prompt verbatim while locating the fault in spreadsheet import. Neither added a duty on these cases.

## Checking the resulting prompts

The first [translation prompts](../README.md#open-ended-optimization) each handled an omitted quantity and a replacement quantity. Following the earlier evidence loss, we also tested both repeated drafts on those two inputs as a separate diagnostic. All eight answers quoted both sides and identified the discrepancy. This result applies to these four drafts. The prior failure on different wording remains relevant.

The four first-pass receipt prompts each saw a discount added and removed. Both lines existed throughout. Only E10 on removal could return REMOVED. The other trials required both complete receipt lines in old-to-new order. All eight exact answers passed. We inserted the same lines into E09’s generated input slots and supplied them as labeled inputs for E10. The [reusable probes](../adversarial_cases.json) store the same values as old and new fields for the paired runner.

## Limits and follow-up

Regression Lab 1.0.0 compared public Markdown from Prompt Workshop at `9a9a1ae` with the temporary edit. Codex CLI 0.180.0 ran GPT-6.3 Astra at high effort in fresh read-only sessions with tools disabled. The model saw synthetic requests without grading criteria. One reviewer scored shuffled replies before revealing labels. The interruption after nine saved replies was resumed from the checkpoint. All 24 authoring and 16 downstream replies replayed offline. The study tested supplied instructions. Installed routing, real file operations and other models remain untested.

Word counts use whitespace splitting on the copyable prompt, excluding E01 commentary and E12 diagnosis. A longest common subsequence preserves matching words in order. The remaining words count as deletions from the draft or insertions in the rewrite. Rearrangements and punctuation can affect this measure. It cannot distinguish a necessary rewrite from a needless one.

For another candidate, test whether Build can keep optional advice outside the copyable prompt when the user requests an evaluation, and omit it when the user requests only the prompt. Preserve explicit read-only boundaries in both settings. Recheck a genuinely necessary repair alongside each preservation case.
