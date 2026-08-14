# OpenAI Agent Skill Template

This repository contains two starting points:

1. `blank-skill/` — a generic reusable skill template with placeholders.
2. `example-release-readiness-reviewer/` — a filled example showing how the same structure looks for a real workflow.

A skill is a directory anchored by `SKILL.md`. Optional folders can hold scripts, references, assets, tests, and OpenAI-specific metadata under `agents/openai.yaml`.

## Quick start

1. Copy `blank-skill/` to a new folder named with your skill name, for example:

   ```bash
   cp -R blank-skill my-new-skill
   ```

2. Edit `my-new-skill/SKILL.md`:
   - Replace `YOUR_SKILL_NAME` with a kebab-case skill name.
   - Rewrite the `description` so it clearly says when to use the skill, what it produces, and when not to use it.
   - Fill in workflow steps, inputs, output contract, quality bar, and tool usage.

3. Add optional assets:
   - Put long rubrics or examples in `references/`.
   - Put templates in `assets/`.
   - Put deterministic helper scripts in `scripts/`.
   - Put trigger/eval cases in `tests/`.

4. For local Codex discovery, place your skill folder in one of the supported skill locations, commonly:

   ```text
   .agents/skills/<your-skill-name>/SKILL.md
   ```

5. Invoke explicitly during testing:

   ```text
   $your-skill-name Use this skill on the following input...
   ```

## Design rules

- Keep each skill focused on one job.
- Make the `description` behave like routing logic.
- Prefer instruction-only skills until you need deterministic code or external tooling.
- Put stable, detailed material in `references/` rather than bloating `SKILL.md`.
- Add scripts only for parsing, validation, generation, transformation, or calculations that should not be improvised.
- Add tests for both should-trigger and should-not-trigger prompts.
- Do not put secrets in skills.
