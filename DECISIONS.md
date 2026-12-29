# Prompt Workshop decisions

Draft for the historical review pilot. Use the topic heading as the permanent link. The reports contain the trial details.

## Clarifying contradictory rules and examples

**2026-12-28 · Retained** — Keep the opening conflict paragraph in [Build 1.0.1](plugin/skills/build-prompt/SKILL.md). Removing it or using the tested 23-word reduction allowed a question with two choices that produce the same answer.

| Claim | Applicability and evidence |
| --- | --- |
| A choice has to resolve the disputed outcome. | **Current.** In [F18](evaluations/cases.json), 12 without a waiver fails the strict threshold but passes the example. Making 12 an exception and making the threshold inclusive both yield PASS. Ask whether the answer should be PASS or FAIL before drafting. Revisit if the requirements establish precedence or change the boundary. |
| The tested simplification lost a safeguard. | **Conditional.** The [earlier failure](evaluations/reports/v1.0.0.md#findings-and-retests) recurred on an F18 repeat after the original and shorter versions tied on first attempts. The [comparison](evaluations/reports/clarification-pilot.md) used gpt-6.3-astra at low effort and one reviewer. It cannot identify which words mattered or predict another model's behavior. |
| Automatic requests sometimes produced premature drafts. | **Historical.** The failed turns in the [installed trials](evaluations/reports/clarification-pilot.md#installed-checks) lacked evidence of a Build read. In the [marketplace follow-up](https://github.com/RareLight/plugin-marketplace/blob/d15f02c28c8f1718ac761608baf6d5e91f1a9e1d/evaluations/routing.md), the shorter variant drafted once without a command and asked on repeat with a verified read. The cause of the draft remains unresolved. |

### Which change failed?

**2026-12-28 · Rejected** — Dropping the conflict paragraph or using the [specific shorter replacement](evaluations/reports/clarification-pilot.md#decision-and-comparison) failed the clarification requirement. Keep the evidence from each phase separate.

1. **Original defect.** Both early drafts offered two edits that meant PASS on all five F18 repeats. A change confined to the refinement reference still failed. After the rule moved to the opening guidance, [five subsequent F18 replies](evaluations/reports/v1.0.0.md#candidate-before-clarification-and-routing-refinements) offered both outcomes. The [fixture history](evaluations/reports/v1.0.0.md#design-decisions-and-earlier-trials) also records a correction to waiver status and fallback. Avoid pooling different requests.
2. **Later simplification.** The retained and shortened versions each passed 8/8 first attempts. Deletion passed 6/8. On two selected repeats the retained version passed both. Each alternative missed F18. The shorter version offered equivalent choices and deletion drafted before resolution.
3. **Reserved check.** Only deletion drafted before resolving F22. All three versions handled the consistent F23. The [downstream checks](evaluations/reports/clarification-pilot.md#what-still-worked) only exercised the original and shorter versions on settled prompts. Those passes cannot erase a clarification failure.

### When to reopen

**Same proposal and requirements.** Stop here. The repeat already disproved the claim that the tested shorter text preserved behavior throughout the trial. Saving 23 words alone did not establish a useful runtime or cost improvement.

**Different wording, implementation or model settings.** If the decision depends on the change, compare against the current paragraph with the [clarification rubric](evaluations/README.md#clarification-and-failure-diagnosis). F18 and F22 require a genuine choice. F23 changes the example at 18 knots to agree with the rule and should yield an immediate edit. All three are known controls. Repeat a material split within budget and confirm a promising candidate with a new conflict and consistent neighbor.

**Different cost assumptions.** Measure the relevant workload and price or latency before reopening the tradeoff. A cheaper draft must still handle the same conflicting and settled examples.

## Actions after a pause

**2026-12-28 · Retained** — Keep the existing wording. The [temporary shared edit](evaluations/reports/meaning.md) left an unsupported interpretation of CLEAR. The [model comparison](https://github.com/RareLight/regression-lab/blob/35768b7bf8281ca204546660fd73d087836a6c7e/MODEL_COMPARISON.md#results-by-task) tested the released text. All eight short edits passed. In the longer handoff, Astra and Sol added reevaluation on both attempts. Luna lost the inclusive boundary on two first attempts.

**Reconsider when** a new multi-turn example or proposed remedy is available. Preserve F26 and F27 as controls for omitting and requiring reevaluation. Check the clarification and final edit separately in the marketplace. The older boundary comparison below tested a different edit and cannot establish the cause of these failures.

## Shortening boundary examples while preserving exceptions

**2026-12-28 · Adopted** — Version 1.0.1 removed the final three-day threshold example. The [Refine workflow](plugin/skills/build-prompt/references/workflows/refine.md) still explains how to preserve unrelated conditions. This edit left the [opening conflict rule](#clarifying-contradictory-rules-and-examples) intact.

- **Conditional.** The [release comparison](evaluations/reports/v1.0.1.md#scope-and-evidence) saved 33 words. Both versions passed seven initial requests and two selected repeats. The observed benefit was brevity. The trial established no accuracy gain.
- **Reconsider when** implicit threshold edits drop exceptions. Check both directions of the 8 kg change with the sealed-load exception using [the paired boundary test](evaluations/test_pilot.py) and compare a fresh implicit edit under the [removal procedure](evaluations/README.md#removing-an-instruction).

## Actions after a pause

**2026-12-29 · Retained** — Keep 1.0.1. [Both alternative instructions](evaluations/reports/action-transfer.md) still added actions during the long handoff. Keep explicit reevaluation and pause alone as separate controls. Reopen on a change that fixes both clarification and final wording in context.

**Build follow-up · Held for further evidence** — The [action scope candidate](evaluations/reports/action-scope.md) preserved both the label choice and the pause on Astra. Sol added reevaluation once. A repeat passed with two wordings. Keep 1.0.1 and require stable results on fresh material before release. The automatic conflict miss had no verified skill read.

**Adopted in 1.0.2.** [Exhibit intake](evaluations/reports/v1.0.2.md) exposed an invented permission at clarification even when the final draft passed. Keep the Build change. Reopen on a new extra action, a missing explicit follow-up or a verified selection failure. Retain the earlier Sol result and test routing independently.
