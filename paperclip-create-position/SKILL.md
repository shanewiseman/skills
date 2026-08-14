---
name: paperclip-create-position
description: >-
  Define, normalize, provision, or ticket a generic Paperclip organizational
  position from conversation context. Use when Codex must infer a position and
  its reporting line, responsibilities, supported Paperclip role, parent or
  leaf settings, adapter configuration, skills, heartbeat, information flow,
  creation gates, or verification criteria; create a Paperclip agent or hiring
  ticket when explicitly requested; or ask a concise clarification when the
  position cannot be inferred safely.
---

# Paperclip Create Position

Create one reusable, implementation-ready Paperclip position definition. Apply
it to a live agent or a hiring ticket only when the user authorizes that write.

Read [references/position-contract.md](references/position-contract.md)
completely before drafting a position, creating a ticket, or creating an agent.

## Resolve the request

Determine the requested outcome:

1. **Define** — return a position specification.
2. **Preview** — present the proposed agent or ticket without submitting it.
3. **Create a ticket** — create a self-contained hiring/configuration ticket.
4. **Create an agent** — provision and verify the position directly.
5. **Update** — amend an existing specification, ticket, or agent within the
   user's stated scope.

Do not convert a definition or preview request into a live write.

## Infer or clarify

Use the current conversation, company state, organization tree, and the target
manager's responsibilities to infer the position. Preserve established naming,
configuration, exclusions, permission boundaries, and information-flow rules.

Proceed without clarification when there is one well-supported interpretation
for all decision fields:

- position name and title;
- manager and reporting relationship;
- parent or leaf classification;
- responsibility and decision boundary;
- supported Paperclip role;
- requested operation and target company.

Ask one concise clarification when a missing value would materially change the
position or cause a live mutation against the wrong manager, company, or
authority level. Prefer a concrete recommendation in the question. Do not ask
about fields that the contract supplies deterministically.

## Build the position

Produce every required field from the contract. Keep organizational specificity
in `name`, `title`, `capabilities`, and managed instructions. Set `role` only to
a supported Paperclip role.

For a parent position, define the type of work it may delegate and the boundary
of its future branch. For a leaf position, state that it does not hire or create
skills. Do not invent explicit grants.

Write responsibilities as outcomes and decision ownership, not a list of tools.
Include inputs, outputs, escalation path, collaboration boundary, and completion
evidence when they are not obvious from the title.

## Plan information flow

Define the smallest useful path:

```text
board -> root executive -> responsible manager -> position
position -> responsible manager -> root executive -> board
```

Route cross-branch work upward through managers. Preserve material uncertainty,
dissent, dependencies, and risks in the position's output. Do not let a leaf
hire, create downstream tickets, or delegate outside its branch unless the user
explicitly changes the scope.

## Validate before writing

Before any Paperclip mutation:

1. Validate every explicit role against the supported role set.
2. Resolve the company, manager, and existing agent IDs from live state.
3. Confirm the manager's organization chain is healthy.
4. Search case-insensitively by exact name and stable slug.
5. Stop on duplicate, ambiguous, or unexpected branch state.
6. Confirm the create payload explicitly disables approval and sandbox bypass.
7. Confirm all required desired skills and the 60-second heartbeat are present.
8. Confirm the mutation is limited to the requested position or ticket.

Never use a historical ID from an example or prior company without live
readback.

## Create or ticket

Use the available Paperclip tools or skills and discover current operation
schemas before constructing calls.

For a live agent:

1. Create at most one position per requested operation unless the user asks for
   a set.
2. Send all deterministic configuration in the create request.
3. Retrieve the saved agent by its returned ID.
4. Verify accessible identity, responsibility, manager, status, chain health,
   parent/leaf settings, and duplicate state.
5. Apply the executor-specific verification rule from the contract.
6. Correct one safe mismatch when authorized; otherwise stop and record expected
   versus actual state.

For a ticket:

1. Make it self-contained and limited to the intended manager and immediate
   reports.
2. Include discrete preflight, duplicate, create, readback, deferred-verification,
   stop, and completion steps.
3. Include exact position responsibilities and information flow.
4. Do not refer to deleted or earlier tickets unless the user asks.
5. Do not create downstream hiring tickets unless explicitly requested.

## Report

Return the position manifest and the action taken. For live work, include the
saved agent or ticket identifier, manager, supported role, parent/leaf settings,
heartbeat, desired skills, verification performed, deferred board checks, and
remaining blockers.
