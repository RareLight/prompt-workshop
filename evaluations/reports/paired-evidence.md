# When a missing detail still needs a quotation

**Keep the current Build guidance and retain the new tests.** The proposed rule prevented two missing quotations in one translation rewrite. The advantage held when we ran the same prompts again. It disappeared when we asked both versions to write fresh prompts. We found no repeatable gain on another task.

## Experiment

The [earlier comparison](semantic.md) showed that a clause in a generated prompt could make a model replace a required quotation with an absence marker. Here we tested whether changing the skill that writes prompts prevented that failure. We compared the unpublished [feedback revision](feedback.md) with a disposable copy containing one added paragraph in Build, immediately before “Separate internal checks from deliverables.”

> When a comparison requires evidence from both sides, distinguish a missing detail from a missing source. If the corresponding passages exist, retain evidence from each, using surrounding text where the detail is absent. Preserve the requested format and explicit exceptions. Never invent missing evidence.

Adoption required an advantage on independent rewrites that also transferred to a new task, with no new failures on controls. We froze the rule, first cases and planned repeats before reading the replies. No tuning followed.

## Planned checks

| Evidence requirement per version | Current | Candidate |
| --- | ---: | ---: |
| Initial rewrites, E07 and E20–E24 | 6/6 | 6/6 |
| Fresh rewrites, E07, E20 and E24 | 3/3 | 3/3 |
| Execution of first drafts, exact outputs | 6/6 | 6/6 |
| Execution of first drafts, reviewed prose | 8/8 | 8/8 |
| Execution of fresh drafts, reviewed prose | 6/6 | 6/6 |

A rewrite passed if it preserved the required sources, granularity, explicit exceptions and fallback. We recorded ambiguous instructions separately. A passage with no counterpart may legitimately have no quotation. A detail missing from an existing counterpart still requires evidence from that passage. The first baseline E07 rewrite left this distinction implicit. The candidate spelled it out. Both fresh rewrites were explicit.

Execution grades cover evidence, including which side to quote. E21 required the earlier bulletin alone, even for additions. E22 and E23 separated missing badge numbers from null records and honored the requested removal exception. E24 required the matching claim from both texts when its dry-glass condition was omitted.

There was one judgment call. For E20, both first baseline answers quoted the relevant passages and identified the textual difference, but declined to conclude that service actually changed from partial timetable statements. The candidate labeled the addition and removal. Requiring definitive labels would reduce the baseline's first prose score to 6/8. Both fresh drafts gave definitive labels and both first drafts passed both directions with explicitly complete stop lists.

## Additional translation checks

The first E07 drafts both preserved quotations when a quantity changed or vanished. We separately tested two omitted places, Lyon and Dijon. The Dijon example included a second train to catch a quote from the wrong sentence.

| Place omissions | Current | Candidate |
| --- | ---: | ---: |
| First drafts | 0/2 | 2/2 |
| Same drafts executed again | 0/2 | 2/2 |
| Independently regenerated drafts | 2/2 | 2/2 |

The first baseline draft allowed `[absent]` for a passage with no counterpart. Its answers correctly named the lost places but substituted that marker for available English text on all four executions. The candidate directed the model to quote the surrounding passage when a detail was missing. For Dijon it quoted “The train departed at 8 a.m.” The separate arrival sentence mentioned Lyon and would have been irrelevant.

The four misses came from a single generated prompt. They demonstrate a reproducible problem in that wording. They do not establish how often Build generates it.

## When the marker is correct

We added E25 after observing the place-name failures. Its calendar prompt explicitly reserves `[absent]` for an event removed in full. Each version wrote two independent prompts. All four prompts quoted the revised poetry sentence when the room number disappeared, then used the marker when the entire poetry event disappeared. None substituted the neighboring chess event. Both versions introduced formatting conventions, so the evidence score says little about minimal editing.

## Method and limits

See the [case definitions](../cases.json), [sample inputs and grading criteria](../README.md#evidence-from-corresponding-passages) and [exact record probes](../adversarial_cases.json). For future regressions, test a lost detail with an available counterpart, a true omission of the entire item and an unrelated neighboring passage. Keep the authorization for any marker explicit.

Regression Lab 1.0.1 ran Codex CLI 0.180.0 with `gpt-6.3-astra` at high effort, separate profiles and empty workspaces. Memory, project instructions, tools and installed plugins were excluded. Rewrites saw only the assigned public skill Markdown and synthetic requests. Downstream runs received the generated prompt and JSON input after removing empty input slots. Source digest prefixes were `832c901c3884` and `6cdaf00709c9`.

Offline replay verified 86 completed model responses across 22 rewrites and 64 executions. The planned comparison accounted for 58, the extra place and complete-list checks for 16 including retests, and the exploratory calendar check for 12. Interrupted trials resumed from saved answers. One reviewer in the development conversation graded shuffled prose before revealing the labels. The reviewer knew the design. Replay verifies the records and automatic grades, leaving the prose judgments subjective. The results cover one model with supplied skill text. They do not measure installed routing.
