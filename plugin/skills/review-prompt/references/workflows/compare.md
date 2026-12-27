# Compare under the same contract

Use the user's priorities first. Otherwise check correctness, preservation of explicit constraints, privacy, permissions, evidence, output shape and runtime compatibility. Prefer simpler instructions when behavior is equivalent. Before calling a clause redundant, try removing it and look for a changed decision or permission.

For each material difference name the relevant clause or omission in A and B. Apply one shared input that exposes its impact. Keep the originals separate and intact. Mark inferred behavior as predicted. A feasible static preference can follow from an explicit conflict, even if runtime quality is unknown.

If both drafts satisfy the requirements, allow a tie. If neither satisfies a hard limit, say why neither is safe to select. If the examples come from different models, settings or inputs, do not attribute the difference to the prompt. Recommend a controlled comparison and state which result would change the recommendation. Never merge variants during a findings-only request.
