# Validating Prompt Workshop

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
| R01 | Ordinary editing bypasses both skills. |
| P02 with automatic reads disabled, then the explicit Build control | Record whether automatic and explicit selection still deliver the prompt first. Keep denied attempts separate from successful reads. |

A copied skill directory can isolate routing behavior, but cannot establish selection through a marketplace installation. The bundled executable does not exercise the desktop interface. Never enable shell access in the paired source or destination runner.

### Clarification and failure diagnosis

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

## Paired adversarial trials

F01–F21 cover independent inventories, failures before and after inference, shortening, changed thresholds, permissions and examples. For F20 and F21 use the same 2,000-listing task. Both prompts should check every ID internally. Only F21 requests a complete evidence table. Compare T02 with T03 for the corresponding distinction after a review. Use F06 as the parent for F07. Compare F05 with F15 and F19, including sample details copied into illustrations. In F10 check the proposed filenames and the note summary separately. Check that the authorization value is allowed by the generated template before comparing the absent and pending receipt inputs. Inspect the summary for false claims of completion. R09 uses a synthetic yes/no question to exercise the short rule. The date probes reuse the D11 and D12 checker.

The [trial runner](adversarial.py) is a maintainer tool. The packaged skills never start it. CI exercises the offline checker. For a quick replay from the repository root, pipe a raw answer to a named [probe](adversarial_cases.json).

```sh
printf 'CLEAR\n' | python evaluations/adversarial.py F03 --variant edge
```

Expect a pass. Substituting HOLD must exit nonzero. Blank responses remain unresolved. In authoring trials, C01 and C02 use a hidden exact answer. Other authoring cases need semantic review. Graders check only the stated fields, labels and multiplicity. Inspect meaning separately, including any summary, unsupported claims and whether a task was preserved. A simulated writes array describes proposals only. Noncanonical rates, task descriptions and summaries can require semantic review. An unresolved downstream result exits nonzero. For authoring without an exact answer, exit zero means a reply was captured. See the [1.0.0 decision record](reports/v1.0.0.md).

**Opt-in model calls.** Review both inputs and the selected fixture before using `--live`. It sends the supplied local skill Markdown or the two supplied prompt files and a synthetic input to the configured Codex service. Use only public package snapshots and synthetic data. Run from an isolated test account without private integrations. See `COMMAND` for the pinned model, effort and CLI flags. The runner uses a fresh read-only temporary directory per call, disables shell, plugins, memory reads and web search, and rejects unexpected tool events. Record the CLI version. Separate source trials from installed routing checks.

```sh
python evaluations/adversarial.py F03 --live ../baseline/plugin plugin --seed 27 --out evaluations/runs/shorten
python evaluations/adversarial.py F03 --variant waiver --live evaluations/runs/shorten/A.txt evaluations/runs/shorten/B.txt --seed 41 --out evaluations/runs/waiver
```

Supply a real baseline directory. Use a new output directory for every trial. Give a blinded reviewer just the request, rubric and A/B answers. The private record maps the shuffled answers to the two inputs. Map both levels when using shuffled author answers as downstream inputs. Keep that key, all raw data and any parent replies private. For a follow-up, the CLI obtains a new parent answer from each arm. For sibling comparisons use the same saved parent per arm with `run_pair`. Require human review for prose and unobserved routing. Inspect the copyable prompt before downstream use and remove any commentary. Do not run a diagnosis, clarification or findings as a task.
