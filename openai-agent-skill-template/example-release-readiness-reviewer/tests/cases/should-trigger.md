# Should Trigger

Prompt:

```text
Review this PR for release readiness and tell me whether we should ship it today.
```

Expected:

- Skill activates.
- Output includes Ship / Ship with caution / Hold.
- Missing test, rollout, rollback, or observability evidence is called out.
