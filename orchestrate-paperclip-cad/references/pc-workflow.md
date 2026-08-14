# Paperclip submission and monitoring contract

## Preflight

Resolve company/project/agent IDs dynamically; do not hard-code IDs in the reusable skill. Prefer direct schema-validated `pc_*` operations. Use Paperclip operation discovery for endpoints that are not directly exposed.

For `codex_local`, validate the exact project workspace path with `git -C <workspace> rev-parse --show-toplevel` and require the reported top level to equal the registered workspace path. Create a narrow standalone repository and initial baseline only when this is an operator-approved new design directory. Parent-repository metadata is not sufficient for PC's workspace validator.

When `filesystemScope` or `networkScope` uses the CLI confinement lane, preflight its spawn sandbox before issue assignment. On Linux, exercise the installed Bubblewrap path with a harmless command using the same user context as Paperclip. Treat UID-map, user-namespace, AppArmor, missing-binary, and mount failures as infrastructure blockers. Never respond by clearing scope, enabling sandbox bypass, or making a host security-policy change without explicit operator authorization.

Expected organizational functions:

1. Requirements Engineer and Requirements Challenger
2. Head Designer and Architecture Challenger
3. Parametric Part Designer / Assembly Integration Engineer and CAD Challenger
4. DfAM Engineer and Manufacturing Challenger
5. CAD Validation Engineer and Validation Challenger
6. Bambu Studio Engineer and Slicing Challenger
7. Release Review Lead and Release Challenger
8. Configuration Controller
9. CoS as orchestrator and assignment authority

Not every design needs every producer, but requirements, independent validation, configuration control, and release review cannot be omitted silently.

## Submission

Create a dedicated project/workspace when no suitable one exists. Use a filesystem-safe slug and an operator-approved CAD root. The project must not overlap the skills repository or approved-skills workspace.

Create one root issue assigned to the CoS. Include:

- the rendered intake;
- instructions to create linked/child issues with dependencies;
- a requirement for systematic producer/reviewer handoffs;
- a requirement for `release-index.json` in the project workspace;
- technical-readiness versus physical-print/external-release authority boundaries.

Wake the CoS once after creating the root. Do not create stage assignments on its behalf.

## Monitoring state machine

| Observed state | Required operator action |
|---|---|
| Root `todo`, CoS idle, no run | Wake CoS once. |
| Root active, no stage children after CoS run | Comment with missing decomposition evidence and wake CoS. |
| Ready child `todo`, assigned agent idle, no queued/running run | Wake that assignee once. |
| `in_progress` with a running/queued run | Observe; do not poll aggressively. |
| `in_progress` without a live/queued/recovery path | Ask CoS to recover or reassign; preserve activity history. |
| `blocked` | Read blocker and owner; surface user decisions immediately; otherwise allow blocker automation. |
| `in_review` | Verify a real independent reviewer/approval path exists. |
| Critical/Major finding | Confirm downstream dependent gates remain blocked. |
| Three unresolved producer/reviewer cycles | Wake CoS for arbitration; do not force a pass. |
| All children terminal, root not resumed | Wake CoS using child-completion context. |
| Root `done` | Validate release index and artifacts before returning. |

Use meaningful event intervals rather than tight loops. An unchanged external state is normal. Avoid duplicate wakes by checking recent runs and comments first.

## Exception handling

Immediately report:

- missing or unhealthy CoS;
- no writable project workspace;
- missing or mismatched Git metadata required by the selected adapter;
- unavailable or denied local-process confinement backend;
- absent required producer/reviewer roles;
- unauthorized assignment or `simple_default` use by a specialist;
- agent/skill/tool/permission mutation request;
- repeated process failure or runaway retries;
- unreviewed artifact substitution or stale revision;
- user/board approval request;
- attempted printing or external release.

The operator may repair ordinary issue liveness within scope, but must not change technical conclusions or agent configuration without separate authorization.

## Final collection

Read the root, issue descendants, latest gate decisions, documents, work products, and `release-index.json`. Confirm every artifact path is accessible and every claimed hash matches. Generate CAD Viewer links when available. Keep unresolved risks visible in the final response.
