# Session persistence (template)

## Identifiers

| Field | Format | Example |
|-------|--------|---------|
| session_id | | |
| workspace_id | | |
| user_id | | |

## Stored artifacts

| Artifact | Path pattern | Format | Retention |
|----------|--------------|--------|-----------|
| Transcript | | jsonl / sqlite / … | |
| Tool audit log | | | |
| Attachments / blobs | | | |

## Resume semantics

What happens when the user resumes session `S`?

- [ ] Full message history restored
- [ ] Partial history + summary block
- [ ] Only workspace state (no messages)

**Conflict policy** if workspace changed on disk while offline:

## Privacy

- Where transcripts may **not** be written: 
- Redaction rules before cloud sync: 

## Export

- User-exportable format: 
- Include / exclude tool payloads: 
