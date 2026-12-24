# Qwen locally

Checked 2026-12-23 • `Qwen/Qwen4-35B-A3B` • Reference tokenizer and supported serving integrations

For Qwen in general, use plain task text with an explicit evidence rule, missing value and compact output format. Try a short contrast when similar fields are confused. Keep the source in a clearly distinct input. If the service formats chat, send ordinary messages. Avoid manually inserting control tokens or applying two templates.

**This checkpoint only** • Use its matching tokenizer. A compatibility Jinja template can produce the same rendered string with different token IDs. A literal tag in user content may remain ordinary text. The reference supports `reasoning_effort` values `off`, `low`, `high` (default), `xhigh`. The default is `preserve_thinking=True`. Verify support and parameter names for the actual runner. Never paste hidden reasoning into a message or transplant Gemma history rules.

For explicit sampling advice only, the model card's starting values are below. Keep these settings outside the prompt. Compare with the current baseline before proposing a switch.

| Mode | Temperature | top_p | top_k | min_p | Presence penalty | Repetition penalty |
| --- | --- | --- | --- | --- | --- | --- |
| Thinking | 1.0 | 0.95 | 20 | 0.0 | 0.0 | 1.0 |
| Off | 0.7 | 0.80 | 20 | 0.0 | 1.5 | 1.0 |

**Probe** • A printed subtotal with a cropped grand total should leave the total unknown. An unspecified Qwen runner should receive portable wording without assumed flags.

[Model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Reference tokenizer](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README-tokenizer.md)
