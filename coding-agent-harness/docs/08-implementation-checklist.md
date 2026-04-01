# Implementation checklist

Check boxes as you complete each phase. Do not skip **verification** rows.

## Phase 0 — Product scope

- [ ] Primary interface chosen (CLI TUI / CLI plain / web / library)
- [ ] Trust model documented (single-user, team, enterprise)
- [ ] Threat model skim: what tools can exfiltrate or destroy?

## Phase 1 — L1 model transport

- [ ] Streaming responses working
- [ ] Retry policy for retryable errors (with backoff)
- [ ] Fatal errors surface once, no spam loops
- [ ] Token / cost accounting logged

**Verify:** artificial 429 or timeout recovers; hard auth failure stops cleanly.

## Phase 2 — L2 first tools

- [ ] Tool contract template filled for each tool (`03-tool-contract.template.yaml`)
- [ ] Input validation on every tool call
- [ ] Timeouts and output size caps

**Verify:** invalid schema rejected; oversized output truncated or rejected per policy.

## Phase 3 — L3 harness loop

- [ ] Loop matches `02-agent-loop-spec.md`
- [ ] Tool results paired correctly with tool_use ids
- [ ] Max turns / max tools enforced

**Verify:** scripted test: fake model returns 2 tool calls then text.

## Phase 4 — Permissions

- [ ] Matrix filled (`04-permissions-matrix.template.md`)
- [ ] `ask_user` path blocks until resolved
- [ ] Deny path does not execute tool

**Verify:** deny-by-default tool never runs without elevation.

## Phase 5 — Hooks

- [ ] Hook runner executes configured phases (`05-hooks-events.template.json`)
- [ ] Profiles (minimal / standard / strict) documented
- [ ] Failure policy: hook failure = abort tool | warn | ignore (pick one, document)

**Verify:** failing hook does not corrupt transcript pairing.

## Phase 6 — L4 session

- [ ] Persistence format chosen (`07-session-persistence.template.md`)
- [ ] Resume tested after kill -9 / crash

**Verify:** resume loads and continues without duplicate tool ids.

## Phase 7 — Compaction

- [ ] Triggers defined (`06-context-compaction.md`)
- [ ] Post-compaction regression test (constraint memory)

**Verify:** after compaction, agent still respects a seeded “do not X” rule.

## Phase 8 — Polish

- [ ] `/help` or equivalent lists commands
- [ ] Doctor / diagnostics command for version, model, paths
- [ ] Documentation for operators (not only developers)

---

## Mapping to this repo (Agent Zero)

If you extend Agent Zero instead of a greenfield binary:

| This checklist phase | Likely touchpoints |
|----------------------|-------------------|
| L3 loop | `agent.py`, `python/extensions/` |
| Tools | `python/tools/`, `python/helpers/tool.py` |
| Prompts | `prompts/` |
| Session / logs | `logs/`, persistence helpers |
