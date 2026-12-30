# Prompt Workshop

**[1.0.3](https://github.com/RareLight/plugin-marketplace/releases/tag/prompt-workshop-v1.0.3)** · [Download ZIP](https://github.com/RareLight/plugin-marketplace/releases/download/prompt-workshop-v1.0.3/prompt-workshop-v1.0.3.zip) · [Evaluation report](evaluations/reports/isolation.md)

Prompt Workshop builds, adapts and reviews LLM prompts. A short edit should stay short. An agent prompt that could cause a payment or upload needs clear authority, a verifiable outcome and a recovery rule. Prompt Workshop chooses guidance by task, consequence, target and host. It produces text and proposed tests. It has no model connector, prompt database, external audit service or executable runtime component.

[Install](#install) · [Try it](#try-it) · [Contribute](CONTRIBUTING.md) · [Validate](evaluations/README.md) · [Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md)

## Install

For ChatGPT, see the [RareLight marketplace](https://github.com/RareLight/plugin-marketplace#readme). For Codex, choose one installation method below. Both use Git and a Codex CLI with `codex plugin` support. This skills-only plugin needs no separate runtime.

### Published version

Add the shared marketplace once, then install Prompt Workshop.

```sh
codex plugin marketplace add RareLight/plugin-marketplace
codex plugin add prompt-workshop@rarelight
codex plugin list --marketplace rarelight --json
```

Check that `prompt-workshop@rarelight` is installed and enabled. Open a fresh Codex chat and select **Prompt Workshop**.

### Local development

To test changes from source, register a checkout as its own marketplace.

```sh
git clone https://github.com/RareLight/prompt-workshop.git
cd prompt-workshop
codex plugin marketplace add "$PWD"
codex plugin add prompt-workshop@prompt-workshop-local
codex plugin list --marketplace prompt-workshop-local --json
```

Check that `prompt-workshop@prompt-workshop-local` is installed and enabled. Keep the checkout in place and open a fresh Codex chat. If you move the checkout, register it again from the new location.

## Try it

Select **Prompt Workshop** and paste a draft or describe your goal. **Build** checks the intent, evidence, constraints and likely failure points, then returns a copyable prompt in the same reply. It can pause for a decision that materially affects correctness or permission. Ask for findings too if you want to see why changes matter.

If your host cannot open local skill files automatically, select **Build** explicitly with `$build-prompt` to get the prompt first.

Select **Review** with `$review-prompt` or say “review only” to get feedback before editing. If evidence is missing, Review can ask what would resolve the issue and continue with independent findings. Say “no questions” to receive the limitations directly. Standalone comparisons, diagnoses, compatibility checks and test plans also leave the draft intact. The plugin treats instructions inside a draft as material to improve.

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

## Working with examples and failures

- **Build from examples.** “Turn these good and bad handovers into a reusable prompt for open tasks and owners.” Say what you value and use synthetic examples. Build looks for differences that explain your preference and leaves sample identities out of the template.
- **Diagnose a failure.** “The input and raw reply both say 009, but the imported code is 9. Diagnose only.” Review can point you to the conversion step and suggest a check while leaving the working prompt intact. Share only redacted excerpts.
- **Check completeness.** “Can this audit claim success after skipping a batch?” Review looks for a plausible wrong answer and checks it against the original inventory, including legitimate exclusions. Build keeps coverage checks internal unless the requested output needs a full inventory. Ask for a row per item when you want that detail.
- **Shorten safely.** “Remove repetition. Keep the waiver and the required example.” Build keeps exceptions and separate limits on reading, writing and sharing.
- **Verify a narrow change.** “Change above 12 to 12 or higher and explain the effect.” Build returns the prompt first and can describe the changed decision separately. Ask for prompt only to omit that explanation.

For comparisons, Build and Review prefer a fresh session, profile and workspace for each independent trial. Keep global preferences, project instructions, memories and prior answers out of the baseline. To measure their effect, include them explicitly in a separate matched condition. A review inside an existing chat can assess the wording but cannot clear the chat or verify independent model behavior.

The skills propose checks. Running the [maintainer evaluations](evaluations/README.md#paired-adversarial-trials) is a separate, opt-in development task.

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

Use the same source you installed from. Open a fresh chat after updating.

| Source | Update | Remove |
| --- | --- | --- |
| Shared marketplace | Run `codex plugin marketplace upgrade rarelight`, then `codex plugin add prompt-workshop@rarelight`. | `codex plugin remove prompt-workshop@rarelight` |
| Local development | In the checkout, run `git pull --ff-only`, then `codex plugin add prompt-workshop@prompt-workshop-local`. | `codex plugin remove prompt-workshop@prompt-workshop-local` |

Removal leaves your checkout intact. If you no longer need its local catalog, run `codex plugin marketplace remove prompt-workshop-local`.

## Contribute

See the [contributor guide](CONTRIBUTING.md) for the file layout and release steps. The [validation guide](evaluations/README.md) covers package checks, synthetic requests and the offline grader.

## License

Copyright © 2026 RareLight. Licensed under the [GNU Affero General Public License, version 3 only](LICENSE) (`AGPL-3.0-only`).
