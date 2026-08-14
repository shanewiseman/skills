---
name: paperclip-orchestrate-organizational-qa
description: >-
  Design, create, assign, monitor, retrieve, and evaluate Paperclip question
  workflows that route a Board question through an existing reporting
  hierarchy. Use for organization-wide consensus, one bounded subtree, a
  selected set of branches, or any intermediate scope; for drafting or
  submitting a self-contained ask-mode root ticket to the Chief of Staff; for
  preserving every manager-to-direct-report edge during delegation; for
  limit-free reference-and-delta synthesis through the return path; for
  monitoring blockers and completion; or for pulling, grading, comparing, and
  optionally exporting the resulting answer.
---

# Paperclip Organizational Q&A

Orchestrate a Board question through the smallest defensible portion of an
existing Paperclip organization. Preserve reporting-chain accountability while
producing an evidence-aware answer rather than a transcript dump.

Read [references/scope-routing.md](references/scope-routing.md) completely
before selecting participants or paths.

Before drafting or creating a ticket, read
[references/root-ticket-contract.md](references/root-ticket-contract.md)
completely.

Before monitoring, retrieving, grading, or exporting a run, read
[references/lifecycle-evaluation.md](references/lifecycle-evaluation.md)
completely.

## Resolve the requested operation

Classify the request:

1. **Design** — recommend scope, paths, workflow, and deliverables.
2. **Draft** — produce a complete root-ticket proposal without submitting it.
3. **Preview then create** — present the exact ticket and wait for approval.
4. **Create and assign** — submit the approved ticket and assign its root.
5. **Operate** — create, assign, monitor, retrieve, and report the result.
6. **Monitor** — inspect a live issue tree without changing it.
7. **Retrieve** — pull the exact question, answer, and execution evidence.
8. **Evaluate** — grade the answer and process against a predeclared rubric.
9. **Export** — package exact source material and evaluation when requested.

Do not turn design, draft, review, monitor, or retrieve requests into live
mutations. Treat "create," "submit," "assign," and "run" as authorization for
the corresponding ticket operations, not for agent or permission changes.

## Discover live state

Use the available Paperclip MCP operations. Discover current schemas before
constructing calls.

1. Resolve the active company and project.
2. Retrieve active agents, IDs, `reportsTo`, status, role, and chain health.
3. Identify the named Chief of Staff/root executive.
4. Build the live reporting tree from IDs, not remembered names.
5. Resolve the exact path from the Chief of Staff to every candidate scope
   root.
6. Search current issues for an exact or materially duplicate request.
7. Stop on ambiguous companies, projects, roots, duplicate tickets, unhealthy
   required nodes, cycles, missing managers, or an unresolvable path.

Never reuse IDs from examples, deleted projects, or earlier companies.

Do not create, reconfigure, grant permissions to, pause, resume, or delete
agents under this skill. Report a hierarchy or permission defect as a blocker.

## Select scope

Choose one routing mode from the scope reference:

- `organization-wide`
- `bounded-subtree`
- `selected-branches`
- `single-chain`

Prefer the narrowest scope that can answer the decision. Treat broad coverage
as consideration of all relevant functions, not mandatory filler from every
agent. If the Board explicitly requires every active agent, allow justified
abstention and track contribution materiality.

For a targeted subtree, still assign the root ticket to the Chief of Staff.
Express every intervening reporting node:

```text
Chief of Staff -> ...each ancestor... -> designated subtree leader
```

Do not let the Chief of Staff or an ancestor assign directly to a lower
descendant. Each agent creates tickets only for its immediate reports.

For selected branches, use the minimal union of complete root-to-scope paths.
Route cross-branch challenges through the lowest common manager; never create a
shortcut edge.

## Record an unbiased evaluation baseline

Before submission, privately record:

- the decision being requested;
- the essential answer elements;
- likely evidence and uncertainty;
- unacceptable claims;
- expected participant functions;
- the grading rubric from the lifecycle reference.

Do not place an expected conclusion in the ticket. Use this baseline later to
compare what was produced with what the question required.

## Draft the root ticket

Use the root-ticket contract. Make the issue independently executable and
self-contained.

Require:

- a precise question and decision boundary;
- the chosen mode, explicit scope roots, and complete reporting paths;
- an intake record and coverage ledger;
- `workMode: ask` on the root and every descendant;
- manager-to-direct-report delegation only;
- relevance selection, exclusions, abstentions, and contribution tracking;
- independent specialist responses before synthesis;
- a draft synthesis followed by an evidenced challenge round;
- a challenge-disposition matrix before finalization;
- one authoritative canonical technical work product, followed by
  control-envelope assurance rather than alternate summaries at each
  management boundary;
- calibrated claims and primary-source grounding where available;
- a proportionate Board decision record plus traceable canonical evidence;
- stop conditions and completion evidence.

Distinguish role-diverse review from independent validation. Do not call
same-model, same-chain agent agreement independent V&V.

## Preserve detail without copy-forward

Treat the reporting hierarchy as the routing, challenge, and decision-control
plane. Treat specialist evidence and the canonical synthesis as the content
plane.

- Require specialists to produce complete, durable source answers.
- Designate the lowest responsible manager that reconciles multiple specialist
  answers as the canonical owner. Require that manager to publish exactly one
  identified canonical technical work product, preserving dissent and
  provenance.
