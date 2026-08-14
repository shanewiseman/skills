---
name: YOUR_SKILL_NAME
description: Use when [specific trigger/user intent]. Produces [specific output/artifact]. Do not use when [negative boundary]. Requires [key inputs, if any].
---

# YOUR_SKILL_DISPLAY_NAME

## Purpose

Use this skill to [one concise sentence describing the recurring workflow].

This skill should make the agent more reliable by providing:

- A clear trigger boundary
- Required and optional inputs
- A repeatable workflow
- Tool usage rules
- An output contract
- Quality checks

## Trigger rules

Use this skill when the user asks to:

- [Trigger phrase or intent 1]
- [Trigger phrase or intent 2]
- [Trigger phrase or intent 3]

Do not use this skill when:

- [Out-of-scope case 1]
- [Out-of-scope case 2]
- [Another skill should be used instead]

If the task is ambiguous, ask at most one clarifying question only when the missing information materially affects the workflow. Otherwise, proceed with explicit assumptions.

## Required inputs

The workflow requires:

- [Required input 1]
- [Required input 2]
- [Required input 3]

Optional but useful:

- [Optional input 1]
- [Optional input 2]

If required inputs are missing:

1. Identify which inputs are missing.
2. Decide whether the task can still be completed with assumptions.
3. If not, ask for the minimum missing input.
4. If yes, continue and label assumptions clearly.

## Workflow

Follow these steps in order:

1. Restate the task goal in operational terms.
2. Identify the available inputs and evidence.
3. Classify the task subtype:
   - [Subtype A]
   - [Subtype B]
   - [Subtype C]
4. Apply the relevant rubric from `references/quality-rubric.md`.
5. Use tools only when they are necessary and available.
6. If files or data are provided, inspect them before making claims.
7. Produce the output using the contract in `references/output-contract.md`.
8. Run the final quality checklist before responding.

## Tool usage rules

Use available tools according to these rules:

- Use [TOOL/MCP SERVER] when [condition].
- Use [TOOL/MCP SERVER] to retrieve [specific evidence].
- Do not perform write actions, sends, deletes, merges, purchases, or irreversible changes without explicit user approval.
- If a tool result conflicts with user-provided text, prefer the tool result and call out the conflict.
- If a needed tool is unavailable, continue with available evidence and state the limitation.

## Deterministic scripts

Only use scripts when exact parsing, validation, generation, or transformation is needed.

Available scripts:

- `scripts/validate_inputs.py`: validates that a JSON payload contains expected fields.

Example usage:

```bash
python scripts/validate_inputs.py input.json required_inputs.txt
```

If a script fails, report the failure briefly and continue only if the result is not critical.

## References to read when using this skill

Before producing the final answer, read and apply:

- `references/routing-guide.md`
- `references/output-contract.md`
- `references/quality-rubric.md`
- `references/safety-and-permissions.md`

Use these files as the source of truth for the workflow.

## Output contract

Return the sections defined in `references/output-contract.md`.

Do not omit required sections. If a section has no content, write `None identified` or `Not applicable`, whichever is more accurate.

## Quality bar

Before finalizing, verify:

- The response follows the required output contract.
- The recommendation or conclusion is supported by evidence.
- Missing evidence is explicitly labeled.
- Assumptions are visible.
- Tool limitations are visible.
- The answer avoids generic filler.
- Any requested action that changes external state has explicit approval.

## Common mistakes to avoid

- Triggering this skill for broad, unrelated tasks.
- Treating the description as marketing copy instead of routing logic.
- Hiding assumptions.
- Inventing tool results or file contents.
- Overusing scripts when instructions are enough.
- Putting long examples directly in `SKILL.md` instead of `references/`.
