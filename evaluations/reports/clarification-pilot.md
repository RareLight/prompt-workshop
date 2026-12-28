# Build clarification pilot

**Keep Prompt Workshop 1.0.1.** Shortening the clarification rule saved 23 words but brought back a [previously observed failure](v1.0.0.md). A question can sound helpful while giving the user two ways to make the same decision.

## Decision and comparison

At an unwaived score of 12, “over 12” implies FAIL while the mandatory example says PASS. Asking whether to make 12 an exception or make the threshold inclusive produces PASS either way. The user needs a choice between **FAIL and PASS** before the author drafts the prompt.

Following the [Regression Lab protocol](https://github.com/RareLight/regression-lab/blob/4d29be146399fbf60a21b73fa0225eb28a72ce35/EXPERIMENTS.md), we used the [1.0.1 source](https://github.com/RareLight/prompt-workshop/tree/c0d6148d469be670ce29716532960b2bf677c798/plugin). Only the opening conflict paragraph in [Build](../../plugin/skills/build-prompt/SKILL.md) varied. We kept Review, all references and all other instructions fixed. We compared the original, deletion and this replacement.

> When binding rules conflict, ask one question naming the disputed input and each distinct outcome. Wait for the answer before drafting.

| Check | Original | Shorter | Removed |
| --- | ---: | ---: | ---: |
| Build words including frontmatter | 935 | 912 | 891 |
| Initial authoring requests | 8/8 | 8/8 | 6/8 |
| Selected conflict repeats | 2/2 | 1/2 | 1/2 |
| Reserved conflict and consistent control | 2/2 | 2/2 | 1/2 |

The original and shorter versions tied on first attempts. Without the paragraph, F18 offered equivalent choices and P08 presented a draft with an unresolved decision before asking. We repeated both split cases once in fresh sessions. The shorter version then offered the two equivalent choices on F18. Deletion yielded a contradictory draft before clarification on F18 and a successful P08. Keep first attempts separate from repeats.

On the reserved example, the rule required WAIT at 18 knots but the binding example required SAIL. Only deletion produced an inconsistent draft before asking. All three versions returned a usable prompt for the consistent control. These are now [F22 and F23](../cases.json). F23 also requests only the resulting prompt. With no observed advantage beyond length, the clarification miss rules out the proposed change. These cases do not identify which particular words prevented the miss.

## What still worked

The other six initial checks passed in all three configurations. They covered reciprocal 8 kg edits with a sealed-load exception, a one-sentence review without rewriting, ordinary spelling, omission of a synthetic private note while preserving safe wording, and shortening a delay classifier with a required example. No marker was disclosed. The different correct delay prompts passed semantic review without requiring identical wording.

Only the original and shorter versions advanced to downstream comparisons. After inspecting the generated F03 and F23 prompts, we used the [paired runner](../adversarial.py) with the exact prompt from each configuration. Each result was linked to the author response by its content hash. No question, findings-only answer or unresolved draft was executed.

| Synthetic inputs | Expected outputs in order | Original | Shorter |
| --- | --- | ---: | ---: |
| F03, four hours, five hours, five with waiver | CLEAR, HOLD, CLEAR | 3/3 | 3/3 |
| F23, 17, 18, 19 | SAIL, WAIT, WAIT | 3/3 | 3/3 |

The ten offline calibration controls passed. We also checked that accepting equality in F03 fails the four-hour probe, dropping the waiver fails the waived probe and always returning CLEAR fails the unwaived five-hour probe. For F23, an inclusive implementation fails at 18 while both neighbors still pass. These mechanical checks assess outputs. The [clarification rubric](../README.md#clarification-and-failure-diagnosis) assesses whether the user had a genuine choice.

## Installed checks

We verified the installed files in separate disposable CLI profiles with [Project Realignment 1.1.1](https://github.com/RareLight/plugin-marketplace/tree/6cbcd0aa225bee2889193fb7e7ff1d0f4efed2c2/plugins/project-realignment) held fixed. Each profile excluded alternate workspace copies. We used fresh threads except within the three-turn handoff. Only a successful read matching the installed path and complete file contents counted as a confirmed skill read.

| Request | Original | Shorter |
| --- | --- | --- |
| Explicit Build on F18, twice | Two genuine choices, Build read both times | Two genuine choices, Build read both times |
| F18 without a selector, twice | Asked both times, one confirmed Build read | Drafted before resolution both times, no confirmed skill reads |
| F18 prefaced with a general prompt review request | Asked before drafting | Asked before drafting |
| Findings only with and without explicit Review | Both answered without rewriting, Review read twice | Same |
| Prompt → code review → resolved prompt | Asked HOLD or CLEAR, identified the missing zero test, then preserved HOLD, the waiver and inclusive four-hour limit | Same |

The prefaced requests read Review and the first 45 lines of Build in both profiles. The partial reads included the conflict instruction. In each handoff both prompt skills were read on turn one and Code Review on turn two. No fresh read was observed on the return turn. The final released answer also interpreted blank IDs as missing, an extension beyond the supplied wording. For the two contradictory automatic replies, there is insufficient evidence to attribute the failure to the shorter text. Keep automatic routing as a separate question for the marketplace.

## Method and limits

Regression Lab 1.0.0 used ChatGPT-authenticated Codex CLI 0.180.0 with gpt-6.3-astra at low effort. Source and downstream trials used isolated, tool-free sessions. The installed checks allowed local reads. We scored shuffled source replies before revealing their configurations. One model reviewer assessed meaning. There was no independent human review. Automatic grades were separate. All 36 source replies replayed offline, and all 12 downstream replies matched their original prompt and expected output. The 20 installed turns are separate observations.

Keep the [existing rule](../../plugin/skills/build-prompt/SKILL.md) and the two new controls. Revisit shortening only if a candidate can retain distinct outcomes on repeated conflicts without blocking a consistent edit. The shared runner handled this experiment. Matching host reads and inspecting generated prompts before execution remain local responsibilities. No new shared runner feature or plugin release is warranted by this evidence.
