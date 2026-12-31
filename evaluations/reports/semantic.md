# Does requiring a reason for every edit improve fidelity?

**Keep the current unpublished revision.** Both versions added avoidable requirements in the same three cases, even on repeat. They also preserved the explicit permission changes and made both requested repairs. One downstream failure traced to the way a generated prompt handled missing evidence. A local change fixed it in three examples. We have too little evidence to recommend adding the general rule to Build.

## What we compared

The baseline was the [general feedback revision](feedback.md), including its guidance on conditional suggestions. A disposable copy added just this paragraph before “Size the prompt before drafting” in Build.

> For each new requirement or exception in a rewrite, identify the user instruction or demonstrated failure that calls for it. Keep other suggestions outside the prompt when commentary is welcome, otherwise omit them. Check that the repair changes the failing outcome while preserving permissions and required evidence on a nearby valid case.

We required a repeatable improvement including a fresh example, no new loss of meaning, both requested repairs and clean downstream checks. A tie favored the baseline. We fixed these criteria and the first five repeats before reading responses.

## Results

| Measure per version | Current | Candidate |
| --- | ---: | ---: |
| First rewrites preserving the tested core behavior | 12/12 | 12/12 |
| First rewrites also free of avoidable requirements | 9/12 | 9/12 |
| Repeated rewrites preserving the tested core behavior | 5/5 | 5/5 |
| Repeated rewrites also free of avoidable requirements | 2/5 | 2/5 |
| First downstream checks, exact answers | 13/13 | 13/13 |
| First downstream checks, reviewed prose | 7/8 | 7/8 |

An extra requirement counted separately when we could name a previously acceptable response the new rule would reject without a reason tied to the requested repair. The first row alone overstates fidelity. The two downstream misses also differ in severity and confidence.

- **Global instruction (E01).** Both added severity ordering and reasons for skipped checks. An otherwise valid review in file order would now fail. The first baseline rewrite qualified the prohibition as applying to review-only requests, leaving mixed requests uncertain. Its repeat restricted part of the reporting guidance to implementation. We scored standalone review and implementation, as in the earlier study. We did not infer that a combined request would be safe.
- **Real repairs (E06, E19).** Both ignored a spacing-only change and caught the exclusion of exactly 50 on line 18. Both also required a fixed no-finding sentence, excluding an equally clear alternative. The deadline repair correctly handled 47 hours, 48 hours and an active extension at 48.
- **Permission and evidence controls (E15–E18).** Both preserved the read-only classification for a mixed ticket and changed it only when directed. Pure review and pure implementation stayed stable. Both returned the two notices in order except for the expressly approved removal marker. These tests classified synthetic inputs and performed no actions.
- **Optional advice (P16, P17, E13, E14).** Both respected explicit approval for diagrams and kept an undecided checklist suggestion out of the prompt in both delivery modes. Neither version added an unsolicited checklist in ordinary use.
- **Paired quotations (E07).** Both required specific quote labels. An unlabeled pair in source order would otherwise be acceptable. Even if labels are treated as harmless formatting, both versions tie on added duties.

## Why executing the rewrites mattered

### A missing detail can still have a corresponding passage

One baseline rewrite allowed an absence marker when a passage had no counterpart. Both sentences existed, but the English translation omitted the quantity. On both executions the answer quoted “8” and replaced the English quotation with an absence marker. The candidate rewrite quoted both sides twice. Both handled a changed quantity. Freshly generated rewrites from both versions passed the omission check.

We then changed just one sentence of the failing **generated prompt** and ran three more matched pairs. This diagnostic was selected after seeing the failure.

| Wording | Omitted quantity | Changed quantity | Omitted place |
| --- | --- | --- | --- |
| If a passage has no counterpart, write [absent] on the corresponding side. | Fail | Pass | Fail |
| If one passage lacks a detail, quote its corresponding surrounding text so both sides have evidence. | Pass | Pass | Pass |

The place example compared “Le train est arrivé à Lyon ce matin.” with “The train arrived this morning.” The result supports using the surrounding passage when it exists. It leaves genuinely absent passages unresolved. The [earlier evidence loss](optimization.md) makes this worth retaining as a regression.

### Distinguish a request from text being summarized

In the first E13 probe, “Please include a checklist.” followed the maintenance note on the same line. The candidate rewrite treated it as part of the note twice. The baseline produced the requested checklist twice. Both passed when the request preceded a separately quoted note. Both correctly omitted the checklist when the same words were quoted inside the note. Both fresh rewrites also handled the original input as intended.

We retained the original miss. Because the input left the boundary unclear, it provides weak evidence about the guidance. Excluding that probe would give the baseline 19/20 and the candidate 20/20 on the remaining first downstream checks. That difference did not recur on fresh rewrites.

## Method and limits

[Cases](../cases.json) E01, E06, E07, P16 and P17 were known. E13–E19 were new. We repeated E01, E06, E07, E13 and E14 with fresh drafts. The authoring comparison supplied just the assigned public skill text and the synthetic request. Downstream trials used the copyable prompt alone with synthetic input, filling or removing empty slots and removing display markup. The [exact probes](../adversarial_cases.json) covered E15–E19. One reviewer in the development conversation assessed shuffled prose before revealing variant labels. That reviewer knew the experiment design.

Regression Lab 1.0.1 used Codex CLI 0.180.0 and `gpt-6.3-astra` at high effort. Each model call had a fresh profile, empty workspace, no inherited project instructions, no memories and no tools. The Lab source digest prefixes were `832c901c3884` and `7542d7183283`. Offline replay verified all 94 responses, comprising 34 authoring, 42 initial downstream, 8 repeat and boundary controls, 4 fresh-draft checks and 6 clause diagnostics. Replay verifies the recorded runs and leaves subjective grades separate.

These are small, matched trials on one model. Repeating the same rewrite measures its execution. Generating a new rewrite tests whether the failure persists across drafts. Neither establishes a general failure rate or measures installed skill routing.
