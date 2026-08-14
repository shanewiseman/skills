# Root ticket contract

Use this contract to draft a self-contained Paperclip root issue assigned to
the Chief of Staff.

## Contents

- [Required issue fields](#required-issue-fields)
- [Required description sections](#required-description-sections)
- [Specialist response contract](#specialist-response-contract)
- [Synthesis and challenge contract](#synthesis-and-challenge-contract)
- [Return-path synthesis contract](#return-path-synthesis-contract)
- [Board deliverable](#board-deliverable)
- [Stop conditions](#stop-conditions)
- [Completion criteria](#completion-criteria)
- [Compact template](#compact-template)

## Required issue fields

Resolve from live state:

```yaml
projectId: <live project UUID>
title: <specific decision-oriented title>
description: <complete contract below>
status: todo
workMode: ask
priority: <critical|high|medium|low>
assigneeAgentId: <live Chief of Staff UUID>
createdByUserId: <Board identity when supported>
responsibleUserId: <Board identity when supported>
idempotencyKey: <caller-stable key>
```

Use `allowDuplicate: false` when supported. Do not use a parent ID for the root.

## Required description sections

### Objective and directed question

State:

- the decision the Board needs;
- the exact question;
- system, product, or business context supplied by the Board;
- what a satisfactory answer enables;
- what the answer must not claim.

### Scope mode and paths

Name one routing mode and list:

- scope roots;
- complete reporting paths from the Chief of Staff;
- authorized branches and explicit exclusions;
- whether every active agent is required or relevance selection applies.

State that each node creates tickets only for immediate reports and that no
reporting node may be skipped.

### Mandatory ask mode

Require `workMode: ask` for the root and every descendant. Require the
instruction to be copied into each child description.

### Intake and coverage

Require the Chief of Staff to record:

- decision framing;
- facts, assumptions, open questions, constraints, and exclusions;
- a coverage ledger;
- expected outputs and decision owners.

### Delegation

Require:

- one child per selected immediate report;
- recursive selection through the authorized tree;
- a separate child for each materially distinct specialist contribution;
- explicit rationale for exclusion or abstention;
- no filler participation;
- no external subtree expansion without Board authorization.

### Independent response

Prevent participants from conforming to a draft before returning their first
bounded answer. Require them to separate:

- `[VF]` verified facts from supplied or live evidence;
- `[SRC]` externally sourced claims with primary citations;
- `[INF]` reasoned inference;
- `[PROP]` proposed design, criterion, or action;
- `[ASM]` assumption;
- `[GAP]` missing evidence or authority.

If search or sources are unavailable, label the claim or gap instead of
inventing support.

## Specialist response contract

Tailor the following to the question:

1. bounded conclusion and confidence;
2. facts and evidence used;
3. analysis, alternatives, and tradeoffs;
4. risks and failure modes;
5. objective criteria or recommended decision;
6. dependencies and authority boundaries;
7. dissent or abstention;
8. unresolved questions;
9. material contribution summary for the parent.

Do not impose word, token, section, or response-length limits. Require the
response to be proportionate to the evidence, uncertainty, risk, disagreement,
and decision complexity. Do not reward length or brevity by itself.

## Synthesis and challenge contract

At each branch:

1. Wait for selected independent responses or record a stop/abstention.
2. Produce a draft synthesis identifying agreements, conflicts, evidence
   strength, assumptions, dependencies, and omitted perspectives.
3. Select specific high-impact or weakly supported claims for challenge.
4. Route challenge requests only through immediate-report edges.
5. Obtain actual reviewer responses before finalizing.
6. Publish a challenge-disposition matrix.
7. Revise the synthesis and state what changed.

For organization-wide or selected-branch mode, repeat challenge and
reconciliation at the lowest common executive manager.

Do not label management review "independent V&V." State whether review is:

- role-diverse;
- cross-functional;
- managerial assurance;
- organizationally independent;
- human;
- different-model;
- formally independent V&V.

Use only labels supported by evidence.

## Return-path synthesis contract

Keep the complete management path while separating detailed content from
decision control.

1. Specialists publish complete, durable evidence in their own issue comment or
   an identified canonical document.
2. Designate the lowest responsible manager reconciling multiple selected
   specialist responses as the canonical owner. That manager publishes one
   clearly identified canonical technical work product preserving exact source
   links, dissent, uncertainty, rejected alternatives, and evidence gaps.
3. Once the canonical work product exists, every higher parent links that exact
   source and declares a disposition: `accept`, `accept with changes`, `reject`,
   or `blocked`.
4. Every higher parent uses a control envelope containing only what it added,
   changed, rejected, challenged, or left unresolved, plus authority or risk
   escalation and next action.
5. Accepted technical content remains in the canonical source. Do not restate
   its recommendation, alternatives, invariants, failure modes, migration,
   evidence gates, or specialist conclusions merely to provide context.
6. A reviewer may restate a claim only when changing, rejecting, or challenging
   it. Express the precise old and new position or the exact challenged claim.
7. If there is no material delta, require the literal statement `No material
   delta`. Complexity is not a reason to re-express unchanged content.
8. If an upstream challenge changes the answer, route it through immediate
   reports and require the canonical owner to publish a revised canonical
   version or addendum before review resumes. The reviewer links the revision
   instead of writing a replacement synthesis.

Use this envelope for every intermediate return after canonical publication:

```text
Disposition: Accept | Accept with changes | Reject | Blocked
Canonical source: <exact ticket comment or document>
Material delta: <only changed content, or "No material delta">
Challenge disposition: <claim, response, disposition, and canonical revision>
Authority or risk escalation: <decision and owner>
Next action: <owner, deliverable, and gate>
```

Do not impose a fixed length on any layer unless the Board explicitly requests
one. A renamed, condensed, expanded, or paraphrased copy is not a material
delta and does not satisfy upward assurance.

## Board deliverable

Require two layers:

### Decision record

Use the length required to make the Board's decision clear:

1. recommendation or answer;
2. decision requested from the Board;
3. strongest supporting evidence;
4. material risks and dissent;
5. assumptions and evidence gaps;
6. named owner roles and next actions;
7. explicit limits on what is established.

The Chief of Staff produces the only audience-specific summary above the
canonical technical work product. Link the canonical source and do not repeat
the technical appendix, routing chronology, participant roster, or
response-size audit unless the Board specifically requests them.

### Technical appendix

Include:

- coverage and contribution ledger;
- reporting-path traceability;
- branch syntheses;
- challenge-disposition matrix;
- alternatives and tradeoffs;
- evidence and source register;
- detailed requirements, architecture, test, cost, risk, or roadmap material
  appropriate to the question.

Store the technical appendix with the canonical work product. Do not regenerate
it independently at the Director, executive, and Chief of Staff levels.

Store routing verification, chronology, participation, and response-size
measurements once in a separate audit comment or retrieval package. Keep that
process evidence out of decision returns unless requested.

## Stop conditions

Stop the affected branch and report:

- missing, paused, ambiguous, or unhealthy required reporting node;
- child creation failure;
- wrong parent, assignee, project, goal, or work mode;
- reporting-node bypass;
- participation outside authorized scope;
- duplicate issue or unexpected branch;
- inability to preserve independent first responses;
- missing required synthesis, challenge response, or assurance review;
- evidence insufficient to answer without fabrication;
- a needed scope expansion, permission change, or agent mutation.

Record:

- expected state;
- actual state and evidence;
- affected issue;
- named unblock owner;
- safe next action;
- whether unaffected sibling work may continue.

Do not bypass a manager, change an agent, switch work mode, or silently omit the
missing contribution.

## Completion criteria

Complete only when:

- the root and every descendant are ask mode;
- live parent/assignee fields prove every reporting edge;
- all descendants are inside authorized scope;
- selected/excluded/abstaining agents are recorded;
- every selected contribution is complete or explicitly stopped;
- first responses precede synthesis;
- challenges name target claims and have responses;
- dispositions precede final synthesis;
- branch and executive assurance are complete;
- the Board decision record and appendix exist;
- each upward handoff links its source and states its disposition and material
  delta;
- every unchanged intermediate layer states `No material delta`;
- accepted canonical content is not re-expressed at intermediate layers;
- any material upstream challenge results in a canonical revision or addendum
  before review resumes;
- routing and response-size audit material is recorded once rather than copied
  into each decision return;
- claims remain calibrated to evidence;
- dissent, gaps, and independence limits are visible.

## Compact template

```markdown
# Objective

The Board asks: **<directed question>**

Decision enabled: <decision>.
Explicit non-claims: <limits>.

# Scope and reporting paths

Mode: `<mode>`.
Authorized paths:
- Chief of Staff -> <...> -> <scope root>

Use only live immediate-report delegation. Do not skip nodes or expand scope.

# Mandatory ask mode

This root and every descendant must use `workMode: ask`. Copy this requirement
into every child.

# Workflow

1. Frame the decision, facts, assumptions, gaps, exclusions, and coverage
   ledger.
2. Delegate through every reporting edge.
3. Obtain bounded independent responses with calibrated claim tags.
4. Draft branch syntheses.
5. Route specific challenges and obtain responses.
6. Publish challenge dispositions and revise.
7. Publish one canonical work product, then perform control-envelope upward
   assurance through the same paths.
8. Return a proportionate Board decision record and linked canonical technical
   evidence.

# Response requirements

<question-specific specialist and synthesis requirements>

Do not impose response-length limits. Require the canonical source link,
disposition, and only material deltas at every upward handoff. Require `No
material delta` when unchanged.

# Stop conditions

<copy applicable stop contract>

# Completion evidence

<copy applicable completion contract>
```
