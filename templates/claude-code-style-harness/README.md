# Claude Code–style harness — template pack

Synthesized framework for building **your** terminal coding agent: specs, empty matrices, and a minimal Python loop you can run or port.

## Files

| File | Use |
|------|-----|
| [01-architecture.md](01-architecture.md) | Layer diagram and module boundaries |
| [02-agent-loop-spec.md](02-agent-loop-spec.md) | Turn state machine and invariants |
| [03-tool-contract.template.yaml](03-tool-contract.template.yaml) | Copy per tool; fill schema + policy |
| [04-permissions-matrix.template.md](04-permissions-matrix.template.md) | Who may run what, where |
| [05-hooks-events.template.json](05-hooks-events.template.json) | Hook phases and matcher examples |
| [06-context-compaction.md](06-context-compaction.md) | Triggers, keep-list, budget |
| [07-session-persistence.template.md](07-session-persistence.template.md) | Transcript, resume, IDs |
| [08-implementation-checklist.md](08-implementation-checklist.md) | Build order + done criteria |
| [python/minimal_turn_loop.py](python/minimal_turn_loop.py) | Runnable minimal loop |

## How to use

1. Copy this folder (or keep it in-repo) under your product name.
2. Fill **04** and **03** first — permissions and tools define the safety surface.
3. Implement the loop per **02**; wire hooks from **05**.
4. Add compaction (**06**) once sessions exceed one context window.
5. Track progress on **08**.

## What “done” means

Minimum viable harness: one model backend, three tools (read, write, shell or equivalent), permission prompts, transcript log, and a single-user REPL or API. Everything else is incremental.
