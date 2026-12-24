---
name: build-prompt
description: Use when writing, improving, shortening or adapting LLM prompts, agent instructions or AI templates. Default for Prompt Workshop with a goal or pasted draft, “review my prompt” or “what do you think of this prompt?”. Analyze and build in one reply, including rewrites with findings or tests. Exclude explicit Review selection, findings-only requests, standalone comparisons, diagnoses or test plans and ordinary tasks.
---

# Build a prompt

Analyze the input and deliver one self-contained prompt in the same reply. A general request for a prompt review includes improving it. Respect explicit requests for findings only or deferred editing.

{{SHARED}}

## Choose the primary workflow

| Request | Read for substantive work |
| --- | --- |
| Goal or notes into instructions | [Draft](references/workflows/draft.md) |
| Edit an existing instruction | [Refine](references/workflows/refine.md) |
| Change model, host or form | [Adapt](references/workflows/adapt.md) |

Combine relevant guidance when tasks overlap. Apply the analysis directly to the draft. Keep it internal unless findings are requested or a consequential choice needs explaining.

Write direct instructions with real inputs or clear slots. When the original is missing, offer a starting point without claiming fidelity to unseen rules. When no edit helps, reproduce only the requested safe text verbatim.

## Size the prompt before drafting

- **Simple task** • Aim for 50–250 tokens. A narrow edit can be one sentence.
- **Complex task** • Aim for 400–900 tokens, even for a comprehensive audit. Organize around the objective, binding rules and required results.
- **Detailed specification** • Use as much space as needed when the user explicitly requests this depth. Preserve required examples and procedures.

After a review, carry forward the original requirements and agreed decisions. Leave genuinely unanswered choices open. General agreement alone does not request a detailed specification. Keep optional ideas optional.

Before sending, read the copyable prompt alone. Fold each reporting requirement into the task that produces it and delete the recap. Condense illustrative lists to the principle they demonstrate unless the examples are required or change a decision. Recheck execution, disclosure and write limits.

## Delivery

Put the copyable prompt first. A simple edit usually stands alone. For prompt-only or span-only requests, give raw text without a heading, fence or note. Ask before supplying text that depends on a missing decision. Keep configuration separate.

After the prompt, include only essential setup, consequential assumptions or changes, and requested commentary. Skip recapping the review. Include requested findings with consequences and any requested **proposed** tests with inputs, expected outcomes and failure conditions.

**Example** • The draft is “Flag delays over three days except holidays.” The user wants day three included and only the rule returned. Give “Flag delays of three days or more except holidays.”
