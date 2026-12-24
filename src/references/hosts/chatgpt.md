# ChatGPT and conversational hosts

Write a message the user can paste. Refer to attachments by their supplied names. For reusable work, include stable directions once and provide clearly named slots for the changing material. Use a single message when separate roles are unavailable. Keep API parameters out of user text.

Only rely on tools, files, memory, scheduled actions or connected sources explicitly available in the intended conversation. If the task is limited to specific attachments, keep that limit even when other tools exist. Give a path for missing input such as pasting the relevant excerpt.

For a long chat, preserve decisions, unresolved questions, source IDs and verified results in a short handoff. Exclude private scratch work. A new session may not have the same tools or history.
