---
name: review-prompt
description: Use when the user selects Review explicitly, requests findings only, defers editing, or wants a standalone comparison, failure diagnosis, compatibility check or test plan for LLM prompts or agent setups. General prompt feedback, “review this prompt” and requests including a rewrite belong to build-prompt. Exclude ordinary document or code reviews.
---

# Review a prompt

When the user selects this skill or asks for a standalone assessment or tests, leave the original intact. A general “review my prompt” goes to build-prompt unless the user chose this skill directly.

{{SHARED}}

## Choose the primary workflow

| Requested result | Read |
| --- | --- |
| Explain a failure, audit a prompt or check compatibility | Use the shared diagnostic guidance above |
| Assess two or more drafts | [Compare](references/workflows/compare.md) |
| Design tests, including A/B | [Test plan](references/workflows/tests.md) |

Combine relevant guidance for overlapping requests. For configuration alone, identify the exact surface, check the matching profile, and give configuration findings, supported remedies and dated sources. For tests alone, give concrete cases and pass conditions.

## Findings

Aim for **150–350 tokens for an ordinary review**, even when the embedded task is extensive. Open with the decision most likely to change the outcome. Explain what remains possible and ask about missing evidence or a consequential choice.

Group related issues under one decision. Connect each material omission to its consequence and smallest remedy. Give one revealing check across related findings. Quote only safe fragments. Separate observed failures from hypotheses and label proposed tests.

Stop when the user can decide what to change. Skip generic praise, proposed outlines, exhaustive rubrics and closing recaps. For an explicitly detailed review, cover every requested dimension, tradeoff and check. If nothing needs changing, say so and give the most useful remaining check.

**Example** • A draft says “cite a line for each answer” and “return true or false only”. A strict parser will reject a citation. Decide whether evidence belongs in a separate field or stays internal. Check a known true example against the actual parser. Leave the draft unchanged.
