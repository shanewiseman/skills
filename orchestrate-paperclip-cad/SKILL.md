---
name: orchestrate-paperclip-cad
description: Convert a natural-language physical-product or CAD request into a structured Paperclip intake, submit it to the Chief of Staff's gated STEP-first CAD pipeline, monitor the resulting issue tree and agent runs, recover stalled orchestration, and return validated source, STEP, mesh, slicer, review, and release artifacts. Use when Codex is asked to send a design request to Paperclip/PC, have the configured CAD agents design or review a part or assembly, track that work through completion, or retrieve the final manufacturable/3D-printable project package.
---

# Orchestrate Paperclip CAD

Run the complete operator-side lifecycle: normalize the request, create a CoS-owned controlling issue, wake orchestration, monitor evidence-backed progress, validate the release packet, and return the artifacts. Do not perform the specialists' CAD work or bypass their independent reviews.

## 1. Normalize the request

Read [references/intake-schema.md](references/intake-schema.md). Preserve the user's original request verbatim and create `paperclip.cad-intake.v1` JSON in a temporary directory. Convert stated facts to constraints; label reasonable defaults as assumptions; leave consequential unknowns as open questions.

For biological, safety, regulatory, compatibility, or environmental claims, verify authoritative sources when internet access is available and add source leads. Do not turn an unverified common name, climate claim, mounting method, load, material, or printer assumption into a requirement.

Render and validate the root-issue body:

```bash
python3 scripts/render_intake.py intake.json --output intake.md
```

Ask the user only when an unanswered choice would materially change the project, cause unsafe work, or authorize an external/irreversible action. Otherwise submit the uncertainty for requirements development.

## 2. Preflight PC

Read [references/pc-workflow.md](references/pc-workflow.md). Use Paperclip MCP direct operations when available; use the operation-list tool to discover renamed endpoints. Confirm:

- PC health and the selected company;
- one active CoS/CEO with healthy reporting chain;
- the required producer/reviewer pipeline exists;
- relevant agents use `gpt-5.6-sol`, `xhigh`, workspace confinement, no sandbox bypass, and role-appropriate skills;
- specialist agent/skill creation permissions are disabled;
- a project workspace exists or can be safely created for this design;
- the exact workspace directory is a Git worktree with a resolvable baseline when the configured PC adapter requires Git metadata.
- the configured local-process confinement backend can start successfully (for example, a harmless Bubblewrap probe when `filesystemScope` or `networkScope` selects the CLI confinement lane).

Do not assume that Git metadata in a parent directory satisfies PC workspace validation. Do not disable confinement or weaken agent scope to make a failed sandbox start. Stop before submission if there is no healthy CoS, no writable adapter-compatible project workspace, a required confinement backend is unavailable, or no independent release path. Report the exact missing configuration.

## 3. Create the project and controlling issue

Reuse a matching project only when its scope and workspace are appropriate. Otherwise create a narrowly named project and a dedicated workspace under an operator-approved CAD root. Never place product work in a skills-library project.

Create exactly one root issue initially:

- assignee: CoS;
- status: `todo`;
- priority based on actual urgency/risk;
- project and workspace identified;
- description: rendered intake plus the release-index requirement;
- no physical-print or external-release authorization.

Do not pre-assign stage issues. The CoS owns decomposition and assignment. After creation, invoke or wake the CoS once with the root issue ID and reason `new_cad_intake`.

## 4. Monitor execution

Follow the state machine in [references/pc-workflow.md](references/pc-workflow.md). At meaningful events, inspect the root, descendants, comments, work products, approvals, relevant agent runs, and workspace artifacts. Prefer event-driven wakes and child/blocker transitions; do not busy-poll.

Verify that the issue graph contains applicable producer/reviewer stages, blockers encode real dependencies, and every active issue has an execution path. Intervene only at the orchestration layer:

- wake an assigned idle agent when a ready `todo` issue has no queued/running path;
- wake the CoS when decomposition, arbitration, reassignment, or recovery is required;
- surface board questions immediately;
- never rewrite specialist artifacts or approve technical work yourself;
- preserve comments and activity history.

Treat repeated retries, stale `in_progress`, missing reviewers, self-approval, three unresolved review cycles, unauthorized assignments, or permission/tool expansion as exceptions. Route them to the CoS and then to the user/Supervising Codex when required.

## 5. Accept the release

Do not equate a `done` root issue with a valid deliverable. Require `release-index.json` using [references/release-index-schema.md](references/release-index-schema.md), then run:

```bash
python3 scripts/validate_release.py /absolute/path/to/release-index.json
```

Require a zero exit status, existing artifacts with matching SHA-256 hashes, authoritative editable source and STEP, passed applicable gates, no open Critical/Major findings, and explicit authority flags. Bambu Studio remains the canonical slicer; OrcaSlicer may be supporting automated evidence only.

Use `$cad-viewer` when available to generate review links for final STEP, STL/3MF, and G-code artifacts. Do not claim a physical print or field test unless separately authorized and evidenced.

## 6. Return to the user

Return a concise release report containing:

- PC project and root-issue identifiers/links;
- final technical-readiness verdict;
- requirements and gate summary;
- clickable editable-source, STEP, derived STL/3MF, slicer/project, drawing, and manifest paths;
- CAD Viewer links where available;
- artifact revisions and hashes;
- open risks, deviations, maintenance requirements, and unverified assumptions;
- explicit print/external-release authorization state.

If validation fails, return a blocked release report naming every failed check and the PC owner responsible for correction. Do not present partial artifacts as the final output.

## Authority boundaries

- Create normal project/issue records needed for the user-requested design; obtain approval before destructive cleanup, external communication, spending, printing, publication, procurement, or permission expansion.
- Submit assignments through the CoS. Account for PC's documented `simple_default` assignment gap; never treat it as specialist authority.
- Never expose tokens, credentials, private instructions, or raw environment values in issues or manifests.
- Do not create or modify PC agents, skills, instructions, abilities, or tools as part of a design submission.
- Keep the authoritative audit trail in PC issues/comments/work products and the authoritative geometry in the project workspace.
