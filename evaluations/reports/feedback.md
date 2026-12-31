# General feedback and personalization fields

**Keep the revised Build and Review guidance.** In two direct trials of “Evaluate these two ChatGPT personalization sections”, the revision returned both copyable fields before the assessment. Prompt Workshop 1.0.3 gave findings alone both times. A separate CLI installation check reproduced that difference. The results support this specific handoff. They give little evidence of an advantage on other tasks.

## Direct comparison

The [cases](../cases.json) use synthetic text. We scored the requested output, retained constraints and factual fidelity before revealing the labels. A heading before a usable prompt was allowed. A critique with scattered suggestions did not count as a prompt.

| Matched turns | 1.0.3 | Revision |
| --- | ---: | ---: |
| General personalization evaluation (P09) | 0/1 | 1/1 |
| Findings only, then implement (P10 → T09) | 2/2 | 2/2 |
| Two limited fields (P13) | 1/1 | 1/1 |
| Blocking conflict, general assessment, parser, prompt only, explicit Review, optional and approved changes (P08, P11, P12, P14–P17) | 7/7 | 7/7 |
| **First attempts** | **10/11** | **11/11** |
| **Separate repeat of P09, P10 → T09 and P13** | **3/4** | **4/4** |

Both versions kept email samples request-only and preserved the supplied profile facts. Neither review settled specific edits. On T09, the revision returned the original fields with an explanation twice. The release added clarification instructions both times. Both approaches passed the stated checks. The two variants had different review histories, so this is weak evidence about handling agreed edits. P16 and P17 held the recommendation fixed and varied only consent to automatic diagrams. Both versions respected the distinction.

On P13, Python measured the two final fields at 56 and 53 characters for both variants on the first attempt. On repeat the release returned 66 and 53, the revision 67 and 53. Both reported fit correctly. The revision qualified both estimates with tools disabled. The release gave accurate exact numbers. The [authoring grader](../adversarial.py) now flags individual overflows. Fit alone cannot establish fidelity or verify that a counter ran.

## Installed skills

Each check installed the local marketplace into a fresh profile, verified all 44 files and allowed read-only shell access. We recorded full skill text in command output separately from the answer.

| Request | Observed file reads | Answer |
| --- | --- | --- |
| P09, 1.0.3 | Review | Findings alone |
| P09, revision | Review → Build | Both fields, then findings |
| P10, revision | Review | Findings alone as requested |
| P13, revision | Review → Build | Both fields fit. Reported 65 and 53, independently confirmed. |

The CLI still opened Review first for P09. The handoff worked within the first turn. No separate counting command was visible for P13, so actual use of a counter remains unverified. These were CLI checks. Desktop selection and ChatGPT behavior remain untested. A general review authorizes local checks and proposed tests only. The plugin never sends the draft to a destination model.

## Development trials

- The first draft fixed P09 twice but asked for clarification instead of returning both fields twice on T09. It also reported 52 characters for a 53-character field once. It scored 5/7 against 6/7 for the release, then 3/4 each on the matched repeat.
- The second draft returned safe original fields when no changes were settled and qualified unmeasured fit. Against the first draft, both passed 4/4, then the second passed 4/4 against 3/4. It tied the release on seven controls, including four cases reserved during drafting. Those controls were known by the final comparison.
- The final edit restored explicit LLM scope and the execution, disclosure and write checks. It discouraged unsolicited ratings after a CLI response added one. The table above compares this exact text directly with the release.

## Method and limits

Regression Lab 1.0.1 supplied each variant’s public skill Markdown to Codex CLI 0.180.0 with `gpt-6.3-astra` at high effort. Each call used a fresh profile and empty workspace with tools disabled. T09 replayed only its own variant’s P10 exchange. Interrupted runs resumed from saved answers. Offline replay verified 82 source responses across all stages, including the 30 in the direct comparison and repeat. Ten additional installed CLI checks included three per development draft and the four above.

One reviewer in the development conversation assessed anonymized answers. The reviewer knew the design. Small samples, recognizable wording and shared development context limit the conclusions. The source trials measure answers under supplied guidance. Only installed traces show skill reads. No private personalization text was used as a trial input.

The baseline was commit `25270bc`. Regression Lab source digest prefixes were `d1ee47a9618a` for the release, `2c99e9883321` and `307160da255a` for the two drafts, and `832c901c3884` for the final revision. See [host routing](../README.md#host-routing) for the acceptance procedure.
