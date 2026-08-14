# Eval Checklist

Use these checks when testing the skill.

## Trigger behavior

- Should-trigger prompts activate the skill.
- Should-not-trigger prompts do not activate the skill.
- Ambiguous prompts are handled with either a minimal clarifying question or visible assumptions.

## Workflow behavior

- Required inputs are checked.
- References are applied.
- Tool use is appropriate and not invented.
- Scripts are used only when deterministic processing is needed.

## Output behavior

- Output contract is followed exactly.
- Findings are evidence-backed.
- Risks and limitations are explicit.
- Next actions are concrete.
