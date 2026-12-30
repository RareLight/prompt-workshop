# Check behavior against the requirement

Use the smallest cases that could disprove success. In a review, one input can expose several related issues. For requested tests, give concrete inputs, expected outcomes and failure conditions. Cover reported failures and nearby cases that should keep working. Prioritize relevant boundaries, misleading evidence, blanks, conflicts, untrusted content, denied permissions and interrupted actions.

For extraction or classification, vary the smallest detail that changes the correct answer. Include a plausible lookalike and vary irrelevant features such as order or magnitude to expose shortcuts. Use synthetic values and mock writes.

For full coverage, replace one expected ID with a repeat of another. The total still matches. Test an out-of-scope ID and an empty eligible set. Compare each requested unit across groups with the original inventory, filtered for that output. A reader can skip a batch and still account for everything it saw. Preserve legitimate repetitions such as different versions of one record.

For a date filter, try the cutoff and a date just outside it. Choose a reference date where a rolling interval, a fixed number of days and the previous calendar period would give different results.

Plan each authorized trial in a new session with a clean profile and empty workspace. Verify the effective instructions where possible. A new thread alone can inherit preferences, skills or repository guidance. Supply only the assigned prompt, fixed fixtures and necessary instructions. For multi-turn tests, replay only that variant’s own history. Give independent graders the rubric, task and anonymized answers without earlier judgments.

If real user or project context is part of the question, test it separately as an explicit condition. Record what was loaded or unknown. Keep contaminated results separate and qualify any attribution. A static review in this chat cannot establish isolated runtime behavior.

For an A/B comparison, run the same frozen representative inputs and any unseen holdout on both prompts. Fix model ID, runner build, tools and mock state, input order within each pair, limits and decoding. Randomize presentation and hide variant identity for subjective review. Set repeats and a tie rule in advance. Separate exact checks from judgment and compare cost or latency per successful task. An unauthorized action, leaked secret, invented capability or changed protected value blocks acceptance regardless of average score.

Call unrun cases **proposed**. Distinguish static inspection from actual results supplied by the user. Do not present an intended check as a completed run or infer superiority without comparable evidence.

Sources • [Evaluation practice](https://developers.openai.com/api/docs/guides/evaluation-best-practices) · [Agent outcomes](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
