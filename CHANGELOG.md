# Prompt Workshop release history

## 1.0.4

- General evaluations lead with a copyable prompt and brief findings. Explicit Review, findings only and standalone checks preserve the draft.
- Build keeps personalization fields separate, checks each final length and leaves unconfirmed preferences and permissions out of follow-up edits.
- Added [paired comparisons and installed routing checks](evaluations/reports/feedback.md).

## 1.0.3

- Build and Review distinguish a fresh evaluation from an in-chat assessment. They separate intentional project context from unrelated inherited instructions.
- Live maintainer checks require a runner with fresh profiles. See the [setup and verification notes](evaluations/README.md#fresh-evaluation-context).

## 1.0.2

- Build asks which conflicting label applies without assigning an extra action to either choice.
- Prompt revisions preserve the endpoint of a pause and retain explicitly requested follow-up steps. See the [paired comparison and installed checks](evaluations/reports/v1.0.2.md).

## 1.0.1

- Shortened Build by removing a redundant threshold example. The editing rules and worked example in Refine still protect exact boundaries and exceptions.
- Added reciprocal threshold edits to the regression suite. See the [comparison and installed checks](evaluations/reports/v1.0.1.md).

## 1.0.0

- Build derives reusable prompts from contrasting examples and preserves exceptions and permissions when shortening a draft.
- Build checks which decisions change in a revision and asks which outcome to preserve when binding requirements conflict.
- Build keeps inventory checks internal unless the requested output needs them. Gemma extraction prompts default to labeled lines for human readers and preserve requested structured formats.
- Review tests plausible counterexamples and traces reported failures through the input, raw answer and final result.
- Review asks about missing evidence while preserving settled decisions and requests for no questions.
- Added an isolated Codex installation and skill discovery check.
- Added synthetic authoring cases, paired trials and offline checks for downstream answers. The installed plugin still contains only the two skills, manifest and artwork.

## 0.9.2

- Added RareLight as the publisher and linked the project website and privacy notice in the plugin details.

## 0.9.1

- Published the Build and Review skills, portable manifest, artwork and regression tests.
- Moved the unchanged installable package to `plugin/`. Edit it directly and run checks or export a ZIP from `evaluations/`.
