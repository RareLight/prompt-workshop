# Prompt Workshop implementation checklist

The draft register separates the [rejected clarification edit](DECISIONS.md#which-change-failed) from the [accepted threshold example removal](DECISIONS.md#shortening-boundary-examples-while-preserving-exceptions).

**Pilot complete.** The original pilot retained the 1.0.1 clarification rule. The [later Build comparison](evaluations/reports/v1.0.2.md) supports the narrower 1.0.2 change. The [comparison report](evaluations/reports/clarification-pilot.md) records the [protocol](https://github.com/RareLight/regression-lab/blob/4d29be146399fbf60a21b73fa0225eb28a72ce35/EXPERIMENTS.md), two disposable variants, first attempts, repeats, held-out decisions and installed observations.

## 1. Define the comparison

- [x] Start with the [1.0.1 comparison](evaluations/reports/v1.0.1.md). Identify a specific instruction, the failure it should prevent, the benefit of shortening it and what would rule out removal. Treat previous examples as known controls.
- [x] Record the unchanged package, a disposable copy with only that instruction removed and, if warranted, a shorter replacement. Fix the companion plugin, model settings, cases, scoring and trial limit. Reserve an unseen example before tuning.
- [x] Pair a boundary change with its reverse, an exception that must survive and an unrelated edit. Include an ambiguous request that needs clarification, a findings-only review and a private annotation that must stay out of the answer.

## 2. Check the tests before judging the prompts

- [x] Run [offline calibration](evaluations/README.md#compare-the-methods). Challenge the checker with a fluent but wrong cutoff, a lost exception and a valid paraphrase. Require exact text only when the request fixes the wording.
- [x] Define the semantic rubric before reading replies. Check compliance with the requested output, preservation of unrelated constraints and whether the edited prompt produces the intended result. Track privacy failures separately from style differences.
- [x] For downstream trials, keep the original copyable prompt and its result linked. Use approved synthetic inputs. Exclude commentary, clarification questions and findings from execution. Keep the review key and private replies outside the trial.

## 3. Run and refine

- [x] Use [Regression Lab](evaluations/README.md#regression-lab) for matched comparisons and the [paired trials](evaluations/README.md#paired-adversarial-trials) for specialized follow-ups. Keep histories isolated. Score prose blind and resolve material disagreements separately from automatic grades.
- [x] Preserve first results and repeat material splits within the declared budget. Determine whether a miss arose in authoring, downstream execution, the fixture, the grader or host selection. Recheck both versions after correcting a faulty test.
- [x] Refine one cause at a time. Favor the shorter version on a tie only when checks can detect relevant failures and required safeguards survive. Freeze the choice and test on unseen cases. Replace examples used during tuning.
- [x] Verify Build and Review separately in an installed profile, including explicit and automatic requests. Coordinate with the marketplace for the combined handoff. Require observed reads before crediting an instruction for a result.

## 4. Retain useful evidence

- [x] Promote a reproduced failure and its nearby valid control into the appropriate [suite](evaluations/suite.json) or semantic review set. Verify that the faulty version fails and the valid version passes. Keep subjective cases out of exact-answer grading.
- [x] Run the [package and evaluation checks](evaluations/README.md#check-the-package). Record snapshots, instruction size, first results, repeats, remaining limitations and the decision in a sanitized report. Distinguish a size reduction from an accuracy gain.
- [x] Report repeated manual steps and evidence of their cost to Regression Lab. Follow the [contributor guide](CONTRIBUTING.md) for any release. A decision to retain the current package also closes the pilot.

The [clarification controls](evaluations/README.md#clarification-and-failure-diagnosis) retain the equivalent-choice failure and an adjacent consistent request. The [marketplace follow-up](DECISIONS.md#clarifying-contradictory-rules-and-examples) found no command on the failed turn. Its cause remains unresolved. No change to the shared runner or installed package was needed.

## Stage 25 — Preserve conditions and actions

- [x] Retain F24–F29 and the [downstream checks](evaluations/adversarial_cases.json). Exercise only settled inputs and keep actions in text review.
- [x] Compare the shared wording change on the combined handoff, reduced prompts and fresh parcel controls. [Keep 1.0.1](evaluations/reports/meaning.md) and carry the disputed interpretation into independent review.

## Stage 30 — Action transfer

- [x] Compare the released pair and two synchronized in-memory changes. Separate the question, intervening review and revised prompt. Verify the long pause case on another model.
- [x] Check F24–F29, paired waiver probes and a fresh reversal. [Retain 1.0.1](evaluations/reports/action-transfer.md). Neither candidate passed the screen for installation.

## Build follow-up — preserve action boundaries

- [x] Reproduce the released pause failure. Compare the same history with and without an intervening review.
- [x] Test a Build-only candidate against label, pause and explicit follow-up controls. Add F30–F33 and match each blinded question to its own final answer.
- [x] Check two settings and isolated CLI installations. [Hold the candidate](evaluations/reports/action-scope.md) because the extra operation returned on Sol.
- [x] Verify the endpoint and explicit follow-up on F34–F37. Check automatic selection and explicit Build access separately. Retain the [installed results and earlier limits](evaluations/reports/v1.0.2.md).
