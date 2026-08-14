# Release Risk Rubric

## Recommend Hold

Recommend `Hold` if any of these are true:

- CI or critical tests failed.
- No test evidence exists for a production-impacting behavior change.
- Database migration, data backfill, or config change lacks rollback plan.
- Security/privacy-sensitive behavior lacks review evidence.
- The change affects high-impact flows and observability is missing.
- Linked incident or customer escalation is unresolved.

## Recommend Ship with caution

Recommend `Ship with caution` if:

- Tests exist but coverage is partial.
- Rollout is staged but rollback is manual.
- Behavior change is narrow but touches important workflows.
- There are known non-blocking issues with owners.
- Observability exists but alerting is incomplete.

## Recommend Ship

Recommend `Ship` if:

- Tests cover main behavior and important edge cases.
- CI is passing or equivalent evidence is available.
- Rollback path is clear.
- Observability is sufficient for the risk level.
- User/customer impact is understood.
