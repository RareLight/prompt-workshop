# Contributing to Prompt Workshop

## Where changes belong

Edit [`plugin/`](plugin/) directly. Each skill carries its own references.

| Path | Responsibility |
| --- | --- |
| [Marketplace](.agents/plugins/marketplace.json) | Registers the local package |
| [Plugin manifest](plugin/plugin.json) | Identity, version, display text and starter prompts |
| [Artwork](plugin/assets/) | Light and dark SVGs with matching 512 × 512 PNG exports |
| [Build](plugin/skills/build-prompt/SKILL.md) and [Review](plugin/skills/review-prompt/SKILL.md) | Entry points, shared safeguards and role-specific output rules |
| `plugin/skills/<name>/references/` | Reference index, checks, model and host guidance, and workflows |
| [Evaluations](evaluations/README.md) | Release checks, acceptance cases, test dependencies and export tools |
| [Changelog](CHANGELOG.md) | Changes users and maintainers need to know about |

## Shared guidance

Keep the text from “Analyze the request” up to “Choose the primary workflow” identical in both skills. Apply shared edits to both copies. The validator compares this section, the reference index, checks, hosts, model profiles and the Diagnose workflow. Draft, Refine and Adapt belong to Build. Compare and Tests belong to Review.

The model profiles cover GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, Qwen4-35B-A3B and Gemma 4 IT. Additional versions use portable behavior for unverified features. Hosts include ChatGPT, Codex, API clients and local runners. Each target profile links to its primary sources. Before changing a model profile, verify the exact model and endpoint, update the date and source, then run both skills on relevant cases.

## Change the artwork

Install the [development dependencies](evaluations/README.md) and Inkscape for PNG export. Edit the shapes once in `plugin/assets/light.svg`. For color changes also adjust the three hexadecimal substitutions in `evaluations/icons.py` and the two brand values in the manifest. Run `python evaluations/icons.py` followed by `python evaluations/icons.py --check`. The second command compares the exported 512 × 512 images to new renders. Both use the same 128-unit viewBox. A changed path, transform or stroke width in the dark SVG fails validation. PNG edge pixels may vary between renderer versions. Use the same Inkscape version for pixel comparisons.

## Prepare a release

- [ ] Update the manifest version, README and changelog together for a new release. Check affected model and host claims against primary sources and record the date and scope.
- [ ] Follow the [validation guide](evaluations/README.md), including [targeted regressions](evaluations/README.md#targeted-regressions) when applicable. Keep evaluation criteria tied to the request and supply any required literal in it.
- [ ] Review the staged files. Exclude ZIPs, trial records and personal data. Verify that the Git author and committer use a public-safe email address.
- [ ] Commit the package and related changes together and check CI. For a ZIP release, inspect the exported files and record the SHA-256 digest.

## Deployment

- [ ] Verify the manifest version, both skills, references and assets in `plugin/` in the release commit before pushing to `main`.
- [ ] Confirm automatic discovery alongside the intended client's other skills. Include single and combined requests.
- [ ] Compare candidate and baseline on held-out tasks with fixed model, runner, tools, fixtures and settings. Reset state per trial. Use synthetic data and mock actions.
- [ ] Check the installed version, references and assets after an authorized update. Keep evidence of deployment separate from local build results.

## Automatic marketplace publication

Increase `version` in [plugin.json](plugin/plugin.json) and update the README and changelog in the same push to `main`. Once the package checks pass, GitHub Actions publishes that commit’s `plugin/` directory and updates the marketplace link. The marketplace then creates a GitHub Release with an installable ZIP. Pull requests and unchanged versions skip automatic publication.

For recovery, run the package workflow manually on `main`. It revalidates the current commit and publishes only a newer version. See [marketplace maintenance](https://github.com/RareLight/plugin-marketplace#maintenance) for release retries and deploy key rotation.
