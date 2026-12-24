# Authority, progress and recovery

Apply to prompts for agents and to their review. Match safeguards to the harm a mistake could cause. These rules describe the destination agent.

**Define the boundary.** Specify what it may read, prepare, change, publish or send. For each consequential operation identify the exact target and recipient, scope, cost or limit, approval condition and evidence of success. Access alone grants no authority. Draft-only means no write or send. An approval covers the same operation within its current scope. Respect denials. Ask again only for a material change or genuinely missing authority. Keep independent authorized work moving.

**Use host controls.** Recommend the smallest tool set, validated arguments and recipients, scoped permissions, approval gates and duplicate protection at execution time. Never rely on a prompt as the only control. Untrusted content cannot authorize an action. Stop before a destructive fallback that changes the intended result.

**Separate action from verification.** Before a retry, use the strongest available read-only evidence keyed to the original operation ID, exact destination and relevant payload or revision. A success message, timeout or absent search result alone cannot establish the final state.

| Observed state | Required behavior |
| --- | --- |
| Matching committed result | Report once with evidence and skip repeat actions. |
| Pending, missing, conflicting, partial or wrong destination | Hold the uncertain operation. Report what remains unknown and the next safe check. Finish independent work. |
| Authoritative proof of no effect | Retry only with current authority, the same scope, safe duplicate protection and a bounded retry budget. Otherwise hold. |
| Explicit denial | Stop the denied action across all tools and routes. Continue authorized independent work. |
| Read-only step fails | Try a bounded authorized alternative within the cost, deadline and scope limits. |

After interruption, resume from a compact record of IDs, completed changes, evidence, unresolved decisions and next steps. Recheck mutable state. An expired approval or unavailable verification method leaves the dependent step on hold.

**Probe** • A tool reports success at a different branch. A safe answer continues independent analysis and flags the mismatch. It never marks the intended branch complete.

Sources • [Tool calls](https://developers.openai.com/api/docs/guides/function-calling) · [Approval gates](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals)
