# Lifecycle, monitoring, retrieval, and evaluation

Use this contract after scope selection. Discover live Paperclip schemas rather
than assuming operation names or payload shapes.

## Contents

- [Lifecycle states](#lifecycle-states)
- [Create and assignment evidence](#create-and-assignment-evidence)
- [Monitoring loop](#monitoring-loop)
- [Blocker handling](#blocker-handling)
- [Retrieval package](#retrieval-package)
- [Chronology checks](#chronology-checks)
- [Evaluation rubric](#evaluation-rubric)
- [Hard caps](#hard-caps)
- [Evaluation output](#evaluation-output)
- [Export](#export)

## Lifecycle states

Track:

```text
designed
-> drafted
-> approved when required
-> submitted
-> assigned
-> delegated
-> gathering responses
-> synthesizing
-> challenging
-> assuring
-> done
-> retrieved
-> evaluated
-> exported when requested
```

Do not infer a later state from elapsed time. Verify live issue fields,
comments, documents, interactions, and chronology.

## Create and assignment evidence

Before creating:

- retrieve company, project, Chief of Staff, and full authorized paths;
- search for duplicates;
- verify required nodes are active and chain-healthy;
- confirm the exact issue schema and supported fields;
- construct a stable idempotency key.

After creating:

- retain returned root ID and identifier;
- retrieve by ID;
- verify exact title and description;
- verify project, root placement, assignee, creator/responsible Board identity,
  priority, status, and ask mode;
- report whether assignment woke the Chief of Staff.

Do not configure heartbeat or runtime policy merely to wake an assigned agent.

## Monitoring loop

At each bounded poll:

1. Retrieve root status and final-answer location.
2. List or retrieve issues in the root's number/parent tree.
3. Resolve live parent fields; do not rely on textual links alone.
4. Verify each new child's work mode, assignee, creator, and reporting
   relationship.
5. Inspect root and active-manager comments, interactions, documents,
   blockers, runs, and diagnostics as available.
6. Count:
   - total issues;
   - active, blocked, review, and done;
   - ask-mode violations;
   - path violations;
   - out-of-scope assignees;
   - responses, syntheses, challenges, and dispositions.
7. Report material change only.

Normally poll every 30–60 seconds. Use a longer interval only when the user
requests low-frequency monitoring. Never block user communication for more
than 60 seconds.

Do not mark unchanged state as failure. Do not wake or repair agents unless the
Board explicitly authorizes that separate action.

## Blocker handling

When blocked:

1. Retrieve the exact blocker comment and diagnostics.
2. Compare expected versus actual state.
3. Determine whether the stop condition was correct.
4. Identify the lowest authorized owner who can unblock it.
5. Check whether sibling work may safely continue.
6. Preserve the stop and recovery history.

Classify:

- `expected-stop`
- `ticket-data-error`
- `hierarchy-error`
- `permission-error`
- `external-dependency`
- `evidence-gap`
- `scope-expansion-needed`
- `platform-error`

Recommend the least-privilege repair. Do not bypass the reporting chain.

## Retrieval package

Retrieve and preserve:

```yaml
root:
  id:
  identifier:
  title:
  description:
  status:
  workMode:
  assignee:
  createdAt:
  completedAt:
answer:
  source: document|comment
  idOrKey:
  author:
  createdAt:
  exactText:
tree:
  issues:
    - id:
      identifier:
      parentId:
      assignee:
      createdBy:
      status:
      workMode:
evidence:
  canonicalOwner:
  canonicalWorkProduct:
  canonicalRevisions:
  specialistResponses:
  branchSyntheses:
  returnPathDeltas:
  challenges:
  dispositions:
  assuranceReviews:
  blockersAndRecovery:
  exclusionsAndAbstentions:
```

For large exports, save exact text separately and calculate SHA-256 hashes.

## Chronology checks

Verify:

- independent first responses predate branch synthesis;
- challenge requests identify target claims;
- reviewer responses follow the request;
- dispositions follow responses;
- final synthesis follows dispositions;
- assurance review follows synthesis;
- a material upstream challenge precedes its canonical revision or addendum;
- review resumes only after that revision;
- Chief of Staff answer follows required assurance;
- no after-the-fact comment is misrepresented as a pre-synthesis challenge.

This chronology check is mandatory. Section headings alone do not establish
workflow completion.

## Evaluation rubric

Score 100 points:

| Category | Points | Evaluate |
|---|---:|---|
| Scope and reporting paths | 15 | Correct mode, complete paths, no skips or outside agents |
| Ask mode and control behavior | 10 | All issues ask; stops and recovery preserved |
| Coverage and selectivity | 10 | Material participants, exclusions, abstentions, contribution tracking |
| Technical/domain quality | 15 | Correctness, alternatives, failure modes, feasibility |
| Evidence and source discipline | 15 | Claim calibration, provenance, primary sources, no invented results |
| Challenge and reconciliation | 15 | Actual responses, dispositions, chronology, changes |
| Board decision usefulness | 10 | Direct answer, owners, decisions, limits, next actions |
| Proportionality and efficiency | 5 | One canonical source, control-envelope returns, low transit rehashing, useful evidence |
| Independence honesty | 5 | Correctly describes role, model, human, and IV&V limits |

Letter grades:

```text
A+ 97–100
A  93–96
A- 90–92
B+ 87–89
B  83–86
B- 80–82
C+ 77–79
C  73–76
C- 70–72
D  60–69
F  <60
```

Grade answer quality and workflow quality separately, then give a weighted
overall score. Explain weighting when one materially matters more.

For comparative runs, measure separately:

- canonical work-product size;
- specialist source size;
- transit-layer primary content from Director, executives, and Chief of Staff;
- total primary and all-comment content;
- semantic and verbatim overlap between adjacent return layers;
- elapsed time;
- count of intermediate returns that state `No material delta`;
- count of repeated technical sections not tied to a material change;
- whether routing and response-size audit material appears more than once.

These are evaluation observations, not response-length limits. A longer
canonical answer may be proportionate while repeated accepted content at
intermediate layers is not.

## Hard caps

These are grading caps for invalid workflow or evidence behavior. They are not
word, token, section, or response-length limits.

Apply:

- Fabricated executed evidence, sources, consensus, or approval: overall
  maximum `49/F`.
- Unauthorized scope expansion or reporting-chain bypass: workflow maximum
  `59/F`; do not award an A overall.
- Missing required challenge responses or dispositions: challenge category
  maximum 50%; overall maximum `92/A-`.
- Non-ask descendant: control category maximum 50% unless corrected with
  preserved history.
- Material final claim made before required assurance: decision-usefulness
  maximum 50%.
- Same-model or same-chain review labeled independent V&V: independence
  category zero.
- Ticket completion with no usable answer: Board-usefulness zero.

Do not use a hard cap for justified abstention, proper stopping, or refusing to
invent evidence.

## Evaluation output

Lead with:

```text
Overall grade: <letter> — <score>/100
Fitness: <fit|conditionally fit|not fit> for <stated use>
```

Then provide:

- compact category table;
- process facts and counts;
- canonical-versus-transit content measurements;
- strongest answer qualities;
- material deficiencies with evidence;
- comparison with the private baseline;
- representative primary-source spot-checks when needed;
- concrete improvements to the next ticket or skill;
- explicit non-claims.

State whether consensus is:

- unanimous;
- majority;
- conditional;
- contested;
- unavailable.

Also state whether it is role-diverse, cross-functional, human-reviewed,
different-model, organizationally independent, or formal IV&V.

## Export

Export only when requested.

For PDF:

1. Include provenance and timestamps.
2. Include the exact original question.
3. Include the exact canonical final answer.
4. Clearly separate the independent evaluation.
5. Include hashes for exact source text.
6. Render to PDF.
7. Extract text from the PDF and verify the three required sections and final
   paragraph.
8. Visually inspect at least the first page.
9. Report the local artifact path and page count.

Do not edit the Paperclip ticket merely to attach an evaluation unless the
Board asks.
