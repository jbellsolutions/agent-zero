# Context compaction (template)

Long sessions exceed context windows. Define **when** and **what** to compress so the agent stays capable without silent data loss.

## Triggers

| Trigger | Threshold | Your implementation hook |
|---------|-----------|---------------------------|
| Token soft limit | | |
| Token hard limit | | |
| User command | e.g. `/compact` | |
| N tool results | | |
| Time / turn count | | |

## What must survive compaction

Check all that apply for **your** product:

- [ ] Current task / user goal statement
- [ ] Open files and cursor positions
- [ ] Recent tool errors (last N)
- [ ] Git branch + dirty state summary
- [ ] Explicit user constraints (“never use X”)
- [ ] Security decisions (allowed/denied tools this session)

## Strategy

| Strategy | When to use | Risk |
|----------|-------------|------|
| Summarize older turns with a small model | | loss of detail |
| Drop verbatim tool outputs; keep summaries | | harder to debug |
| Keep structured “state snapshot” message | | needs schema |
| Windowed history (FIFO) | | may forget constraints |

## Your compaction prompt (paste draft)

```
(System instruction for summarizer — keep under ___ tokens)

```

## Verification after compaction

- [ ] Agent still follows hard constraints from before compaction
- [ ] User can open transcript and see where compaction ran
- [ ] Token count drops by expected amount
