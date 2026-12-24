# Local runner

A prompt targeting local inference can be written on another host. Keep offline tasks offline at the destination. Do not imply that the authoring conversation is local.

For setup or troubleshooting, identify the exact checkpoint and variant, quantization, runner and version, tokenizer or processor, active template, effective context, output allowance, truncation, modalities, tool parser and schema support. Ask only for details needed to resolve a material gap. Prefer a small reproducible input.

- If a chat server renders the template, send plain messages. If using a raw interface, use the checkpoint's matching template once. Avoid duplicate special tokens. Inspect rendered token IDs when diagnosing mismatches.
- Size each call for the active context, including template, instructions, examples, history, tools and results, input, reasoning where applicable and answer. Trim repetition first. Avoid promising an exact fit without the runner's tokenizer and rendered input.
- Split oversized tasks only where parts can be evaluated independently. Carry the same criteria and exclusions across calls. Retain stable IDs, supporting evidence, negatives, conflicts and gaps. For stateless tools, tell the operator what to carry forward. Merge in stages if needed, reconcile overlaps and report actual coverage.
- Keep each stage simple. Extract the decisive source values before judging them. Preserve them across batches instead of inventing shorthand codes that need decoding. Check intermediate rows against the sources before merging. Use reliable local calculations for counts or comparisons when available.
- Budget the reply at each stage. Specify a compact result-only format in the prompt itself, such as one row per item with a readable label and evidence reference. Put required results first. Preserve exact formats and requested explanations. Replace incomplete results with smaller batches.
- Separate syntax enforcement from meaning. Without a confirmed schema path, ask for the precise format in text and validate externally. Verify the local version's available flags before offering settings.

**Ollama** • Check the active context with `ollama ps`. Verify the installed model's thinking and structured-output support. Do not transplant another runner's effort keys. **Transformers** • Check processor and template flags for this checkpoint. **llama.cpp and vLLM** • Confirm chat template, endpoint and grammar or structured-output support for the deployed build.

[Ollama context](https://docs.ollama.com/context-length) · [Thinking](https://docs.ollama.com/capabilities/thinking) · [Structured outputs](https://docs.ollama.com/capabilities/structured-outputs) · [Transformers templates](https://huggingface.co/docs/transformers/en/chat_templating) · [vLLM structured outputs](https://docs.vllm.ai/en/latest/features/structured_outputs/)
