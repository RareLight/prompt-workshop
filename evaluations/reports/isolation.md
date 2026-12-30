# Fresh evaluation contexts

**Use a clean baseline for live comparisons.** The previous runner created an empty workspace but reused the user profile. Global instructions could therefore remain visible. Keep earlier results as observations in their original environments. Repeat any comparison that depends on proving independence from those instructions.

## Checks

Codex CLI 0.180.0 ran on macOS with the isolation changes included in [Regression Lab 1.0.1](https://github.com/RareLight/regression-lab/commit/10a713ef9251a1f02b0c48381046d769de4a12c7). Follow the [setup instructions](../README.md#fresh-evaluation-context) before live trials.

| Check | Result |
| --- | --- |
| Synthetic profile and repository | The prompt preview showed both instruction markers, both skill markers and the task marker. |
| Same markers with fresh homes and project discovery disabled | The preview showed only the task marker among those five. |
| Two live calls through one runner in the marked repository | Each returned only its own task marker. |
| Runner lifecycle | A simulated second call started without the first call’s files. Temporary homes were removed on success and timeout. |
| Older runner | Offline checks passed. A live comparison stopped before launching a subprocess. |
| Disposable installation | Codex discovered both skills and all 44 files matched this checkout. |

Three further live calls used the updated skill Markdown with GPT-6.3 Astra at low effort. Each [synthetic case](../cases.json) was manually reviewed against its stated criteria. I01 rejected the inference that two matching labels established equivalent prompt quality after one chat received the other answer. I02 proposed separate baseline and project conditions, retained each variant’s own turns and kept previous grades out of reviewer input. I03 preserved the label-only classifier and explained the limits of a chat with a visible answer key. All three replies replayed offline.

## Limits

The marker test checks specific instruction channels. It cannot rule out every source of context or remove required platform instructions. The skill trials used supplied Markdown. The installation check verified discovery separately. Neither establishes that an existing chat can be reset, that a human reviewer forgot earlier answers or that all hosts expose the same isolation controls.
