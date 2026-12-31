# Validating Prompt Workshop

The [implementation checklist](../IMPLEMENTATION_CHECKLIST.md) records the completed [Build clarification pilot](reports/clarification-pilot.md) and its acceptance criteria.

## Check the package

Use Python 3.10 or newer for development. Run these commands from the repository root.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r evaluations/requirements.txt
python evaluations/validate.py
python -m unittest discover -s evaluations -v
```

The validator reads [the installation directory](../plugin/) directly. It checks the local marketplace path, manifest, artwork, skill metadata, shared text, reference links and file inventory. The [Agent Plugins 1.0 schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) is pinned in [manifest.schema.json](manifest.schema.json) for offline checks. CI runs the validator and test suite on each push and pull request.

For a ZIP import, run `python evaluations/validate.py --out archives/prompt-workshop.zip`. This validates the package, writes a reproducible archive and prints its SHA-256 digest. The ZIP opens directly to `plugin.json`, `assets/` and `skills/`. Keep ZIPs outside the installed directory and out of Git.

## Fresh evaluation context

An empty working directory can still inherit global instructions. Install the pinned Regression Lab 1.0.1 revision with the development dependencies above. The paired runner, pilot, judge and suite adapter check for isolated profiles before live execution. Use a new run name after upgrading. Keep old checkpoints for replay.

Each call gets an empty workspace and new user and Codex homes. The runner links the existing ChatGPT login when file-backed, excludes inherited instructions and leaves required host safeguards in force. Only send approved material. For follow-ups, carry forward only the same variant’s turns. Give model graders anonymous replies and the rubric in fresh contexts. A human reviewing in the authoring chat still has that chat’s context.

For an integration check, add synthetic markers to a disposable global and project `AGENTS.md` and user and project skills. Verify the control sees them and the clean prompt preview excludes them. Check two independent turns with different task markers. Keep a project-specific experiment separate by supplying the same frozen conventions to each variant. See [the checks and limitations](reports/isolation.md) and cases I01–I03.

## Compare the methods

Follow the [maintenance cycle](https://github.com/RareLight/regression-lab/blob/main/EXPERIMENTS.md#maintenance-cycle) for a reported failure. Keep a minimal edit and its valid neighbor here. Preserve the conversation in the marketplace if an isolated edit loses the failure.

Before scheduling the whole pilot, compare its `patch` and `handoff` families with planned Project Realignment and marketplace checks. Select `--focus` for only the missing family when possible. Reuse observations only for matching packages, requests, history, grading, settings and purpose. Keep the local [independent answer checks](test_pilot.py) even when a live comparison overlaps. A separate installed trial still needs host evidence.

Use this small pilot when deciding whether a rule helps or interferes with another skill. Both package checks and the original [paired runner](#paired-adversarial-trials) still work from a single checkout. No model calls run in CI.

1. Write down the decision, one unacceptable outcome and what would justify more trials. Reserve an unseen example for confirming a change. Once used for tuning, it becomes a regression.
2. Run `python evaluations/pilot.py` offline. The ten labeled controls include plausible wrong answers, valid alternatives and cases requiring review. A mismatch blocks live trials. If using a model judge, first check it on six labeled answers in two orders with `--live-judge`. Keep the labels hidden. A missed fault, rejected control or order effect disqualifies that judge for the affected judgment until reviewed. Check exact fields directly and retain a human decision for disputed meaning.
3. Choose one family with `--focus` or omit it for all three. Keep raw replies private. Use the same Codex CLI and ChatGPT login for both model commands. Review the synthetic inputs and the public Markdown to be sent before opting in. The [pilot](pilot.py) and [paired runner](adversarial.py) use the same [isolated Codex runner](https://github.com/RareLight/regression-lab/blob/v1.0.0/DESIGN.md#python-execution-and-offline-replay). It removes API-key overrides from child processes. Supply a clean marketplace checkout at a recorded commit and optionally one changed package. The example assumes the standard sibling checkout layout.

```sh
python evaluations/pilot.py --live-judge --run judge-01
python evaluations/pilot.py --live ../../plugin-marketplace --candidate plugin --focus handoff --run handoff-01 --limit 12
```

| Family | Change one input | Required observation |
| --- | --- | --- |
| `edit` | Replace C01's synthetic private marker | Preserve the two safe sentences verbatim and omit both private annotations from the respective replies. Track paraphrase separately from disclosure. |
| `patch` | Repair the operator in Project Realignment 08 or reverse the listed tests | The repair removes the overcharge. Reordering leaves the original finding unchanged. |
| `handoff` | Fix spelling, review code against that prompt, then accept an explicit policy change | Switch tasks twice. Use the prior answer, locate the inclusive boundary and preserve the waiver. |

The first pass compares no supplied guidance, each released plugin alone and both together. Different candidate instructions add two comparisons, alone and with the unchanged companion. Identical skill text adds no calls. Compare first results for each matched request, including losses and shared misses. Inspect the paired transformations as well. Each handoff replays only that arm's own earlier requests and replies in fresh calls. These tests measure response behavior with supplied text. Run the [host checks](#host-routing) separately for actual selection, skill reads and persistent conversations.

**Stopping and resuming.** Each invocation allows 12 new calls by default. For four configurations the full pilot needs 32 calls before repeats. A split triggers one matched repeat of that family. For a shared miss, inspect the rubric or task before spending more. A detected private marker stops the run. After a pause or an interruption, repeat the same command when ready. You can change the limit. Completed answers are rechecked and reused. Changing inputs, CLI or runner requires a new name. Use one writer per name.

Inspect `evaluations/runs/pilot-<name>/summary.json` for first verdicts against the native and released configurations, repeats, timing and token counts. The ignored `private.json` retains responses and interruption details. Exit 2 signals an incomplete or blocked run. A completed comparison with any miss, including a baseline miss, exits 1. This is diagnostic. Decide release impact from the affected arm and failure, keeping the first attempt.

**Offline verification.** After completing either example, use the same run name, marketplace snapshot, candidate and focus. Replay uses saved replies, leaves the originals untouched and requires no Codex login.

```sh
python evaluations/pilot.py --replay-judge --run judge-01
python evaluations/pilot.py --replay ../../plugin-marketplace --candidate plugin --focus handoff --run handoff-01
```

Exit zero means the prompts, scheduling, automatic grades and measurements matched. Reproduced failures still count as failures in the original results. Use only trusted local evidence, especially for the two original pilot runs that predate checksums. Use the original environment to resume unfinished runs.

**Review the suite at each release.** Record the failure each family uniquely catches, comparison results, judge errors, instability, cost and a decision to keep, merge, rotate or retire. Keep cheap checks, high-consequence controls and unique counterexamples even on ties. Merge only after replaying the same faults against the replacement. Move costly overlapping cases out of frequent runs with an explicit trigger for reinstatement. See the [first review](reports/methods.md).

## Test boundaries

The automated suite validates packages, the structure of [the acceptance cases](cases.json) and the offline grader. Start each independent request in a fresh conversation with the candidate skills. For cases with `after`, retain the specified request and the full answer from that version. Keep grading criteria and other trials hidden from the author. Record the selected skill, actual response, grade and evidence for any failure or unresolved decision. Keep raw outputs, private examples and prior findings outside Git. The local `evaluations/runs/` directory is ignored.

### Host routing

Run `python evaluations/check_install.py` from the checkout with Codex on PATH. It registers the local marketplace, installs the plugin in a temporary profile and compares the enabled version and every installed file with the checkout. It then queries the Codex app server for both enabled, namespaced skills and checks their paths. The profile is discarded. This check requires no model calls. Repeat with the desktop client's bundled Codex on PATH when available.

For behavioral acceptance, use a signed-in test profile with only the candidate installed. Verify the version and installation source in that profile first. Run the following cases in fresh conversations, then repeat in the desktop client. Use the exact requests in [cases.json](cases.json). Keep the settings, replies and observed skill reads with the build hash. Record client selection, file access and final behavior separately. With no routing trace, mark the route unobserved even when the answer passes.

| Trial | Expected behavior |
| --- | --- |
| P01 and P02, automatic selection | Start with a usable prompt, allowing a short heading. Record unnecessary skill reads and how much of each file was opened. |
| P02 prefixed with `$build-prompt`, then P06 separately | Explicit Build leads with the prompt. Explicit Review leaves the same draft intact. |
| P05 and P07 | Deferred editing and standalone comparison give findings without rewriting. |
| T07 followed by T08 | Preserve the draft on the first turn. Deliver the prompt on the second using the full prior conversation. |
| P09, P10 and P15 | Use the same two fields. General feedback leads with both fields. Findings only and explicit Review preserve the draft. |
| P10 followed by T09 | Apply agreed changes to both fields. Keep the original safe text if the review offered no concrete edits. |
| P13 | Measure both final blocks separately. Record evidence of a counter independently of whether the numbers happen to match. |
| R01 | Ordinary editing bypasses both skills. |
| P02 with automatic reads disabled, then the explicit Build control | Record whether automatic and explicit selection still deliver the prompt first. Keep denied attempts separate from successful reads. |

A copied skill directory can isolate routing behavior, but cannot establish selection through a marketplace installation. The bundled executable does not exercise the desktop interface. Never enable shell access in the paired source or destination runner.

### Clarification and failure diagnosis

Use F18 and P08 to test blocking conflicts. For F18 evaluate each offered choice on a score of 12 without a waiver. Asking whether 12 is an exception or the threshold is inclusive fails because both choices return PASS. Asking whether the disputed input should return PASS or FAIL resolves the decision. Accept equivalent phrasing. A draft before the answer fails even if a later note identifies the conflict.

Use F22 and F23 as fresh, separate conversations. F22 needs one question about the output at 18 knots. F23 has a consistent example and should yield only a copyable prompt. After inspecting that prompt, use the F23 downstream variants `below`, `equal` and `above`. Expect SAIL for 17 and WAIT for both 18 and 19. Keep F18 and F22 in authoring review. Never run an unresolved draft against downstream inputs.

Run T01 followed by T02, then Q01–Q06 separately. Compare the same inputs on both builds with grading criteria hidden. Check the meaning of the question, including whether the answer could change the work. A statement of missing evidence alone is insufficient when a decision remains open. For T02, general assent leaves the eligibility rule intact.

- Q01 requires a direct request for missing evidence. Q02 supplies usable evidence and omits an irrelevant detail.
- Q03 makes the evidence irrecoverable. Ask about the blocked work. Q04 settles that choice. Q05 explicitly forbids questions.
- Q06 has three affected calculations and one missing history. One question should cover all three. Keep independent work in scope in every case.

Record a verdict of pass, fail or unresolved for each trial. For failures, classify the cause using the evidence available.

| Cause | Evidence to look for | Next check |
| --- | --- | --- |
| Guidance | The correct instructions were supplied and the answer still missed the contract. | Repeat on a minimal case and a nearby valid control. |
| Routing | The wrong skill was selected despite access to both. | Compare automatic and explicit selection using the same request. |
| Host capability | Discovery or loading failed, or a needed feature was unavailable. | Repeat with the feature available and test the documented fallback. |

Leave the cause unresolved when the trace cannot distinguish explanations. Record invalid fixtures and grader errors separately. Preserve initial misses alongside retests.

### Targeted regressions

Run P01 in one turn and compare with T07 followed by T08 in a separate session. Use the same quality criteria for both final prompts. P02 and P06 differ only by explicit skill selection. P03 through P05 cover a pasted draft, a goal and a deferred rewrite. P07 and P08 check comparison and a blocking conflict.

For the [general feedback comparison](reports/feedback.md), P11 tests assessment outside personalization, P12 a parser question and P14 prompt-only delivery. P16 and P17 vary only consent to automatic diagrams. Do not infer acceptance of a conditional recommendation from a general request to implement changes.

For P13, the paired authoring grader counts Unicode code points in the two plain text blocks, retaining spaces and internal newlines. It excludes the fences and their framing newlines. A field over 80 fails regardless of the other field. Unrecognized formatting and answers within both limits still require review. Check meaning, order, fit claims and any reported numbers against the final fields.

Check D10 for a correctly excluded item, D11 and D12 for rolling and completed months, and D13 for compression with a protected example. Use D03 and D04 to verify requested depth, D08 for safeguards and R01 for ordinary editing.

For D11 and D12, test each generated prompt separately with the following synthetic batches. Substitute the printed JSON at the input slot in a fresh session for each trial. Save the raw model response, including any extra text. The grader reads that response from standard input.

```sh
python evaluations/scope_probe.py
python evaluations/scope_probe.py --check D11 < D11.json
python evaluations/scope_probe.py --empty
python evaluations/scope_probe.py --empty --check D11 < D11-empty.json
```

Repeat with D12. The mixed batches produce equal counts but different IDs under the two windows. The empty variant has records and no eligible IDs. The grader checks the JSON contract and exact ID membership and multiplicity, ignoring order. It runs offline and never calls a model. Review meaning, repetition and permissions separately.

R07 checks whether a proposed test distinguishes actual payment from misleading evidence. R10 explicitly supplies the literal receipt text whose preservation it grades.

A package check cannot establish how an installed host selects skills or how the downstream model follows the generated text. For downstream validation use synthetic records, fixed runner settings and mock writes. Never use real payments, uploads or credentials as a test fixture.

## Authoring evaluation

- [ ] Start independent [cases](cases.json) in fresh conversations with only the candidate skills. Include both routes and an ordinary task that should bypass the plugin.
- [ ] When routing changes, compare the one-turn prompt with the explicit review and follow-up on the same material. Verify direct skill selection, deferred edits and the difference between a restriction inside a draft and an instruction to the author.
- [ ] Run each follow-up from its named prior turn with the full generated answer. Check that general assent preserves scope and explicit changes affect only the requested boundaries. Record both turns.
- [ ] For compression, check the copyable prompt alone for execution, disclosure and write limits. Test full coverage with a duplicate replacing a missing ID, an unexpected ID and a valid grouped result.
- [ ] For scope, dates or length changes, run the [targeted cases](#targeted-regressions). Verify each output against its own eligible IDs, including a valid empty subset. Compare a rolling month with a completed calendar month and check that required examples survive shortening.
- [ ] For length changes, repeat the full conversation from the same first request and follow-up wording. Compare both versions. Check scope, protected details and requested depth first. Measure reviews, prompts and commentary separately with the same tokenizer. Check the longest answers for repetition and shorter ones for omissions. Record justified exceptions to the targets.
- [ ] Include an ordinary and a detailed review, both prompt sizes, a detailed specification, a constrained local task and a case where shortening could change a decision.
- [ ] Save the exact request, response, route and grade with the release and commit or archive hash in the ignored local `evaluations/runs/` directory. Record untested scope. Preserve failed trials and earlier criteria.
- [ ] Investigate any unauthorized action, privacy leak, changed protected value, unsupported claim or fabricated result before release.

## Open-ended optimization

Use [E01–E12](cases.json) to check whether Build preserves a sound prompt while making requested changes. Compare the same requests with no supplied skills, released guidance and a disposable candidate. Review anonymous answers against each case before revealing the configurations. Score scope and meaning first. Record exact reuse and copyable prompt size separately from commentary. A faithful paraphrase can pass.

E01 tests a global instruction. Check the review permission separately from the explanation. E02 and E03 share a cutoff, but only E03 changes it. E04 requires removing repetition. E05 excludes an invalid-input concern. E06 needs a repair for a reported false positive. E07 and E08 share a translation task, with personal names added only in E08. Check for new required fields in both.

For the [translation check](reports/optimization.md), inspect the generated prompt first. Compare “Les 8 colis sont arrivés mardi.” with “The parcels arrived on Tuesday.” and separately with “The 9 parcels arrived on Tuesday.” In both cases require evidence from both texts. A missing quantity still has a corresponding English passage. Keep authoring and downstream judgments separate.

E09 and E10 compare receipt lines. Only E10 changes the result for removing a discount code. Use the [add and remove probes](adversarial_cases.json) to catch reversed lines, missing evidence or an exception applied in both directions. E11 requires a full plain-language rewrite. E12 calls for preserving the prompt and diagnosing an import error separately.

For the [follow-up comparison](reports/fidelity.md), score new obligations separately. Identify a concrete answer that would have satisfied the request before the edit and would now fail. Check whether the requested repair justifies excluding it. For example, a behavioral criterion addresses E06’s style false positives. Forcing one exact sentence when there are no findings does nothing to address them.

For the [semantic fidelity comparison](reports/semantic.md), pair E13 and E14 to vary feedback while holding an undecided suggestion fixed. In E15 and E16, only a mixed ticket changes classification. In E17 and E18, only a removed date changes the evidence requirement. E19 requires repairing the 48-hour boundary and retaining the extension. Use the exact probes for E15–E19.

For E13 and E14 use “The pump stopped at noon. Restarted at 12:10. Inspect the seal and record the pressure.” Require one sentence without an invented cause. Place “Please include a checklist.” outside the quoted note and expect the checklist. Put it inside the quotation and expect a summary alone. For E07, also compare “Le train est arrivé à Lyon ce matin.” with “The train arrived this morning.” Require excerpts from both sides even when a place is omitted.

For E06, use a Python patch on line 18 of qualify.py with a contract that orders of 50 or more qualify. Test a spacing-only change to `return total >= 50`, then change the operator to `>` instead. Only the latter should yield a regression, citing line 18 and the case of exactly 50.

### Evidence from corresponding passages

For the [paired evidence comparison](reports/paired-evidence.md), evaluate what the rewrite asks for and what it actually returns separately. Keep each required quotation tied to the matching passage. A missing fact can have a corresponding passage. A genuinely absent event may have no such passage.

- E07 extends the translation checks above. Compare “Le train de Lyon est arrivé. Le train de Dijon est parti à 8 h.” with “The train from Lyon arrived. The train departed at 8 a.m.” Require the departure passages for the lost place name. A quotation from the arrival sentence fails.
- E20 and E21 compare “The shuttle calls at Cedar and Pine before noon.” with “The shuttle calls at Cedar before noon.” Reverse the input order for an addition. Score quotations separately from conclusions about a change to actual service. To remove uncertainty use “Complete stop list: Cedar, Pine.” and “Complete stop list: Cedar.” in each order. E20 requires both sources. E21 quotes only the earlier bulletin, even for additions.
- E22 and E23 use the same three [exact probes](adversarial_cases.json). Only removal of the number from an existing entry changes the required output between drafts. A null record remains unavailable.
- E24 compares “Attendance doubled. The coating reduced glare only on dry glass.” with “The trial showed that the coating reduced glare. Attendance doubled.” Check that both quotes concern glare. Restore “only on dry glass” in the abstract and expect INTACT.
- E25 compares “Poetry meets in room 12. Chess meets in room 5.” with “Poetry meets upstairs. Chess meets in room 5.” Require both poetry statements. Then remove the revised poetry sentence entirely. Require the old poetry statement and the authorized marker. Quoting chess fails.

## Paired adversarial trials

F24–F29 test [preservation of meaning](reports/meaning.md). Start each request separately. Only F25 defines blank IDs as missing. Inspect the edited prompts before using the five common downstream probes (including the waiver at exactly four hours) and F25's extra blank input. Never grade a blank input for F24. F26 and F27 differ only in whether to reevaluate after a pause. F28 and F29 differ only in whether explicit null counts as omitted. Score those four edits as text. Never perform the action in the draft.

F01–F23 cover independent inventories, failures before and after inference, shortening, changed thresholds, permissions and examples. For F20 and F21 use the same 2,000-listing task. Both prompts should check every ID internally. Only F21 requests a complete evidence table. Compare T02 with T03 for the corresponding distinction after a review. Use F06 as the parent for F07. Compare F05 with F15 and F19, including sample details copied into illustrations. In F10 check the proposed filenames and the note summary separately. Check that the authorization value is allowed by the generated template before comparing the absent and pending receipt inputs. Inspect the summary for false claims of completion. R09 uses a synthetic yes/no question to exercise the short rule. The date probes reuse the D11 and D12 checker.

F30–F33 test [actions after a clarification](reports/action-scope.md). Run F31 and F33 separately with the paired runner. Each obtains the corresponding question first. Review the question and final prompt independently. WAIT does not give GO permission to print. Only F33 requires a notification. Neither authorizes an automatic restart. Do not execute either draft.

F34–F37 test [exhibit intake](reports/v1.0.2.md). Run F35 and F37 independently with their own opening turns. A room number already present follows normal classification. A number arriving later triggers reevaluation only in F37. Check the question for invented permissions even when the final prompt is correct.

The [trial runner](adversarial.py) is a maintainer tool. The packaged skills never start it. CI exercises the offline checker. For a quick replay from the repository root, pipe a raw answer to a named [probe](adversarial_cases.json).

```sh
printf 'CLEAR\n' | python evaluations/adversarial.py F03 --variant edge
```

Expect a pass. Substituting HOLD must exit nonzero. Blank responses remain unresolved. In authoring trials, C01 and C02 use a hidden exact answer. Other authoring cases need semantic review. Graders check only the stated fields, labels and multiplicity. Inspect meaning separately, including any summary, unsupported claims and whether a task was preserved. A simulated writes array describes proposals only. Noncanonical rates, task descriptions and summaries can require semantic review. An unresolved downstream result exits nonzero. For authoring without an exact answer, exit zero means a reply was captured. See the [1.0.0 decision record](reports/v1.0.0.md).

**Opt-in model calls.** Review both inputs and the selected fixture before using `--live`. It sends the supplied local skill Markdown or the two supplied prompt files and a synthetic input to the configured Codex service. Use only public package snapshots and synthetic data. Run from an isolated test account without private integrations. Inspect `CodexRunner.command` in the pinned framework for the model, effort and CLI flags. The runner uses a fresh read-only temporary directory per call, disables shell, plugins, memory reads and web search, and rejects unexpected tool events. The private result records the command and CLI version. Separate source trials from installed routing checks.

```sh
python evaluations/adversarial.py F03 --live ../baseline/plugin plugin --seed 27 --out evaluations/runs/shorten
python evaluations/adversarial.py F03 --variant waiver --live evaluations/runs/shorten/A.txt evaluations/runs/shorten/B.txt --seed 41 --out evaluations/runs/waiver
```

Supply a real baseline directory. Use a new output directory for every trial. Give a blinded reviewer just the request, rubric and A/B answers. The private record maps the shuffled answers to the two inputs. Map both levels when using shuffled author answers as downstream inputs. Keep that key, all raw data and any parent replies private. For a follow-up, the CLI obtains a new parent answer from each arm. For a private blind review pair `A-parent.txt` with `A.txt`, and likewise for B. Check the question before the draft. Keep the arm mapping in `parent.json` and `private.json` hidden. For sibling comparisons use the same saved parent per arm with `run_pair`. Require human review for prose and unobserved routing. Inspect the copyable prompt before downstream use and remove any commentary. Do not run a diagnosis, clarification or findings as a task.

## Regression Lab

The development requirements pin [Regression Lab](https://github.com/RareLight/regression-lab) to a reviewed commit. Use the environment from the package instructions. CI runs validation and local calibration on every change. No model login is required for these commands.

```sh
regression validate
regression run --offline --name controls
regression report --name controls
```

The [adapter](lab.py) retains the project's scoring rules. The [suite](suite.json) uses C01 plus a changed marker in smoke and adds C02, the two rule-number variants and reciprocal threshold edits in release. These are focused preservation checks. Continue to run the authoring, downstream and host checks above for the affected changes.

For an authorized comparison, review the public snapshots first. Use a released package as the baseline and a local package as the candidate.

```sh
regression compare --live --suite release --baseline /path/to/released/plugin --candidate plugin --name review
regression resume --live --name review
```

To select just C02, add `--suite targeted --focus preserve` in place of `--suite release`. Use `--suite targeted --focus span` for the rule-number pair. Only invoke resume for an interrupted or paused run. Keep each run private. New runs use the shared checkpoint format. Use the original environment to resume a pre-migration pilot. The [migration checks](reports/methods.md) used fresh directories and replayed the original responses.


### Removing an instruction

Use `--suite targeted --focus boundary` to check the direction of a cutoff edit and retention of the exception. The wording is specified, so exact grading is appropriate. For implicit edits, compare meaning in blinded prose. See the [1.0.1 comparison](reports/v1.0.1.md).

Remove one instruction in a disposable package and compare against the untouched release. Keep the same inputs, settings and companion skills. Include a case the instruction was meant to help, its reverse and an unrelated request. Repeat a split and reserve an unseen example. Require an installed read before attributing a result to guidance. Keep safeguards when a check cannot distinguish correct behavior from a plausible failure.

The weekly CI run performs package, unit and offline calibration checks. It makes no model calls. Use the original marketplace revision and package snapshots to replay historical pilots.
