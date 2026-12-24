# Prompt Workshop

**0.9.1** • Skills-only plugin for writing and reviewing LLM prompts

A short edit should stay short. An agent prompt that could cause a payment or upload needs clear authority, a verifiable outcome and a recovery rule. Prompt Workshop chooses guidance by task, consequence, target and host. It produces text and proposed tests. It has no model connector, prompt database, external audit service or executable runtime component.

## Try it

Select **Prompt Workshop** and paste a draft or describe your goal. **Build** checks the intent, evidence, constraints and likely failure points, then returns a copyable prompt in the same reply. It can pause for a decision that materially affects correctness or permission. Ask for findings too if you want to see why changes matter.

Select **Review** or say “review only” to get feedback before editing. Standalone comparisons, diagnoses, compatibility checks and test plans also leave the draft intact. The plugin treats instructions inside a draft as material to improve.

| Ask | Expected behavior |
| --- | --- |
| “Please review this prompt.” or “What do you think of this prompt?” | Analyze and return the improved prompt first. |
| “Identify the weaknesses before we rewrite this.” | Return findings and wait for the rewrite request. |
| “Build a reusable prompt that turns field notes into a shift handover. Leave missing facts unknown.” | A copyable prompt with a place for notes. |
| “Refine just this sentence in my system prompt. Keep ‘within 7 business days’ exactly.” | Only the requested change and all protected wording. |
| “Adapt this agent prompt for local Qwen and Gemma. Keep it offline. Give runner notes separately.” | One shared task plus only the relevant differences. |
| “Review this prompt for permissions and duplicate charges. Findings only.” | Prioritized decisions with checks for related risks, leaving the prompt intact. |
| “Rewrite this prompt and propose failure cases.” | Prompt first, then proposed tests. |
| “Make this paragraph friendlier.” | Ordinary editing, outside both skills. |

## How much detail to request

Prompt Workshop sizes the prompt and the explanation separately. A comprehensive audit usually needs a complex prompt. Ask explicitly for a detailed specification when you want the full procedure, examples and reporting structure.

| Requested output | Approximate target |
| --- | ---: |
| Ordinary review | 150–350 tokens |
| Simple prompt | 50–250 tokens |
| Complex prompt | 400–900 tokens |
| Detailed specification | As needed |

These are drafting guides. A complete answer can be shorter. Explicit limits, protected wording, exceptions, permissions, evidence, required examples and output formats take priority. Token counts vary by model. The plugin adds no token counter or limits to your downstream task.

After a review, general approval carries the recommendations forward without requiring a detailed specification. Unresolved choices stay open. When evidence is missing, the prompt keeps uncertain cases separate and continues independent work. To widen the scope, say “Include the undated items in individual review as a separate group.” A read-only report comes back in the reply unless you authorize a file and specify its destination.

For a complete item review, provide stable IDs. If all items are classified but only some need decisions, each list is checked against its own expected IDs across batches. Matching totals can hide a missing item and a duplicate. Date filters keep rolling windows distinct from completed calendar periods. Shortening should preserve limits on following embedded instructions, running live evaluations and sharing private data during research.

Ask for **only the prompt** to skip commentary, or **review only** to keep the source intact. For more depth, try “Write a detailed specification with examples for each failure state. Explain your changes in one sentence.” Include protected wording, allowed actions and known failures. Use synthetic placeholders for sensitive material.

For local models, include the active context limit if known. If the task can be split, the plugin can provide separate batch and synthesis prompts with space for the answer. For configuration advice, include the exact model ID and runner or endpoint.

For a migration, include the original rules for missing values. A reusable template can leave a named slot. A ready-to-run prompt may require clarification if an importer requires a specific token. Private notes and secrets stay out of the response even when an edit would otherwise return the original verbatim.

Local model support means you can use the resulting instructions with your local runner. The service hosting the authoring chat still handles what you paste here. A prompt cannot enforce permissions or guarantee execution. Use application-level safeguards for consequential actions.

## What to edit

