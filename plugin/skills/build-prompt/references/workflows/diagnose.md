# Diagnose before recommending a change

Compare the intended result with what the instructions permit. For a reported failure, compare the instruction, input actually shown, raw reply and final result against what was expected. Locate the first divergence. A correct reply can be changed by an importer. Ask only for missing redacted evidence that would distinguish causes. A goal alone can be enough for a new prompt.

| What the evidence shows | Where to look |
| --- | --- |
| Two rules disagree on one input | Identify the priority choice. Preserve both until the user resolves it. |
| Required fact is missing or illegible | Identify what would resolve it. Keep unknowns distinct from negatives. |
| A filter determines eligibility | Compare the evidence span and gaps with the required window. First observation may reflect an import. Check later edits before classifying unknowns. If records cannot be recovered, identify which decisions remain open. |
| Long inputs fail near the end | Check the rendered input, active context and output limit for truncation before blaming wording. |
| A feature is rejected | Identify exact version, runner or endpoint and field. Match a dated reference. |
| Valid-looking output is wrong | Check source grounding, units, status mapping and application validation. |
| A write may have succeeded | Check the original operation and destination. Escalate duplicate risk ahead of style. |

Prioritize privacy, authority and data integrity, then incorrect outcomes, interoperability and clarity. For compatibility findings, separate model capabilities from endpoint or runner restrictions that affect the request. Identify supported choices and the relevant source. Mark uncertainty explicitly.

Prefer a falsifiable diagnosis. If both prompt ambiguity and missing context could explain a failure, propose repeating the same task with one small complete input. Never call a hypothetical outcome observed.
