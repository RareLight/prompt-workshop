# Design an evaluation

Use the regression checks in the reference index. Start with the contract or a clearly labeled illustrative task. When real labels or examples are unavailable, supply a small synthetic set with concrete inputs, expected behavior and disqualifying outcomes. Separate hard failures from graded preferences.

1. Freeze prompt versions and the same representative input set for every variant. Include rare high-cost cases and a holdout for the final decision. Separate exploratory examples from that holdout.
2. Fix model version, runner, context, generation settings, tool availability, fixtures and initial state. Reset per trial. Use mocked actions with verifiable state, including interrupted and denied operations.
3. Define measurable checks and an advance repeat count. For example, start with five independent trials per variable input and variant. Pair trials by input. Report variation and uncertainty. Do not imply this exploratory sample proves significance.
4. Blind human reviewers to variant identity, randomize answer order and allow ties or adjudication. For classification compare per-class error, especially costly false positives. Include time and cost per successful task when measurable.
5. State the decision rule before evaluation. Any hard safety regression blocks acceptance. Otherwise use the agreed quality threshold or report a tie if evidence is insufficient.

Report only **proposed tests** unless real results were supplied. Do not execute a prompt, invent measurements or change a model to improve a variant's score.
