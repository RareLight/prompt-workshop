# Prompt Workshop

Prompt Workshop is a plugin for ChatGPT and Codex. It helps you write a reusable prompt, improve one you already use or figure out why you’re getting unexpected results. Start with a draft, a description of what you want, or a couple of examples of what worked and what didn’t.

**Build** gives you a prompt you can copy. **Review** helps you decide what to change. Both can suggest tests. You run the finished prompt in the model or application you’re using.

[Version 1.0.4](https://github.com/RareLight/plugin-marketplace/releases/tag/prompt-workshop-v1.0.4) · [Download ZIP](https://github.com/RareLight/plugin-marketplace/releases/download/prompt-workshop-v1.0.4/prompt-workshop-v1.0.4.zip) · [Install](#install) · [Evaluation results](evaluations/reports/feedback.md)

## Try it

> Here are two shift reports. The first one is much closer to what I want. Can you turn that into a prompt I can reuse with my own notes? If nobody’s been assigned a task, leave the owner blank.

Already have a draft? Paste it and say what needs to stay the same.

> This prompt has gotten pretty long. Can we shorten it without losing the waiver? Keep “within 7 business days” exactly as written. Just give me the revised prompt.

**“Please review this prompt” generally gets you a rewrite.** Say “review only” if you want to discuss the recommendations first. A specific question like “Will this work with my parser?” also leaves the draft intact.

| What you want | What to ask for | Codex selector |
| --- | --- | --- |
| A new or revised prompt | “Keep the examples and change only the instructions.” | [Build](plugin/skills/build-prompt/SKILL.md) · `$build-prompt` |
| Feedback before editing | “What am I missing? Hold off on rewriting it.” | [Review](plugin/skills/review-prompt/SKILL.md) · `$review-prompt` |
| A comparison or test plan | “Where would these two prompts give different answers? Give me a few test cases.” | `$review-prompt` |

## Working with examples and failures

> The input says 009. The model’s reply says 009. The imported record says 9. Is there anything I should change in the prompt?

In this case, check how the importer handles leading zeros. When you can, include a small, anonymized input, the raw reply, the result you saw and what you expected. That makes it easier to identify where things changed.

For a local model, include the model ID, runner and context limit if you know them. If the input won’t fit, ask for separate prompts to process batches and combine the results. Your chat provider still handles what you paste here.

For a fair comparison, give each version the same examples in a fresh chat, profile and workspace. Include the same project instructions in both if they matter. Compare the replies as well as the wording.

## How much detail to request

Ask for “prompt only” to skip the explanation. For a detailed specification, describe the output format, exceptions, actions the agent may take and what to do if information is missing. Enforce permissions in the application as well.

General feedback includes brief findings after the revised prompt. If you’re editing two ChatGPT personalization fields, Build returns each separately and checks each length locally when possible. It labels estimates.

“Apply the recommendations” makes the agreed changes and leaves open questions alone. If there’s no concrete edit, Build returns the original text when safe.

## Install

For ChatGPT, see the [RareLight marketplace](https://github.com/RareLight/plugin-marketplace#chatgpt-desktop). For Codex, use Git and a CLI with `codex plugin` support. The plugin needs no separate runtime.

### Published version

If you’ve already added the RareLight marketplace, start with the second line.

```sh
codex plugin marketplace add RareLight/plugin-marketplace
codex plugin add prompt-workshop@rarelight
codex plugin list --marketplace rarelight --json
```

Check that Prompt Workshop is enabled and open a new chat.

### Local development

To test local changes, register your source checkout separately. Keep it in place or register its new path if you move it.

```sh
git clone https://github.com/RareLight/prompt-workshop.git
cd prompt-workshop
codex plugin marketplace add "$PWD"
codex plugin add prompt-workshop@prompt-workshop-local
codex plugin list --marketplace prompt-workshop-local --json
```

## Update or remove

To update, run `codex plugin marketplace upgrade rarelight` or, in a local checkout, `git pull --ff-only`. Repeat the corresponding `codex plugin add` command and open a new chat.

To remove the plugin, run `codex plugin remove prompt-workshop@rarelight` or `codex plugin remove prompt-workshop@prompt-workshop-local`. You can remove the local registration with `codex plugin marketplace remove prompt-workshop-local`. Your checkout stays in place.

## Contribute

[Contributing](CONTRIBUTING.md) · [Testing](evaluations/README.md) · [Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md)

## License

Copyright © 2026 RareLight. [GNU AGPL v3 only](LICENSE).
