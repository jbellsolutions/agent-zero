# Agent loop specification (template)

Define **your** loop precisely. This doc is the contract between L3 (orchestrator) and L1/L2.

## Core state machine

```
START
  → load session (optional)
  → append user message
  → LOOP:
       build model request (system + history + tool defs)
       → stream until model stop OR tool_calls
       → if tool_calls:
            for each call (order: ___ parallel / sequential):
              run PreToolUse hooks
              evaluate permission policy → allow | deny | ask_user
              execute tool (sandbox)
              run PostToolUse hooks
              append tool_result messages
            → continue LOOP
       → else:
            emit assistant text to user
            → END TURN (or continue if your product auto-chains)
```

**Your choices (fill in):**

- Tool call ordering: 
- Max turns per user message: 
- Max tools per turn: 
- On permission deny: (skip tool | error message | halt turn)

## Message schema (template)

Define shapes your orchestrator relies on. Example slots:

| Role | Required fields | Notes |
|------|-----------------|-------|
| system | | |
| user | | |
| assistant | | |
| tool_use | id, name, input | |
| tool_result | tool_use_id, content, is_error | |

## Invariants (must always hold)

1. Every `tool_result` references an existing `tool_use` id from the same turn window.
2. Tool input is validated **before** execution (schema or equivalent).
3. Secrets never written to transcript in plaintext (redaction policy): 
4. User approval is logged when policy requires it: 

## Stop reasons

| Stop reason | Your behavior |
|-------------|----------------|
| end_turn | |
| max_tokens | |
| refusal | |
| tool_use | |
| error | |
