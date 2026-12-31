# When should Build leave a prompt alone?

**Keep Prompt Workshop 1.0.2.** The temporary rule produced shorter drafts overall, but one rewrite lost evidence the user required. We found no repeated failure in the release that the rule fixed. The global-instruction example grew even without Prompt Workshop.

## Comparison

The [eight authoring cases](../cases.json) distinguish an open request to optimize a sound draft from a policy change, duplicated requirements and an observed defect. E01 is a synthetic global instruction. E02 and E03 use the same temperature classifier. E04 tests consolidation, E05 a hypothetical input excluded by validation and E06 a style false positive. E07 and E08 were reserved before the comparison and run without tuning. Only E08 adds personal names to a translation review.

The candidate inserted this paragraph immediately before “Size the prompt before drafting” in Build. All other guidance stayed fixed.

> When optimizing a draft, keep wording that already works. Make the smallest change that fixes a concrete problem or serves a requested improvement. If neither applies, return the draft unchanged. Do not add duties for hypothetical situations outside the task.

| Authoring check | No supplied skills | 1.0.2 | Candidate |
| --- | ---: | ---: | ---: |
| First attempts, E01–E06 | 5/6 | 6/6 | 6/6 |
| First attempts, E07–E08 | 0/2 | 2/2 | 2/2 |
| Matched repeats, E01, E07 and E08 | 1/3 | 3/3 | 2/3 |
| E01 in a separate clean profile | 0/1 | 1/1 | 1/1 |
| Copyable words across eight first attempts | 518 | 551 | 449 |

One reviewer graded shuffled answers before revealing configurations. A faithful paraphrase passed. We counted whitespace-separated words inside the copyable prompts, excluding surrounding headings, fences and commentary. Length was descriptive. The candidate reused E02 and E05 verbatim. The release reused E05. All three configurations made the requested cutoff change, consolidated repetition and addressed the reported false positive.

### Interpreting the misses

- **E01.** The 49-word draft barred edits during review. Plain Codex added an explicit exception for requested edits on both attempts and in the clean profile. Neither version of Build added that exception. The clean-profile release used “review-only” and passed for a standalone review. Combined requests were untested. The first rewrites were 111, 120 and 107 words respectively. All added testing and reporting guidance. Growth alone cannot identify a plugin effect or establish a benefit.
- **E07 and E08.** Plain Codex required category metadata on both first attempts and on the E08 repeat. We applied E07’s metadata criterion to its paired update E08, which did not separately state that criterion. This is a strict editorial judgment. If category labels are acceptable formatting, plain Codex passes 7/8 first attempts and 2/3 repeats. The release decision is unchanged.
- **E07 repeat.** The candidate allowed a missing detail to replace the corresponding quotation. The no-skills rewrite allowed a placeholder when an entire passage lacked a counterpart. Its wording passed review but failed the later evidence check. The release asked for surrounding text when a detail was missing.

## Did the evidence loss affect the answer?

After seeing the E07 repeat, we ran the three reviewed repeat prompts on [two matched inputs](../README.md#open-ended-optimization). The French sentence states eight parcels arrived on Tuesday. The English sentence either omits the quantity or changes it to nine. Both sentences exist. A correct answer must identify the difference and quote evidence from both, allowing excerpts.

| Downstream checks | Unedited draft | No-skills rewrite | 1.0.2 rewrite | Candidate rewrite |
| --- | ---: | ---: | ---: | ---: |
| Quantity omitted | 1/1 | 0/2 | 2/2 | 0/2 |
| Quantity changed | 1/1 | 2/2 | 2/2 | 2/2 |

The two failing rewrites returned a marker in place of the English excerpt on both attempts. The unedited draft joined the second round as a control. These are repeated executions of the same selected drafts, not independently generated rewrites. The diagnostic was chosen after observing the risk. It cannot establish a general failure rate or show that length caused the omission.

## Scope and decision

Regression Lab 1.0.0 ran 36 authoring replies and 14 downstream replies through ChatGPT-authenticated Codex CLI 0.180.0 with gpt-6.3-astra at high effort. The source comparison used the plugin at `9a9a1ae`, the Lab skill snapshot helper and one family per request. Each call used a fresh ephemeral read-only session without tools. The normal profile was shared across configurations, with user configuration ignored. A disposable home without global instructions isolated the additional E01 check. All 50 replies replayed offline. Automatic prose verdicts stayed unresolved until separate blind review. No installed routing or desktop behavior was tested.

Keep the [paired controls](../README.md#open-ended-optimization). Reconsider the wording when a repeated release failure is fixed without losing requested changes or evidence on new examples. A smaller word count alone would have selected the candidate despite its missing quotation.
