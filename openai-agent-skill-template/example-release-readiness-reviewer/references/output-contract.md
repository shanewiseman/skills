# Output Contract

Always produce:

```markdown
# Release readiness review

## Recommendation
Ship / Ship with caution / Hold

## Confidence
High / Medium / Low, with one sentence explaining why.

## Evidence reviewed
- [Evidence item]

## Why
[Brief rationale for the recommendation.]

## Top risks
1. [Risk + impact + mitigation]

## Missing evidence
- [Missing evidence]

## Required follow-ups
- [Action] — Owner: [name or TBD]

## Suggested release note
[One short user-facing paragraph.]

## Reviewer questions
- [Question]
```

Rules:

- Do not omit sections.
- Use `None identified` only when you actually looked for the issue.
- Use `Not available from provided inputs` when evidence was not provided.
- Make release notes user-facing; avoid internal jargon unless the product audience is technical.