- Once a canonical work product exists, forbid intermediate reviewers from
  publishing another technical summary. Require a control envelope containing
  only: disposition, exact canonical source, material delta, challenge
  disposition, authority or risk escalation, and next action.
- Keep accepted technical content in the canonical source by reference. A
  reviewer may restate a claim only to change, reject, or challenge it, and
  must express the old and new position or the exact question under challenge.
- When there is no material delta, require the literal statement `No material
  delta` plus the source and next action. Decision complexity does not justify
  repeating unchanged architecture, alternatives, invariants, migration,
  evidence gates, or specialist analysis.
- Route a material challenge back through immediate-report edges. Require the
  canonical owner to publish a revised canonical version or explicit addendum
  before upward review resumes. The challenger links that revision rather than
  writing a replacement synthesis.
- Permit the Chief of Staff to create the sole audience-specific Board record:
  the requested decision, recommended disposition, strongest reasons,
  conditions and reversal triggers, unresolved Board choices, owners, and a
  canonical link. Do not turn it into another technical appendix.
- Record routing, chronology, participation, and response-size audits once in a
  separate audit comment or retrieval package. Do not repeat them in Director,
  executive, or Board decision returns unless the Board asked for that audit.
- Do not impose word, token, section, or response-length limits unless the
  Board explicitly requests them.

Require each management layer to state only what it added, changed, rejected,
challenged, or left unresolved. A renamed, condensed, expanded, or lightly
paraphrased copy is not a material delta.

## Preview or create

If approval was requested, show the exact title, description, project,
assignee, priority, status, work mode, and scope paths. Stop until approval.

For live creation:

1. Re-run company, project, Chief of Staff, path, health, and duplicate
   preflight.
2. Create one root issue with:
   - resolved project ID;
   - `status: todo`;
   - `workMode: ask`;
   - Chief of Staff assignee ID unless the Board explicitly names another
     root;
   - Board creator/responsible identity when supported;
   - a caller-stable idempotency key.
3. Retrieve the saved issue by returned ID.
4. Verify identifier, exact title, complete description, project, assignee,
   root placement, status, and ask mode.
5. Report the identifier and effective state.

Do not create descendant tickets yourself. The root ticket instructs the
organization to create them through its reporting chain.

## Monitor without taking over

Monitor only when requested or when operating the full lifecycle.

- Poll at bounded intervals, normally 30–60 seconds.
- Keep user-facing updates under 60 seconds apart during active monitoring.
- Inspect root state, descendant state, modes, parents, assignees, comments,
  interactions, documents, blockers, diagnostics, and active runs when
  available.
- Verify new descendants use ask mode and follow immediate-report edges.
- Treat unchanged state as normal.
- Diagnose a blocker read-only before recommending action.
- Do not bypass a stopped manager, rewrite child work, broaden scope, or change
  agents to force progress.

If an authorized ticket-field correction is obvious and reversible, present
the exact correction unless the Board already authorized live repair. Preserve
the issue history.

Stop monitoring on `done`, `cancelled`, a user pause, or a blocker that needs
new authority or external state.

## Retrieve the result

Pull:

- the exact root description;
- the final root answer or canonical answer document;
- all descendant issues and parent relationships;
- status, work mode, assignee, creator, and timestamps;
- specialist responses, branch syntheses, challenge exchanges, assurance
  reviews, reference-and-delta handoffs, interactions, documents, and
  blocker/recovery history;
- participation, exclusion, abstention, and dissent records.

Prefer the canonical issue document when the run identifies one. Otherwise use
the final Chief of Staff comment. Preserve exact text and provenance. When
exporting, calculate content hashes and validate extracted output.

Do not treat linked issue mentions as proof of parentage, participation, or
review. Verify live issue fields and chronology.

## Evaluate and report

Apply the rubric and hard caps from the lifecycle reference.

Evaluate separately:

1. reporting-path and scope compliance;
2. ask-mode and stop-condition compliance;
3. participant relevance and coverage;
4. specialist contribution quality;
5. evidence and source discipline;
6. actual challenge and disposition before synthesis;
7. technical correctness and uncertainty;
8. decision usefulness and owner specificity;
9. proportionality, duplication, transit-layer rehashing, and cost;
10. independence limitations.

Compare the result with the private pre-submission baseline. State what
outperformed expectations, what was omitted, and what merely appeared complete.

When current, niche, regulated, safety-relevant, security-relevant, or
high-stakes claims matter, validate representative claims against primary
sources. Do not turn a spot-check into certification.

Return:

- an overall numeric and letter grade;
- category grades with evidence;
- a direct decision on whether the answer is fit for its stated use;
- strengths, deficiencies, and process deviations;
- recommended ticket/skill improvements;
- explicit limits on what the answer does not establish.

Export a PDF or other artifact only when requested. Include the exact original
question, exact final answer, provenance, and evaluation; never silently
rewrite source material.

## Global guardrails

- Refer to the user as **the Board** inside organizational tickets.
- Keep all descendant tickets in ask mode.
- Preserve dissent, abstention, uncertainty, and evidence gaps.
- Never invent product evidence, consensus, sources, thresholds, owners, or
  completed reviews.
- Never equate ticket completion with answer correctness.
- Never equate unanimity with independence.
- Never expand to another branch merely because it might be helpful; record the
  dependency and ask the Board when expansion changes scope.
- Keep the Board decision record proportionate to the decision; place detailed
  evidence in linked canonical sources.
- Never impose response-length limits unless the Board explicitly asks for
  them.
