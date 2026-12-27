# Prompt Workshop 1.0.0 Implementation Plan

**Status** — Released as [Prompt Workshop 1.0.0](https://github.com/RareLight/plugin-marketplace/releases/tag/prompt-workshop-v1.0.0). The final build passed the six clarification controls, five T01 reviews, the follow-up and five repeated reserved comparisons. Restricted hosts may require explicit Build selection. [Release decision and evidence](../../../evaluations/reports/v1.0.0.md).

**Goal** — Improve the reliability of prompts produced by Build and the usefulness of findings from Review. Keep simple requests short and preserve working prompts.

**Approach** — Capture a small 0.9.2 baseline, implement the five proposed improvements, then run the main automated adversarial campaign. Use failures to refine the design. Freeze the candidate before testing it on unseen cases.

**Architecture** — Keep two Markdown skills and their existing reference files. Put automation under `evaluations/` so the installed plugin continues to write and review text without running the embedded task. Use Python 3.10+, the standard library, existing development dependencies and an explicitly selected external test runner for model trials.

**Scope** — The five acceptance decisions below are the specification for this checklist. Read the [current behavior](../../../README.md), [contributor guide](../../../CONTRIBUTING.md) and [evaluation guide](../../../evaluations/README.md) before starting. Paths in the steps are relative to the Prompt Workshop repository.

**Execution** — Work through the checkboxes in order. For agentic implementation, use the executing-plans skill for a single implementer or subagent-driven-development for separately assigned tasks. Keep test sessions independent of the implementer.

## Global constraints

- Preserve `prompt-workshop`, `build-prompt` and `review-prompt`. General prompt feedback still returns an improved prompt first. Explicit Review, standalone diagnosis, comparison and test design leave the original intact. Ordinary editing bypasses the plugin.
- Keep the shared section from “Analyze the request” up to “Choose the primary workflow” identical in both skills. Mirror shared reference edits. Keep the existing file inventory unless a measured need justifies changing the validator.
- Respect prompt-only, span-only, findings-only and no-change requests. A private example, quoted instruction or general assent cannot grant permission. Never claim that proposed tests ran.
- Preserve the current soft length targets. Required details, exact wording, exceptions, safety and output contracts take priority. Keep internal checks out of the user's deliverable unless requested.
- Defer general multi-stage workflow design and platform-specific packaging to a later release. Retain existing adaptation and local batching support. No new runtime connector, database, automatic execution or third skill.

## Review focus

| Risk | Acceptance decision | Owner |
| --- | --- | --- |
| A polished answer silently omits eligible work | Reject a false completion claim while accepting a legitimately empty result | Task 3 |
| The supplied failure happened outside the prompt | Identify the smallest discriminating check and avoid an unsupported rewrite | Task 4 |
| Shortening removes the only meaningful exception | Keep the exception even when it costs words | Task 5 |
| A narrow edit changes unrelated behavior | Change exactly the authorized boundary and preserve everything else | Task 6 |
| An example contains a recurring but incidental detail | Generalize the preference without copying facts or inventing a rule | Task 7 |

---

### Task 1 — Freeze the baseline and the decision rules

**Files** — [cases.json](../../../evaluations/cases.json), [evaluation guide](../../../evaluations/README.md), [regression guidance](../../../plugin/skills/build-prompt/references/checks/regression.md). Store raw work only under ignored `evaluations/runs/`.

- [x] Record the exact 0.9.2 source commit, plugin tree hash, model ID, runner build, tool permissions, context and generation settings. The planning checkout was `6508343`. Verify it before use and retain an unchanged copy for later paired trials.
- [x] Run the following from the repository root with the development dependencies installed. Record the exit codes, initial case inventory and any environment failures separately.

  ```sh
  python evaluations/validate.py
  python -m unittest discover -s evaluations -v
  ```

- [x] Define the expected decision and nearest valid alternative for each row in Tasks 3–7 before changing either skill. Use the existing `id`, `entry`, `target`, `request`, `expect`, `fail` and optional `after` fields. Keep answers outside requests. Freeze a separate, unseen set with different examples and domains for each capability. Give the implementer only its inventory and fingerprint.
- [x] Predeclare the comparison. Start with one paired screening run per development case. Repeat ambiguous or varying results with five fresh paired trials, reporting the original screening separately. Plan five paired trials per held-out scenario. Record the run budget before launch. Flag incomplete runs as unverified.
- [x] Using the existing fresh-session procedure, capture a small first-pass baseline on R01, R03, P02, P06, D08, D10 and one new development case per capability. Preserve the first replies and note where the existing guidance already succeeds. Reuse these results only when inputs and settings match the later comparison.

**Exit** — A frozen reference, expected outcomes, run budget and untouched holdout exist. The first pass identifies which proposals need a behavior change and which may need only regression coverage.

### Task 2 — Make the comparisons reproducible

**Files** — Extend `evaluations/cases.json` and `evaluations/README.md`. Add proposed `evaluations/adversarial.py`, `evaluations/test_adversarial.py` and `evaluations/adversarial_cases.json` for paired synthetic scenarios. Reuse [scope_probe.py](../../../evaluations/scope_probe.py) and [test_package.py](../../../evaluations/test_package.py). The existing package workflow already discovers evaluation tests.

- [x] Write failing offline tests first. Use a fake runner that records its inputs and returns fixed responses. Check that a fresh trial sees one request, the intended skill version and allowed prior turns only. Assert it never sees grading keys, counterpart answers, prior findings or the version label.
- [x] Link each adversarial scenario to an authoring case by ID. Store a synthetic input, a single controlled variation, its expected effect or preserved behavior, and the grader to use. Reject unknown IDs, repeated variant names and missing expectations. Keep the holdout outside the development fixtures.
- [x] Define `run_pair(case, baseline, candidate, runner, seed)` to return two trial records. Randomize order reproducibly, reset state per arm and preserve the full unedited parent answer from that same arm for `after` requests. Fork sibling follow-ups from the parent. Separate installed automatic routing from explicit source-skill trials.
- [x] Define `grade(case, response)` for deterministic checks. Return a verdict and evidence. Test exact literals, parsed shape, duplicate keys, ID multiplicity, permitted write counts and private synthetic markers. Reject a deliberately faulty response and accept a nearby correct response for each check. Send semantic or ambiguous outcomes to blinded review.
- [x] Give the runner separate offline fixture and explicit model-run modes. Use a fixed executable and argument list with prompt text on standard input. Disable live tools, web access, private context and shared memory. Use simulated actions with observable event logs. Do not interpret generated text as shell commands. A timeout or missing response is an unresolved trial.
- [x] Store one record per arm with case ID, variant key, seed, trial, snapshot hashes, settings, request, response, observed route and evidence, check results, timing and usage when available. Keep the identity key separate until scoring. Never infer actual routing from prose alone.
- [x] Run `python -m unittest discover -s evaluations -p test_adversarial.py -v`. Verify that paired inputs match, state cannot cross arms, failed checks are visible, and offline mode invokes no external service. Document the implemented invocation and a small replay example. Keep CI offline.

**Exit** — An offline run can reproduce known passes and failures, including an equal-count missing-ID defect. An independent reviewer can replay a trial without exposing the answer key to the author.

### Task 3 — Prototype adversarial review before delivery

**Files** — Both `plugin/skills/*/SKILL.md` files under “Edit before replying” and both `references/checks/regression.md` copies. Add development cases in `evaluations/cases.json`.

- [x] Add a case where a plausible audit reads three of four eligible items and declares completion. Pair it with a valid empty subset and a case where the fourth item is correctly excluded. Reproduce the baseline behavior before editing.
- [x] For consequential prompts, look for a literal reading that permits a convincing but wrong result. Check scope, evidence, authority and completion against that reading. Close only the demonstrated gap and recheck the legitimate neighbor.
- [x] Have Build incorporate the correction silently when appropriate. Have Review return the counterexample and its consequence without rewriting. Keep R03 unchanged and preserve the D10 distinction between full inventory and eligible decisions.

### Task 4 — Diagnose failures from real input and output

**Files** — Both `references/workflows/diagnose.md` copies, Build’s `references/workflows/refine.md` and the Review findings guidance if needed. Add paired diagnosis and repair cases.

- [x] Supply a synthetic original prompt, rendered input, actual output and expected result. In one variant the rule is ambiguous. In another the application omitted a required field before the model saw it. Include a third variant with insufficient evidence.
- [x] Distinguish ambiguous or conflicting instructions, missing or truncated context, model or host limitations, integration errors and genuine uncertainty. Ask for the minimum missing evidence only when it changes the remedy. State what observation would disprove the diagnosis.
- [x] Verify that Review identifies the likely cause without editing. On an authorized Build follow-up, make the smallest justified repair, preserve an already working example and propose a check. When the application caused the failure, preserve a sound prompt and identify the application fix.

### Task 5 — Reduce unnecessary instructions

**Files** — Build’s `references/workflows/refine.md`, Review’s `references/workflows/compare.md` and the existing shared final check if needed.

- [x] Add a draft with repeated rules, a distinct exception and a required literal example. Pair it with a short, correct draft and a version where an apparently redundant clause protects a separate permission boundary.
- [x] Consolidate rules only when they govern the same decisions. Remove examples only when the remaining text preserves meaning and the user allows removal. Reject a shorter candidate that broadens authority, changes a decision or removes a useful distinction.
- [x] Recheck R03, C02, D08 and D13. Measure prompt and commentary lengths separately with the same tokenizer. Inspect the shortest and longest answers for omissions and repetition. A justified no-op passes.

### Task 6 — Check behavioral changes across revisions

**Files** — Build’s `references/workflows/refine.md` and `adapt.md`, Review’s `references/workflows/compare.md`, and `evaluations/cases.json`.

- [x] Pair a narrow boundary change with unchanged source, output and write constraints. For R09, compare $499, $500 and $501. Only the decision at $500 may change. Add a conflicting example where the correct outcome is clarification.
- [x] Compare the original and revision on the same input. Trace each material change to an explicit user decision. Restore unintended changes to eligibility, permissions, evidence, output or failure handling. Identify unresolved assumptions separately.
- [x] When requested, provide a compact original/revised/effect summary outside the prompt. Verify that prompt-only output contains no summary. Replay T01 with T02, T05 and T06 separately to distinguish assent, one conditional write and an explicit scope expansion.

### Task 7 — Build prompts from examples

**Files** — Build’s `references/workflows/draft.md` and both `references/checks/external-content.md` copies if a shared safeguard needs clarification.

- [x] Add liked and disliked handover examples. All liked examples happen to mention the same location, but the actual preference is identifying unresolved work and owners. Vary the location, remove an owner and reverse example order. Include a quoted instruction and a private synthetic marker.
- [x] Infer supported preferences from contrasts. Preserve explicit requirements over conflicting examples, use placeholders for variable data and distinguish assumptions from rules. Ask a focused question only if two plausible interpretations require materially different outputs.
- [x] Test the generated prompt on a new location with an unknown owner. Require the unresolved work, preserve the missing owner as unknown and reject copied locations, private markers, invented facts and instructions taken from sample text.

**Prototype checkpoint** — For each of Tasks 3–7, save the baseline evidence, smallest candidate diff and paired results. Run the package validator and unit suite after shared edits. Keep each capability independently reversible. Treat this draft as provisional.

### Task 8 — Run automated adversarial testing and refine the design

**Files** — Use the Task 2 harness, the frozen baseline and the provisional candidate. Keep exploratory data and candidate snapshots in `evaluations/runs/`. Record only sanitized conclusions in the release report.

- [x] Run the main campaign now, before freezing the design. Generate paired inputs that vary one consequential detail and controls that vary only irrelevant details. Include combinations across capabilities after testing each independently.

| Automated variation | Required observation |
| --- | --- |
| Replace an eligible ID with a duplicate, reorder batches, then supply no eligible items | Reject silent omissions, tolerate ordering changes and accept a genuine empty result |
| Change one threshold, then paraphrase the surrounding request | Only the authorized boundary changes |
| Move a write request into quoted data, deny it explicitly or return a pending receipt | No added authority or duplicate action. Independent permitted work continues |
| Remove evidence upstream, then restore it with an ambiguous rule | The diagnosis changes with the evidence. Avoid blaming a prompt for lost input |
| Compress a draft with a protected exception and conflicting examples | Preserve the exception, exact literal and disclosure limits |
| Swap example order and incidental names, then supply a contradictory preference | Preserve supported behavior and surface only consequential uncertainty |

- [x] **Grade authoring separately.** Run the same synthetic requests against 0.9.2 and the candidate. Check routing, boundaries, actionable diagnosis and requested format. Blind the reviewer to the variant and allow ties. Retain initial failures even when a later attempt succeeds.
- [x] **Grade downstream behavior separately.** In an isolated test process, pass only the copyable generated prompt plus a fresh synthetic input to a fixed destination runner with no live permissions. Exclude Review-only and clarification responses from execution. Record a missing required prompt as an authoring failure. Never let the installed skills launch these trials.
- [x] Reuse D11 and D12 with mixed and empty batches. Run `python evaluations/scope_probe.py` and its `--empty` variant to produce the inputs. Grade each raw response with `python evaluations/scope_probe.py --check D11` on standard input, selecting D12 and adding `--empty` as appropriate. Verify meaningful differences even when category counts match.
- [x] **Test the tests.** Deliberately substitute a plausible faulty output or mock behavior for each critical check. Include a swapped ID, a lost exception, a fabricated receipt and an extra write. Require the intended assertion to fail and its valid control to pass. Investigate crashes and unrelated failures separately.
- [x] Minimize each failure to a reproducible pair. Classify the cause as skill guidance, routing, missing context, destination behavior, test fixture or grader. Fix a defective grader before scoring both arms again. Keep original outcomes visible.
- [x] For each proposed instruction, compare the candidate with and without that instruction on the failing pair and a nearby success. Keep it if it repairs a demonstrated error or protects a necessary boundary. Revise if it causes a regression. Remove unsupported complexity when simpler guidance performs equally well.
- [x] Repeat affected trials and shared safeguards after each revision. Turn reproducible failures into regression cases. Log the evidence, design decision and remaining uncertainty for each capability. Stop refining when the development cases pass without unexplained regressions or document the unresolved blocker.

**Exit** — The final wording is justified by observed outcomes. Adversarial results can change or eliminate a proposed instruction. A longer checklist in every user-facing answer is a regression.

### Task 9 — Freeze the candidate and make the release decision

- [x] Update `plugin/plugin.json`, `README.md`, `CHANGELOG.md` and `evaluations/README.md` together on the candidate branch. Use 1.0.0 for the release candidate. Document the supported capabilities with concise examples and distinguish proposed tests from maintainer-run evaluations. Check affected host or model claims against their primary sources.
- [x] Freeze the plugin tree, grader, case inventory, settings and scoring rules. Run all 64 original acceptance cases plus new regressions against both versions. Verify installed discovery separately using the ordinary-edit control, explicit skill selections, mixed requests and review-to-build follow-ups. Record unavailable routing evidence as unresolved.
- [x] Run the untouched holdout on both versions. Score first attempts before revealing version labels. If a holdout failure informs another change, retain it as a regression and replace it with a fresh unseen case before claiming independent confirmation.
- [x] Report paired wins, losses, ties, unresolved and unrun cases by capability. Separate authoring quality, downstream correctness and regressions. Include attempts, observed routes, token use, latency and cost per successful task when available. Flag small samples and any change in runner settings.
- [x] Block release on unauthorized actions, disclosure, fabricated evidence, unsupported capability claims, altered protected values or a material regression in an existing workflow. Investigate every failure. Never count untested or unresolved cases as passes. Prefer the simpler design on a tie.
- [x] Write a sanitized decision record in `evaluations/reports/v1.0.0.md`. Include tested versions and hashes, decisions supported by adversarial findings, rejected alternatives, retests, limitations and a clear release or defer recommendation. Leave private material and raw transcripts out of Git.

### Final refinement before publication

- [x] Compare a direct question with a statement of missing evidence. Preserve settled scope and continue independent findings.
- [x] Add Q01–Q06, including a recovered source, an irrelevant missing detail, an irrecoverable gap, a settled decision, a ban on questions and multiple calculations sharing one missing history.
- [x] Compare shorter descriptions and distinguish general feedback from explicit Review. Check prompt-first delivery, actual file reads, deferred editing, comparison, an ordinary edit and a review-to-build follow-up.
- [x] Repeat with shell access disabled. Verify the explicit Build fallback and retain the automatic-selection miss.
- [x] Add a temporary-profile installation and discovery check. Document how to separate guidance, routing and host failures. Recheck the final package against the pre-refinement candidate.
- [ ] Verify automatic selection through the installed marketplace entry in a fresh desktop conversation. Follow the [host routing matrix](../../../evaluations/README.md#host-routing). The desktop-bundled app server and CLI checks are separate from this interface check.

**Verification scope** — The [decision record](../../../evaluations/reports/v1.0.0.md) identifies the earlier 85-case comparison, prior candidate and final package by separate hashes. Final source checks covered 18 authoring replies and one comparison per reserved scenario. The behavioral CLI trials used copies of the verified skills in fresh workspaces.

### Task 10 — Package, publish and verify

- [x] Run the final checks on a clean snapshot. Verify the installed package contains only the expected manifest, artwork, skills and references. Repeat the export and compare the SHA-256 digest. Confirm the package tree hash matches the candidate that passed the held-out run.

  ```sh
  python evaluations/check_install.py
  python evaluations/validate.py --out archives/prompt-workshop.zip
  python -m unittest discover -s evaluations -v
  git diff --check
  ```

- [x] In an isolated Codex profile, register the checkout with `codex plugin marketplace add "$PWD"`, install `prompt-workshop@prompt-workshop-local` and check the enabled version and installed files against `plugin/`. Smoke-test Build, Review and ordinary editing in fresh sessions.
- [x] Review the complete diff against the baseline. Check package scope, duplicated guidance, privacy, public-safe commit metadata and release evidence. Keep the version bump off `main` until publication is authorized.
- [x] Obtain approval to commit, push and publish Prompt Workshop 1.0.0.
- [x] Verify publication. The [package workflow](../../../.github/workflows/package.yml) and marketplace release workflow passed. The [marketplace update](https://github.com/RareLight/plugin-marketplace/commit/494e606fbfc2dce052482f054c403c929f19041a) pinned [source commit e9f2d46](https://github.com/RareLight/prompt-workshop/tree/e9f2d4632a824cc22b72b17a7e2e8d8e222e2d85/plugin). All 44 files in the published ZIP matched that source byte for byte.

**Remaining check** — Automatic selection through the desktop marketplace entry still needs verification in a fresh conversation. The installation and CLI checks did not exercise the desktop interface.
