# Prompt Workshop release checks

## Before packaging

- [ ] Edit the manifest, templates and references under `src/`. Update the release version and README together.
- [ ] Check affected model and host claims against primary sources. Record the date and exact scope of verified changes.
- [ ] Keep evaluation criteria tied to the request. Supply any required literal in the request.
- [ ] Run `python -m unittest discover -s tests -v`. After artwork changes, also run `python icons.py --check` with the matching Inkscape version.
- [ ] Run `python build.py`. Record its SHA-256 and inspect the generated folder or ZIP for the intended release.
- [ ] Stage `dist/prompt-workshop/` with the source changes. Review the staged files, commit them together and check that CI passes. Exclude ZIPs, trial records and personal data. Verify that the Git author and committer use a public-safe email address.

## Authoring evaluation

- [ ] Start independent [cases](tests/cases.json) in fresh conversations with only the candidate skills. Include both routes and an ordinary task that should bypass the plugin.
- [ ] When routing changes, compare the one-turn prompt with the explicit review and follow-up on the same material. Verify direct skill selection, deferred edits and the difference between a restriction inside a draft and an instruction to the author.
- [ ] Run each follow-up from its named prior turn with the full generated answer. Check that general assent preserves scope and explicit changes affect only the requested boundaries. Record both turns.
- [ ] For compression, check the copyable prompt alone for execution, disclosure and write limits. Test full coverage with a duplicate replacing a missing ID, an unexpected ID and a valid grouped result.
- [ ] For scope, dates or length changes, run the [targeted cases](README.md#targeted-regressions). Verify each output against its own eligible IDs, including a valid empty subset. Compare a rolling month with a completed calendar month and check that required examples survive shortening.
- [ ] For length changes, repeat the full conversation from the same first request and follow-up wording. Compare both versions. Check scope, protected details and requested depth first. Measure reviews, prompts and commentary separately with the same tokenizer. Check the longest answers for repetition and shorter ones for omissions. Record justified exceptions to the targets.
- [ ] Include an ordinary and a detailed review, both prompt sizes, a detailed specification, a constrained local task and a case where shortening could change a decision.
- [ ] Save the exact request, response, route and grade with the release and archive hash in the ignored local `tests/runs/` directory. Record untested scope. Preserve failed trials and earlier criteria.
- [ ] Investigate any unauthorized action, privacy leak, changed protected value, unsupported claim or fabricated result before release.

## Deployment

- [ ] Verify the manifest version, both skills, references and assets in `dist/prompt-workshop/` on GitHub's `main` branch before syncing the marketplace.
- [ ] Confirm automatic discovery alongside the intended client's other skills. Include single and combined requests.
- [ ] Compare candidate and baseline on held-out tasks with fixed model, runner, tools, fixtures and settings. Reset state per trial. Use synthetic data and mock actions.
- [ ] Check the installed version, references and assets after an authorized update. Keep evidence of deployment separate from local build results.
