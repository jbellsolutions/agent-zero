# Permissions matrix (template)

Rows = **tools** (or tool groups). Columns = **modes** or **trust levels**. Cells: `allow` | `ask` | `deny`.

## Global modes

Define what each mode means for your users (e.g. plan-only, normal, yolo — use **your** names).

| Mode | Meaning |
|------|---------|
| | |
| | |

## Matrix

| Tool / capability | Mode A | Mode B | Mode C | Notes |
|-------------------|--------|--------|--------|-------|
| read_file | | | | |
| write_file | | | | |
| run_shell | | | | |
| network_fetch | | | | |
| git_write | | | | |
| mcp_* | | | | |
| subagent | | | | |

## Elevation rules

When may the agent **request** a one-shot elevation (e.g. allow once)?

| Condition | Allowed? | Audit log field |
|-----------|----------|-----------------|
| | | |

## Deny defaults (fail closed)

List operations that are **always** denied unless explicitly allowlisted:

- 
- 
