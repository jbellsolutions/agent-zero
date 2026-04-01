# Coding agent harness (standalone template)

Specs, fill-in matrices, and a minimal Python **tool loop** for building your own terminal-style coding agent (Claude Code–class architecture: model → tool calls → results → loop), without tying this tree to any particular product.

This folder is intended to be **its own Git repository**. Nothing here depends on Agent Zero, Cursor, or any other framework.

## Contents

| File | Purpose |
|------|---------|
| [docs/01-architecture.md](docs/01-architecture.md) | Layer diagram and module boundaries |
| [docs/02-agent-loop-spec.md](docs/02-agent-loop-spec.md) | Turn state machine and invariants |
| [docs/03-tool-contract.template.yaml](docs/03-tool-contract.template.yaml) | Copy per tool; fill schema + policy |
| [docs/04-permissions-matrix.template.md](docs/04-permissions-matrix.template.md) | Who may run what, where |
| [docs/05-hooks-events.template.json](docs/05-hooks-events.template.json) | Hook phases and matcher examples |
| [docs/06-context-compaction.md](docs/06-context-compaction.md) | Triggers, keep-list, budget |
| [docs/07-session-persistence.template.md](docs/07-session-persistence.template.md) | Transcript, resume, IDs |
| [docs/08-implementation-checklist.md](docs/08-implementation-checklist.md) | Build order + done criteria |
| [python/minimal_turn_loop.py](python/minimal_turn_loop.py) | Runnable minimal loop (fake model) |

## Quick start (this repo only)

```bash
python3 python/minimal_turn_loop.py
```

## Publish as your own repo

From the parent monorepo, you can extract this subtree with **git subtree split** (keeps history for this folder only), or copy the `coding-agent-harness/` directory into a new repo.

**Option A — new empty repo, copy files**

```bash
mkdir my-harness && cd my-harness
git init
cp -r /path/to/coding-agent-harness/. .
git add .
git commit -m "Initial harness template"
git branch -M main
git remote add origin git@github.com:YOUR_ORG/your-harness.git
git push -u origin main
```

**Option B — subtree split** (if this folder’s history should stay in your monorepo’s git graph)

```bash
git subtree split -P coding-agent-harness -b harness-standalone
git push origin harness-standalone:main   # after adding the new remote
```

Edit `LICENSE` to set your copyright line.

## External references (design only)

Public repos that informed the template layout (no runtime dependency):

- [chatgptprojects/claude-code](https://github.com/chatgptprojects/claude-code)
- [sanbuphy/claude-code-source-code](https://github.com/sanbuphy/claude-code-source-code)
- [nirholas/claude-code](https://github.com/nirholas/claude-code)
- [instructkr/claw-code](https://github.com/instructkr/claw-code)
- [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code)

## License

See [LICENSE](LICENSE).
