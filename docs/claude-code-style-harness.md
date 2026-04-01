# Claude Code–style agent harness (template framework)

This repository ships a **language- and vendor-neutral template** for building a terminal-style coding agent: the same architectural ideas as public analyses of Claude Code (tool loop, permissions, compaction, hooks), without copying proprietary source.

Use it to design **your** harness, then implement it in TypeScript, Python (including this codebase’s `agent.py` / `python/tools/`), or another stack.

## Where the templates live

| Path | Purpose |
|------|---------|
| [templates/claude-code-style-harness/README.md](../templates/claude-code-style-harness/README.md) | Start here: index and how to use the pack |
| [templates/claude-code-style-harness/08-implementation-checklist.md](../templates/claude-code-style-harness/08-implementation-checklist.md) | Phased build order with verification gates |
| [templates/claude-code-style-harness/python/minimal_turn_loop.py](../templates/claude-code-style-harness/python/minimal_turn_loop.py) | Minimal async reference loop (educational) |

## How this maps to Agent Zero

Agent Zero already has several harness pieces:

- **Monologue / message loop** — `agent.py`, prompts under `prompts/`, extensions under `python/extensions/`
- **Tools** — `python/helpers/tool.py` (`Tool` base class), concrete tools in `python/tools/`
- **Multi-agent hierarchy** — subordinates and superiors in `agent.py`

The template pack names the **missing product layers** you may add if you want parity with a “Claude Code–like” product:

- Explicit **permission matrix** per tool and environment
- **Lifecycle hooks** (pre/post tool, session start/stop) as data + runners
- **Compaction policy** (when and how to shrink context)
- **Session transcript** format and resume semantics

You can adopt the checklists without changing core Agent Zero code, or use `minimal_turn_loop.py` as a scratchpad for a new entrypoint.

## External reference (public GitHub only)

These repos informed the structure of the template (architecture notes, hook patterns, porting manifests). They are **not** dependencies of this repo:

- [chatgptprojects/claude-code](https://github.com/chatgptprojects/claude-code) — extraction notes and layout
- [sanbuphy/claude-code-source-code](https://github.com/sanbuphy/claude-code-source-code) — architecture diagrams and subsystem lists
- [nirholas/claude-code](https://github.com/nirholas/claude-code) — exploration docs and MCP explorer pattern
- [instructkr/claw-code](https://github.com/instructkr/claw-code) — parity / manifest mindset for ports
- [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) — hooks, profiles, cross-harness packaging ideas

## Legal reminder

Implement **your own** code against public APIs and your licenses. Use third-party extracted trees only as **behavioral reference** if your policy allows.
