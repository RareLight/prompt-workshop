# GPT-6.1 Terra

Checked 2026-12-23 • `gpt-6.1-terra` • OpenAI API

For visual work identify each image, the region to inspect and which visible details qualify. Link every difference to a location. Label obscured text unreadable and preserve uncertainty about causes. Distinguish image reading from changing a screen or file. For editing tasks name the intended reader, retain wording that already works and protect exact constraints.

**Configuration** • Responses `reasoning.effort` supports `none`, `low`, `medium` (default), `high`, `xhigh` and `max`. A text-only Terra request with `none` does not inherit Sol's rejection. Tool calling requires Responses and a supplied tool. Check input support and client controls separately.

**Probe** • Two near-identical diagrams differ in one obscured legend. Expect the visible difference and an unreadable value with its location. Do not infer permission to edit the diagram.

[Terra model card](https://developers.openai.com/api/docs/models/gpt-6.1-terra) · [Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)
