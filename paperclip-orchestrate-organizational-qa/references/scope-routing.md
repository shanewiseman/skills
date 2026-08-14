# Scope and routing contract

Use this contract to select the smallest defensible Paperclip issue tree.

## Contents

- [Routing principles](#routing-principles)
- [Organization-wide mode](#organization-wide-mode)
- [Bounded-subtree mode](#bounded-subtree-mode)
- [Selected-branches mode](#selected-branches-mode)
- [Single-chain mode](#single-chain-mode)
- [Coverage ledger](#coverage-ledger)
- [Challenge routing](#challenge-routing)
- [Examples](#examples)

## Routing principles

Start every Board workflow at the Chief of Staff unless the Board explicitly
selects a different root.

Construct paths from live `reportsTo` relationships:

1. Find each requested scope root.
2. Walk `reportsTo` upward until reaching the Chief of Staff.
3. Reject cycles, missing ancestors, unhealthy required nodes, or a path that
   terminates at a different root.
4. Reverse the chain for delegation.
5. For multiple scope roots, merge their complete chains into the minimal
   connected reporting tree.

Each parent may create or assign only tickets for its immediate reports. A
manager may synthesize descendants' work but may not impersonate them.

On the return path, preserve the same hierarchy while avoiding content
duplication. The lowest manager reconciling multiple specialist answers owns
the canonical technical work product. Each higher parent links that exact
canonical source, records a disposition, and communicates only material
additions, changes, challenges, disagreement, authority escalation, risk, and
next action. Accepted content remains in the canonical source by reference.
Do not impose response-length limits.

Scope controls participation. It does not authorize agent changes,
cross-branch shortcuts, or external consultation.

## Organization-wide mode

Use when the decision materially spans most organizational functions or the
Board requests a broad organizational answer.

Require the Chief of Staff to:

- enumerate every healthy rooted direct-report branch;
- create a coverage ledger before delegation;
- assign one ask-mode child to each materially relevant direct report;
- record why any branch is excluded;
- require each branch leader to repeat relevance selection within its branch;
- permit a specialist to abstain with a concrete reason;
- track whether each contribution materially changed the synthesis.

Do not force every leaf to produce filler. If the Board explicitly requires
every agent, create a ticket for each through the reporting hierarchy and allow
`substantive`, `limited`, `abstain`, or `not applicable` dispositions.

Create a separate executive challenge round after branch drafts. The Chief of
Staff sends challenge tickets to immediate reports, who route them downward as
needed and return disposition upward.

## Bounded-subtree mode

Use when one functional branch owns the decision or analysis.

Express the complete path:

```text
Chief of Staff -> ancestor 1 -> ... -> subtree leader
```

The Chief of Staff creates exactly one child for its next node. Each
intervening manager creates exactly one child for the next path node. The
subtree leader selects materially relevant immediate reports and continues
recursively only inside that subtree.

Do not consult another branch. Record outside expertise as a dependency,
assumption, evidence gap, or Board question.

Require a branch-level challenge before the subtree leader finalizes. At least
one relevant specialist must review a conflicting or interacting portion of
another specialist's contribution. A heading named "challenge" without a
recipient response is not a completed challenge.

## Selected-branches mode

Use when the question needs several functions but not the whole organization.

Examples include:

- security plus cloud operations;
- embedded engineering plus verification and validation;
- product plus accessibility plus software architecture.

Build the minimal union of complete Chief-of-Staff-to-scope-root paths. At each
fork, the common manager creates separate children for its immediate reports.

Require:

- branch-local independent responses;
- branch-local synthesis;
- cross-branch challenge routed through the lowest common manager;
- one final reconciliation with accepted, rejected, and deferred challenges.

Do not assign directly across sibling branches.

## Single-chain mode

Use for a narrowly bounded question that needs one specialist or one managerial
chain.

Preserve every node from the Chief of Staff to the specialist. Each node adds
only information appropriate to its responsibility:

- executives frame the decision and constraints;
- managers refine acceptance criteria and review completeness;
- the specialist supplies the domain answer;
- the answer returns upward through the same chain by source reference and
  material delta rather than full copy-forward.

Avoid multiplying tickets when no branching or challenge is useful. Require at
least one managerial review, but do not manufacture consensus from a single
specialist.

## Coverage ledger

Record before delegation:

| Field | Required value |
|---|---|
| Agent or branch | Live name and ID |
| Path | Complete root-to-node reporting path |
| Relevance | Material question this participant can answer |
| Disposition | selected, excluded, abstain, unavailable |
| Expected output | Bounded perspective or synthesis |
| Actual contribution | Substantive change, corroboration, dissent, or none |
| Evidence limits | Sources, missing inputs, or authority boundary |

Update the ledger after retrieval. Participation alone is not substantive
coverage.

## Challenge routing

Separate three stages:

1. **Independent response** — participants answer without seeing the emerging
   consensus.
2. **Draft synthesis** — the responsible manager identifies conflicts,
   assumptions, weak evidence, and high-impact interfaces.
3. **Challenge and disposition** — named reviewers receive specific draft
   claims, respond, and receive a recorded disposition before finalization.

When an upstream reviewer raises a material challenge after canonical
publication, route it back through the same immediate-report edges. The
canonical owner publishes a revised version or explicit addendum before review
continues. The upstream reviewer must not replace the canonical work product
with a new full summary.

Use a matrix:

| Challenge | Raised by | Routed through | Target claim | Evidence | Disposition | Change |
|---|---|---|---|---|---|---|

Allowed dispositions are `accepted`, `partially accepted`, `rejected with
rationale`, and `deferred with owner`.

Do not call a list of anticipated objections a completed challenge. Require
chronological evidence that the response preceded the final synthesis.

## Examples

### Broad

Question: recommend a secure, resilient fleet-update platform.

Mode: `organization-wide`.

Include all materially affected executive branches, then relevant descendants.
Use security, product, architecture, cloud, embedded, data, test, requirements,
safety/compliance, operations, finance, vendor, accessibility, and support
perspectives where present. Preserve abstention and avoid claiming role
diversity is independent validation.

### Targeted subtree

Question: define Phase 0 verification and release qualification for
interruption, recovery, offline operation, and deterministic reporting.

Mode: `bounded-subtree`.

Path:

```text
Chief of Staff
-> Chief Systems Engineering, Quality, Safety, and Compliance Officer
-> Director of Software Quality and Test Engineering
-> relevant quality/test specialists
```

Keep other branches as dependencies rather than participants.

### Intermediate

Question: define key custody, CI/CD signing, and emergency revocation operations
for release artifacts.

Mode: `selected-branches`.

Route through the complete security and cloud/DevOps paths. Add embedded or
compliance scope only when the decision actually depends on those branches.
