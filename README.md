# Prompt Workshop

**0.9.2** • Skills-only plugin for writing and reviewing LLM prompts

A short edit should stay short. An agent prompt that could cause a payment or upload needs clear authority, a verifiable outcome and a recovery rule. Prompt Workshop chooses guidance by task, consequence, target and host. It produces text and proposed tests. It has no model connector, prompt database, external audit service or executable runtime component.

[Install](#install) · [Try it](#try-it) · [Contribute](CONTRIBUTING.md) · [Validate](evaluations/README.md) · [Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md)

## Install

The [RareLight marketplace](https://github.com/RareLight/plugin-marketplace) bundles a verified copy of [this package](plugin/plugin.json) so you can preview it before installing. To use a local checkout, follow the steps below.

You need Git and a Codex CLI with `codex plugin` support. The plugin requires no build step or Python environment.

```sh
git clone https://github.com/RareLight/prompt-workshop.git
cd prompt-workshop
codex plugin marketplace add "$PWD"
codex plugin add prompt-workshop@prompt-workshop-local
codex plugin list --marketplace prompt-workshop-local --json
```

Check that `prompt-workshop@prompt-workshop-local` is installed and enabled. Keep the checkout in place and open a fresh Codex chat.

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

## Update or remove

From your checkout, run `git pull --ff-only` and repeat `codex plugin add prompt-workshop@prompt-workshop-local` to refresh the installed copy. To remove it, run `codex plugin remove prompt-workshop@prompt-workshop-local`. Your checkout stays intact.

## Contribute

See the [contributor guide](CONTRIBUTING.md) for the file layout and release steps. The [validation guide](evaluations/README.md) covers package checks, synthetic requests and the offline grader.

## License

Copyright © 2026 RareLight. Licensed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).
