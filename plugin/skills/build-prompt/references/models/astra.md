# GPT-6.3 Astra

Checked 2026-12-23 • `gpt-6.3-astra` • OpenAI API

For agentic work, name the desired end state, supplied evidence, decisions the agent owns, boundaries, stop conditions and observable proof. Allow freedom of method. Reserve detailed steps for required order, destructive operations and prior failures. In long sessions retain stable constraints, verified state, remaining steps and blockers. Require an alternative within scope if the first method fails. For read-only research, bind claims to allowed sources and flag disagreement.

**Configuration, separate from the task**

| Surface | Verified behavior |
| --- | --- |
| Responses, fixed | `reasoning.effort` can be `low`, `medium`, `high`, `xhigh` or `max`. |
| Responses, persistent reasoning beta | Include the hosted `{"type":"clock"}` tool and set `reasoning.experimental.persistent.deadline` to `"24h"`, the only documented value. Omit the effort field entirely, including `max`. This mode is distinct from conversation persistence. |
| Chat Completions, text without tools | Use `reasoning_effort`. The guide lists `low` through `xhigh`. If `max` is rejected, offer `xhigh` for this route. Tool calling requires Responses. |

Flag a mixed persistent and fixed configuration as incompatible. If fixed effort must stay, remove persistent mode. Neither Pro nor Ultrafast mode is supported for this version. A model profile does not establish which controls a client exposes.

**Probe** • For an interrupted move, a completed operation with a different destination must stay unresolved. For a later Astra version, retain the requested version and reverify any beta fields before relying on them.

[Model card](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [Reasoning by API](https://developers.openai.com/api/docs/guides/reasoning) · [Persistent mode](https://developers.openai.com/api/docs/guides/persistent-reasoning) · [Migration](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra)
