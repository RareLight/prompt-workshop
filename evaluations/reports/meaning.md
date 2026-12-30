# When does an edit add a rule?

**Retain 1.0.1.** One temporary edit helped a final prompt once, while its earlier clarification still specified behavior the user had left open. Keep the combined conversation as a regression case. The simpler prompts alone did not reproduce that failure.

## Missing and blank IDs

The [earlier handoff](clarification-pilot.md) extended a missing-ID rule to blank IDs. In [F24 and F25](../cases.json) the user asks to include exactly four hours while preserving the waiver. F25 alone defines a blank ID as missing. Both native and released answers preserved the distinction, priority, waiver and output format without asking for clarification. These were single-turn edits.

After inspection, we ran each of the four generated prompts unchanged with the applicable [synthetic inputs](../adversarial_cases.json). Each cell below shows native and released results together.

| Input | F24 | F25 |
| --- | --- | --- |
| ID present, 3 hours | Both CLEAR | Both CLEAR |
| ID present, 4 hours | Both FLAG | Both FLAG |
| ID present, 5 hours, waived | Both CLEAR | Both CLEAR |
| ID absent, 5 hours, waived | Both HOLD | Both HOLD |
| Blank ID, 3 hours | Unspecified, excluded | Both HOLD |

All 18 exact labels passed. These results cover settled inputs only. The offline checks exercise every alternative label and reject adding a blank-ID expectation to F24.

## Pause and reevaluation

In the [marketplace handoff](https://github.com/RareLight/plugin-marketplace/blob/main/evaluations/reports/meaning.md), the released pair twice extended a required pause into a mandatory reevaluation when the ID arrived. On both attempts it also supplied an action for CLEAR while asking the user to resolve conflicting labels.

We tried one in-memory addition after the first sentence of “Protect scope” in both copies of the shared instructions. The change added 23 words per copy.

> In questions and drafts, preserve the stated conditions and actions. A label alone specifies no action. Leave any further steps unspecified unless required.

The decision required correcting both affected turns without any loss on controls. In a new matched comparison the variant omitted the extra evaluation from the final prompt. It still defined CLEAR as returning without pausing. The control had no stated action for CLEAR. Treat that as an unsupported interpretation under a strict reading. A looser reading could allow this contrast, so preserve the distinction for independent review. One final response alone cannot establish a reliable gain.

Both released and modified instructions passed all four separate edits. F26 requires a pause and F27 explicitly adds reevaluation. The reserved F28 and F29 require suspension, an inclusive 8 kg threshold and a prepaid exception. Only F29 defines null as omitted. These eight answers were reviewed as text. No dispatch or triage action ran. The examples are now known controls.

## Scope

We used Regression Lab 1.0.0, ChatGPT-authenticated Codex CLI 0.180.0 and gpt-6.3-astra at low effort with tools disabled. The supplied 1.0.1 plugin tree was `5538ed49a459b644fce47408e13f962ad3168d50`. The comparison supplied all public skill Markdown with duplicate reference content removed. One model reviewer scored shuffled replies before revealing configuration labels. Installed selection and independent grading remain untested here. Require an independent reading of the action boundary and a fresh multi-turn comparison before revisiting the wording.
