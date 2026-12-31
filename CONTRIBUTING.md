# Contributing to Prompt Workshop

If a prompt didn’t work as expected, start with a small example we can reproduce. Use made-up data and show what you wanted the model to do.

## Where changes belong

Edit [the source package](plugin/). The [local marketplace](.agents/plugins/marketplace.json) points to it. The [manifest](plugin/plugin.json) defines the version, display text and starter prompts.

- [Build](plugin/skills/build-prompt/SKILL.md) owns Draft, Refine and Adapt.
- [Review](plugin/skills/review-prompt/SKILL.md) owns Compare and Tests.
- Both skills carry their own `references/` directory and share Diagnose.

## Shared guidance

Edit both copies from “Analyze the request” up to “Choose the primary workflow”. The validator checks that this text, the reference index, checks, hosts, model profiles and Diagnose match.

Profiles cover GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, Qwen4-35B-A3B and Gemma 4 IT across ChatGPT, Codex, API clients and local runners. Use portable instructions for unverified features. Before changing a profile, verify the exact model and endpoint against primary sources, update the links and date, and test both skills.

## Change the artwork

Install the [development dependencies](evaluations/README.md) and Inkscape. Edit [light.svg](plugin/assets/light.svg). For color changes, update the three substitutions in [icons.py](evaluations/icons.py) and both brand colors in the manifest.

```sh
python evaluations/icons.py
python evaluations/icons.py --check
```

Keep the 128-unit viewBox, paths, transforms and stroke widths identical in both SVGs. Use the same Inkscape version to compare 512 × 512 PNGs. Edge pixels can vary.

## Prepare a release

- [ ] Update the manifest version, README and [changelog](CHANGELOG.md) together. Record the scope and date of model and host checks.
- [ ] Follow the [validation guide](evaluations/README.md) and run [targeted regressions](evaluations/README.md#targeted-regressions) where relevant. Put required wording in the request and score only what it asks for.
- [ ] Compare versions on held-out cases. Keep model, runner, tools, fixtures and settings fixed. Reset each trial. Use synthetic inputs and mock actions.
- [ ] Check staged files for ZIPs, trial records and private data. Check both Git email addresses are safe to publish.

## Deployment

- [ ] Commit related changes together. Before pushing to `main`, check the committed manifest, skills, references and assets. Check CI after pushing.
- [ ] For a ZIP release, inspect the export and record its SHA-256 digest.
- [ ] After an authorized update, verify the installed version, references and assets. Test automatic selection alongside other skills with single and combined requests. Record deployment results separately from local checks.

## Automatic marketplace publication

When a higher version passes checks on `main`, GitHub Actions copies that commit’s `plugin/` directory to the marketplace and updates the version link. The marketplace publishes a GitHub Release with an installable ZIP. Pull requests and unchanged versions skip publication.

If publication fails, rerun the package workflow on `main`. It rechecks the current commit and publishes only a newer version. See [marketplace maintenance](https://github.com/RareLight/plugin-marketplace#maintenance) for ZIP retries and deploy key rotation.
