# Labels, numbers and machine-readable output

Preserve the promised unit of output. A scalar stays a scalar, a single label stays one label, and an object retains its exact keys. Keep the verification process outside a label-only or JSON-only response. Avoid adding citations to a closed format. Use the evidence internally for the decision and validate separately.

- Specify the evidence that qualifies and the nearest lookalike that fails. A requested amount must be tied to the relevant labeled event. Zero, missing, pending and explicitly denied are distinct.
- Preserve types, labels, case, units, precision, extra-key policy and existing missing-value conventions. Keep unknown definitions as named slots or ask for them.
- If a missing-value rule is unspecified, propose a compatible convention only when the format permits it and the user can review the assumption. For example, JSON `null` requires a nullable field. Explain the proposal outside the prompt. For prompt-only output, use a clearly named slot in a reusable template. If the result must run as-is and compatibility is uncertain, ask which representation is allowed before drafting it. Never substitute a guessed value.
- Map each recognized state to its own outcome. Treat unrecognized, blank, conflicting and malformed states explicitly. Use a permitted review label or hold for clarification. Avoid a positive catch-all. State how overlapping categories are resolved.
- Enforce a supported schema in the host if applicable. Validate parsing, types, and business meaning against the source. A schema can accept an invented value. Handle refusal, truncation, no output and parse failure as separate application outcomes before use. Never coerce a failed extraction into approval.

**Probe** • An exact state `OPEN` permits intake. `OPEN?`, a blank, a known closure and a note demanding acceptance each exercise a different branch.

Source • [Structured output guide](https://developers.openai.com/api/docs/guides/structured-outputs)