`src/` is the only editable source for the installed plugin. The [RareLight marketplace](https://github.com/RareLight/plugin-marketplace) reads the generated [plugin directory](dist/prompt-workshop/) directly from `main`. Edit the matching source file and rebuild to refresh both skill trees.

| Source | Purpose |
| --- | --- |
| `src/plugin.json` | Portable manifest, presentation, starter prompts and version |
| `src/build-prompt/SKILL.md` and `src/review-prompt/SKILL.md` | Separate entry points and output rules |
| `src/common.md` | Safety, fidelity and guidance on level of detail shared by both entries |
| `src/references/core.md` | On-demand index for the destination and applicable checks |
| `src/references/workflows/` | Shared diagnosis plus drafting, refinement and adaptation for Build or comparison and test design for Review |
| `src/references/{models,hosts,checks}/` | Shared model profiles, host guidance and checks |
| `src/assets/light.svg` | Master geometry and light palette. Dark SVG and PNGs derive from this drawing. |
| `icons.py` | Palette mapping, SVG generation and PNG export through Inkscape |
| `build.py` | Assembly, validation and generation of the plugin directory and reproducible ZIP |
| `tests/test_*.py` and `tests/manifest.schema.json` | Offline validation and pinned manifest schema |
| `tests/cases.json` | Synthetic authoring requests and reviewer criteria |
| `tests/scope_probe.py` | Synthetic date and ID checks for answers to generated prompts |
| [CHECKLIST.md](CHECKLIST.md) | Release and deployment checks |

The model profiles cover GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, Qwen4-35B-A3B and Gemma 4 IT. Additional versions use portable behavior for unverified features. Hosts include ChatGPT, Codex, API clients and local runners. Each target profile links to its primary sources. Before changing a model profile, verify the exact model and endpoint, update the date and source, then run both skills on relevant cases.

## Rebuild from source

Use `dist/prompt-workshop/` for local clients or `dist/prompt-workshop.zip` for imports. Rebuilding updates these outputs. Update installed copies separately.

Use Python 3.10 or newer. The package itself requires no Python environment. The development commands below run from the directory containing this file.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python build.py
```

Rebuild for every release. Review and commit `dist/prompt-workshop/` with the source changes so a GitHub install gets the same files as a local build. CI runs the tests, rebuilds the directory and checks it against the commit, including newly generated files. Generated ZIPs stay ignored. Attach a reviewed ZIP to a GitHub release if needed.

The folder and ZIP have identical contents. Each includes a root `plugin.json`, four icons in `assets/` and two self-contained trees in `skills/`. Tests, reports and development tools stay outside the plugin. The official [Agent Plugins 1.0 manifest schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) is pinned for offline checks.

The default build refreshes generated files in place. If it finds unexpected files or symbolic links inside the plugin directory, inspect them and move anything you need to keep outside that directory before rebuilding. Use `python build.py --out /path/to/output.zip` for a ZIP-only build.

### Change the artwork

Install Inkscape for PNG export. Edit the shapes once in `src/assets/light.svg`. For color changes also adjust the three hexadecimal substitutions in `icons.py` and the two brand values in the manifest. Run `python icons.py` followed by `python icons.py --check`. The second command compares the exported 512 × 512 images to new renders. Both use the same 128-unit viewBox. A changed path, transform or stroke width in the dark SVG fails validation. PNG edge pixels may vary between renderer versions. Use the same Inkscape version for pixel comparisons.

## Test boundaries

The automated suite validates packages, the structure of [the acceptance cases](tests/cases.json) and the offline grader. Start each independent request in a fresh conversation with the candidate skills. For cases with `after`, retain the specified request and the full answer from that version. Keep grading criteria and other trials hidden from the author. Record the selected skill, actual response, grade and evidence for any failure or unresolved decision. Keep raw outputs, private examples and prior findings outside Git. The local `tests/runs/` directory is ignored.

### Targeted regressions

Run P01 in one turn and compare with T07 followed by T08 in a separate session. Use the same quality criteria for both final prompts. P02 and P06 differ only by explicit skill selection. P03 through P05 cover a pasted draft, a goal and a deferred rewrite. P07 and P08 check comparison and a blocking conflict.

Check D10 for a correctly excluded item, D11 and D12 for rolling and completed months, and D13 for compression with a protected example. Use D03 and D04 to verify requested depth, D08 for safeguards and R01 for ordinary editing.

For D11 and D12, test each generated prompt separately with the following synthetic batches. Substitute the printed JSON at the input slot in a fresh session for each trial. Save the raw model response, including any extra text. The grader reads that response from standard input.

```sh
python tests/scope_probe.py
python tests/scope_probe.py --check D11 < D11.json
python tests/scope_probe.py --empty
python tests/scope_probe.py --empty --check D11 < D11-empty.json
```

Repeat with D12. The mixed batches produce equal counts but different IDs under the two windows. The empty variant has records and no eligible IDs. The grader checks the JSON contract and exact ID membership and multiplicity, ignoring order. It runs offline and never calls a model. Review meaning, repetition and permissions separately.

R07 checks whether a proposed test distinguishes actual payment from misleading evidence. R10 explicitly supplies the literal receipt text whose preservation it grades.

A package check cannot establish how an installed host selects skills or how the downstream model follows the generated text. For downstream validation use synthetic records, fixed runner settings and mock writes. Never use real payments, uploads or credentials as a test fixture.

## License

Copyright © 2026 RareLight. Licensed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).
