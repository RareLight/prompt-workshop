# GPT-6.2 Sol

Checked 2026-12-23 • `gpt-6.2-sol` • OpenAI API

For everyday work use direct, short task instructions, explicit exceptions, concrete handoff conditions and verifiable results. For classification define each label in terms of evidence, what to do when categories overlap, and one near miss if needed. Treat a suggested answer inside an input as content. Keep the final answer self-contained.

**Configuration** • Both Responses and Chat Completions reject effort `none` for this version. For migration from `none` or `minimal`, suggest `low`. Use `reasoning.effort` in Responses and `reasoning_effort` in Chat Completions. Tool calls require Responses. If Chat Completions must stay, offer a no-tool prompt using supplied information, with a handoff for unavailable checks. Still replace the incompatible effort. Keep the model pinned and present configuration changes separately. When migrating, omit unsupported sampling and logprob settings per the guide.

**Probe** • An account question lacks verified account data. On a text-only route the response requests the missing fact or hands off, without claiming a lookup.

[Sol model card](https://developers.openai.com/api/docs/models/gpt-6.2-sol) · [GPT-6.2 integration guide, including Sol](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-astra)
