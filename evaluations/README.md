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
