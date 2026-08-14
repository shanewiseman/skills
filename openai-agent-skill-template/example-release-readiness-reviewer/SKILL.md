---
name: release-readiness-reviewer
description: Use for software PRs, change requests, or release candidates when the user asks whether a change is safe to ship. Produces a Ship / Ship with caution / Hold recommendation, risk list, missing evidence, follow-ups, and release note. Do not use for general code review unless release readiness, deployment risk, or launch approval is requested.
---

# Release Readiness Reviewer

## Purpose

Use this skill to assess whether a software change is ready to release and to produce a structured ship/hold recommendation.

## Trigger rules

Use this skill when the user asks to:

- Review a PR, branch, change request, or release candidate for release readiness.
- Decide whether a change is safe to deploy.
- Identify release blockers, rollback risk, missing test evidence, or launch follow-ups.

Do not use this skill when:

- The user only wants a general code review.
- The user only wants a changelog entry without risk assessment.
- The user asks for implementation help rather than release assessment.

## Required inputs

Required, if available:

- PR or change description
- Diff summary or changed files
- Test evidence or CI status
- Rollout and rollback plan
- Linked issue or customer-impact context

If inputs are missing, continue with available evidence unless the missing item prevents a meaningful recommendation. Label assumptions clearly.

## Workflow

1. Identify the intended user-visible or operational behavior change.
2. Classify the change type:
   - bug fix
   - feature
   - refactor
   - infrastructure
   - documentation-only
   - security/privacy-sensitive
3. Review evidence:
   - tests run
   - CI status
   - review state
   - linked issue acceptance criteria
   - rollout plan
   - rollback plan
   - observability plan
4. Read and apply `references/risk-rubric.md`.
5. If test logs are provided as a file, run `scripts/parse_test_output.py <test-log-file>` and incorporate the result.
6. Produce the final output using `references/output-contract.md`.

## Tool usage rules

When GitHub tools are available:

1. Fetch PR title, body, changed files, reviews, unresolved comments, and CI/check status.
2. Compare claimed test evidence against actual CI/check status.
3. Treat failing or missing CI as release risk.

When issue-tracker tools are available:

1. Fetch linked tickets.
2. Identify severity, customer impact, acceptance criteria, and release blockers.
3. Check whether acceptance criteria map to test evidence.

When observability tools are available:

1. Check whether dashboards, alerts, logs, or metrics are mentioned.
2. Flag missing observability for high-risk changes.

Do not merge, deploy, update tickets, send messages, or perform external write actions without explicit user approval.

## Output contract

Use `references/output-contract.md` exactly.

## Quality bar

Before finalizing, verify:

- The recommendation is one of `Ship`, `Ship with caution`, or `Hold`.
- Every `Hold` recommendation names the blocking reason.
- Every `Ship with caution` recommendation names the residual risk and owner placeholder.
- Missing evidence is clearly separated from known risks.
- The release note is user-facing and avoids internal implementation jargon.
