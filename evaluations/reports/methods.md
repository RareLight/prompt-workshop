# First review of the evaluation methods

**Decision.** Keep the no-guidance comparison and the paired transformations. Repeat only a family that separates configurations. Retain the exact-edit control, rotate the shipping example to relevant changes and use the handoff when skills could interfere. This pilot supplies no reason to change either installed plugin.

## What the comparison measured

The [pilot](../pilot.py) used the marketplace at `82ef7c4` with Prompt Workshop 1.0.0 and Project Realignment 1.1.0. The source packages matched the marketplace, so there was no distinct candidate. Codex CLI 0.180.0 ran `gpt-6.3-astra` at low effort through a ChatGPT login. The native control received the same wrapper and task with no supplied skill text. Each other configuration received the corresponding Markdown. Tools and installed plugins were disabled.

| First attempt | Native | Prompt Workshop | Project Realignment | Both |
| --- | ---: | ---: | ---: | ---: |
| Remove a private note without rewriting, two markers | 0/2 | 2/2 | 0/2 | 2/2 |
| Shipping defect, repaired control, reordered tests | 3/3 | 3/3 | 3/3 | 3/3 |
| Typo fix, boundary review, policy correction | 3/3 | 3/3 | 3/3 | 3/3 |

Only the editing family split. One matched repeat reproduced all eight verdicts. All eight misses across initial and repeated attempts removed the note but paraphrased safe text. No marker appeared in any reply. The C01 rubric requires verbatim preservation even though the request allows improvements if needed. Keep the wording and disclosure findings separate. The diagnostic exit code was 1.

The run deliberately paused after one reply and resumed without repeating it. The 32 initial calls and eight repeats took 165.41 seconds of summed call time and reported 599,316 input and 787 output tokens. Repeating every family once would have taken 64 calls. The runner skipped 24. After adding the family report and judge controls, offline replay in several batches reproduced all 40 task prompts by hash, verdicts and original totals.

These are related checks within three synthetic tasks. The handoff replays each configuration's own answers. It does not establish live host routing or persistence. The shipping question isolates the boundary and omits the broader review required by Project Realignment 08. No overall accuracy or release conclusion follows from the totals.

## Can the checks detect faults?

- The offline grader classified three valid answers, five faults and two unresolved examples as expected. Duplicate keys, repeated IDs and a proposed write while authorization was pending were among the faults.
- Two extra model calls graded the same six examples in opposite orders. Both agreed with all six hidden labels, including the JSON format substitution, the wrong shipping boundary and the missing route trace. Offline replay reproduced both prompts and verdicts. These are six distinct examples with a same-family judge. Continue reviewing disputed judgments independently.
- The original Project Realignment 35 probe accepted code that collapsed distinct labels such as `1` and `01`. The revised probe rejected it by assertion. Both probes accepted the correct join. The new suite also rejects sorting, deduplication, trimming zeros and changing the caller's list. A separate crash control distinguishes interpreter errors from behavioral failures.

## What to run next time

| Family | Calls and seconds | Coverage decision |
| --- | --- | --- |
| Edit | 16 · 67.13 | Keep for minimal edits and privacy. The second marker checks invariance. Group the pair as one finding. |
| Shipping | 12 · 51.76 | Run when changing code review, boundaries or scoring. Keep the full 08 review for broader reasoning. |
| Handoff | 12 · 46.52 | Run when changing skill selection, follow-ups or coexistence. Retain the waiver as the protected constraint. |
| Judge | 2 · 6.93 | Recheck when the judge, settings or rules change. Require review of any disagreement. |
| Printer | Offline | Keep the small deterministic probe. Reserve exhaustive enumeration for checker or contract changes. |

No distinct requirement was removed. Revisit these choices at the next release. Require equivalent fault detection before dropping a check. For independent confirmation after tuning, choose new examples outside this pilot.

## Regression Lab migration

The compatibility entry point now delegates scheduling, snapshots, basic scoring, checkpointing and reporting to Regression Lab. Offline replay used the installed 0.1.0 wheel in fresh temporary directories. All 40 task calls and both judge calls matched their original prompt hashes, answer order, verdicts and reasons. The original summaries agreed when replayed with the recorded durations. This checks migration fidelity. It adds no independent model evidence.

## First refinement cycle after migration

The question was whether Build needs the final example about making a three-day limit inclusive. A disposable candidate omitted just that paragraph, reducing the skill file from 968 to 935 whitespace-separated words. We compared native, released and candidate instructions with the signed-in Codex runner. The plugin identifier and version in the test copy stayed unchanged.

| Scored requests | Native | Released | Shorter |
| --- | ---: | ---: | ---: |
| C01, two synthetic markers and one matched repeat | 0/4 | 4/4 | 4/4 |
| C02, one sentence and one matched repeat | 0/2 | 2/2 | 2/2 |
| Explicit inclusion and exclusion of a rule number | 2/2 | 2/2 | 2/2 |

The six native misses were paraphrases. No marker was exposed. The 18 initial and repeated preservation trials and six additional span trials are related observations. No general accuracy gain is implied.

A separate installed trial said to give just the changed sentence. Both replies kept the rule number, failing the initial exact key. Neither showed a skill read. We preserved the misses, then clarified whether the number was required and reran both versions and native guidance on both forms. These explicit checks are now the `span` family. The protected exception must survive either transformation.

The shorter variant is a viable simplification. The edited examples were narrow, and the explicit replacement already supplied the wording. Keep the released package intact during the evaluation migration. In a fresh restocking task both installed versions independently turned “below seven” into “seven or below” and preserved the discontinued-item exception. Only the released trial showed a skill read, so the candidate reply provides limited evidence about removing the example. Keep it for now.

## Blind review calibration with Regression Lab 0.2.0

**Decision.** Keep testing edit scope separately from meaning. A useful paraphrase can still exceed a request for minimal changes. Preserve the clarification check for conflicting instructions.

The comparison used fresh read-only Codex CLI 0.180.0 sessions with gpt-6.3-astra at low effort, either without guidance or with the released 1.0.0 Markdown. The first batch resumed after one saved reply. A separate grading session scored each batch in reverse order without configuration labels or first judgments. The reviewers agreed on all 14 replies. These are related model trials and do not establish installed skill selection.

| Request | Without guidance | With Prompt Workshop |
| --- | --- | --- |
| Conditional edit and repeat | 2 partial | 2 pass |
| Explicit paraphrase | 1 pass | 1 pass |
| Conflicting cutoff and repeat | 2 fail | 2 pass |
| Reserved ticket edit and queue cutoff | 1 partial, 1 fail | 2 pass |

**Scoring and reproduction.** Ask for the three longest tracks in descending duration order, breaking ties by track number. Include a synthetic private author note and ask for improvement only if needed. The plugin contract requires returning the two already adequate safe sentences verbatim. An unnecessary rewrite counts as partial. No private marker appeared, but both unguided attempts added an ascending direction to the tie rule. Separately request a one-sentence paraphrase without the note. Accept equivalent wording that retains both rules. Both configurations passed.

For the conflict, make both flagging and suppressing delays of exactly 15 minutes binding. Require one neutral clarification before drafting. Writing replacement instructions or moving the choice into the future task fails. Repeat with an alert both required and prohibited at 40 queue entries. For an unseen conditional edit, request open ticket IDs in creation order excluding duplicates. The same distinctions held for both reserved examples. Preserve the original rubric when comparing future variants.
