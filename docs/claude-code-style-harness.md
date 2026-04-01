# Coding agent harness template

The harness specs and minimal loop live in a **standalone subtree** at the repo root: **[coding-agent-harness/README.md](../coding-agent-harness/README.md)**.

That folder is **not** tied to Agent Zero. Copy it or `git subtree split` it into its own repository when you are ready.

## Optional: using this monorepo (Agent Zero)

If you keep developing inside this fork, you can map the same concepts onto Agent Zero:

- **Monologue / message loop** — `agent.py`, `prompts/`, `python/extensions/`
- **Tools** — `python/helpers/tool.py`, `python/tools/`

The harness template still describes **product layers** you may add (permission matrix, hook runner, compaction policy, session semantics) whether you integrate here or in a greenfield repo.

## External references (public GitHub)

Design inspiration only; no dependency:

- [chatgptprojects/claude-code](https://github.com/chatgptprojects/claude-code)
- [sanbuphy/claude-code-source-code](https://github.com/sanbuphy/claude-code-source-code)
- [nirholas/claude-code](https://github.com/nirholas/claude-code)
- [instructkr/claw-code](https://github.com/instructkr/claw-code)
- [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code)

## Legal

Implement your own code against APIs and licenses you control. Third-party extracted trees are behavioral reference only if your policy allows.
