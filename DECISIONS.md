# Prompt Workshop decisions

Draft for the historical review pilot. Use the topic heading as the permanent link. The reports contain the trial details.

## Clarifying contradictory rules and examples

**2026-12-28 · Retained** — Keep the opening conflict paragraph in [Build 1.0.1](plugin/skills/build-prompt/SKILL.md). Removing it or using the tested 23-word reduction allowed a question with two choices that produce the same answer.

| Claim | Applicability and evidence |
| --- | --- |
| A choice has to resolve the disputed outcome. | **Current.** In [F18](evaluations/cases.json), 12 without a waiver fails the strict threshold but passes the example. Making 12 an exception and making the threshold inclusive both yield PASS. Ask whether the answer should be PASS or FAIL before drafting. Revisit if the requirements establish precedence or change the boundary. |
| The tested simplification lost a safeguard. | **Conditional.** The [earlier failure](evaluations/reports/v1.0.0.md#findings-and-retests) recurred on an F18 repeat after the original and shorter versions tied on first attempts. The [comparison](evaluations/reports/clarification-pilot.md) used gpt-6.3-astra at low effort and one reviewer. It cannot identify which words mattered or predict another model's behavior. |
| Automatic requests sometimes produced premature drafts. | **Historical.** Those [installed trials](evaluations/reports/clarification-pilot.md#installed-checks) lacked evidence of a Build read on the failed turns. A host or metadata change warrants separate [routing checks](evaluations/README.md#host-routing) if selection matters. |

### When to reopen

**Same proposal and requirements.** Stop here. The repeat already disproved the claim that the tested shorter text preserved behavior throughout the trial. Saving 23 words alone did not establish a useful runtime or cost improvement.

**Different wording, implementation or model settings.** If the decision depends on the change, compare against the current paragraph with the [clarification rubric](evaluations/README.md#clarification-and-failure-diagnosis). F18 and F22 require a genuine choice. F23 changes the example at 18 knots to agree with the rule and should yield an immediate edit. All three are known controls. Repeat a material split within budget and confirm a promising candidate with a new conflict and consistent neighbor.

**Different cost assumptions.** Measure the relevant workload and price or latency before reopening the tradeoff. A cheaper draft must still handle the same conflicting and settled examples.
