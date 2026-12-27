# Gemma locally

Checked 2026-12-23 • Gemma 4 instruction-tuned variants • Reference chat format and Transformers

Write one bounded task with explicit evidence, output shape and missing-value behavior. For documents and images, refer to the relevant row, adjacent label or region. Default to plain labeled lines for a person reading extracted fields. Use structured output when requested or needed by the receiving application. Require visible support for each field and a clear unreadable result. When a required pair is incomplete, do not silently join fields across rows.

**Runner advice** • Use the matching Gemma 4 IT tokenizer or processor and template once. Gemma 4 supports a system turn. Gemma 3 formatting is incompatible. Keep template tokens out of the copied task. Where supported, control thinking via the template's `enable_thinking` option. Within a single turn spanning tool calls preserve required reasoning state between calls. Before the next user turn strip old thoughts and retain visible history. Keep private reasoning out of user text. Verify the runner handles these boundaries.

Place the image before text in the same message. Verify vision support. For OCR, keep native detail or use a higher supported visual token budget if resources permit. A sharper crop can help. Extra budget cannot recover invisible pixels. If asked about sampling, the publisher suggests temperature 1.0, top_p 0.95 and top_k 64 as a starting point.

**Probe** • A tool loop followed by a fresh user message must retain same-turn continuity and exclude old thoughts. An unreadable figure stays unknown.

[Best practices](https://gemma.ai/get-started/best-practices/) · [Gemma 4 template](https://gemma.ai/get-started/prompt-formatting/#gemma-4) · [Turn handling](https://gemma.ai/get-started/capabilities/thinking/)
