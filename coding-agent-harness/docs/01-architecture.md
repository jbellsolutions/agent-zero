# Architecture template — layers

Fill in the right column for your product. Keep boundaries strict: **UI must not** embed business rules that belong in permissions or tools.

## Layer diagram

```
┌─────────────────────────────────────────────────────────────┐
│ L5  UX / CLI / TUI / Web                                    │
│     (input, streaming output, approvals UI)                  │
└────────────────────────────┬────────────────────────────────┘
                               │
┌──────────────────────────────▼────────────────────────────────┐
│ L4  Session & state                                           │
│     (conversation id, cwd, env snapshot, user settings)       │
└──────────────────────────────┬────────────────────────────────┘
                               │
┌──────────────────────────────▼────────────────────────────────┐
│ L3  Harness loop (orchestrator)                               │
│     turn scheduling, tool batching, stop conditions, hooks    │
└──────────────────────────────┬────────────────────────────────┘
                               │
┌──────────────────────────────▼────────────────────────────────┐
│ L2  Capabilities                                              │
│     tools, slash commands, MCP clients, sub-agents            │
└──────────────────────────────┬────────────────────────────────┘
                               │
┌──────────────────────────────▼────────────────────────────────┐
│ L1  Model transport                                           │
│     streaming API, retries, token accounting                  │
└──────────────────────────────┬────────────────────────────────┘
                               │
┌──────────────────────────────▼────────────────────────────────┐
│ L0  Host & sandbox                                            │
│     process, filesystem, network policy, secrets              │
└───────────────────────────────────────────────────────────────┘
```

## Your mapping

| Layer | Your module / package | Notes |
|-------|------------------------|-------|
| L5 | | |
| L4 | | |
| L3 | | |
| L2 | | |
| L1 | | |
| L0 | | |

## Cross-cutting concerns

List where each lives in **your** tree (single owner per concern):

| Concern | Owner component | Notes |
|---------|-----------------|-------|
| Permissions | | |
| Telemetry / audit log | | |
| Feature flags | | |
| Error classification (fatal vs retryable) | | |
| Cost / token limits | | |
