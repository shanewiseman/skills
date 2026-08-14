# Paperclip position contract

Use this contract for every position produced by `paperclip-create-position`.

## Contents

- [Required manifest](#required-manifest)
- [Supported Paperclip roles](#supported-paperclip-roles)
- [Parent and leaf settings](#parent-and-leaf-settings)
- [Adapter and instructions defaults](#adapter-and-instructions-defaults)
- [Run policy](#run-policy)
- [Required skills](#required-skills)
- [Responsibility design](#responsibility-design)
- [Inference rules](#inference-rules)
- [Preflight and duplicate gate](#preflight-and-duplicate-gate)
- [Create payload](#create-payload)
- [Verification boundary](#verification-boundary)
- [Stop conditions](#stop-conditions)
- [Ticket requirements](#ticket-requirements)
- [Completion evidence](#completion-evidence)

## Required manifest

```yaml
position:
  name: <organizational name>
  title: <human-facing title>
  role: <supported Paperclip role>
  reportsTo:
    id: <resolved live agent ID>
    name: <manager name>
  parent: <true|false>
  capabilities: >-
    <responsibility, decision ownership, outputs, and escalation boundary>
  informationFlow:
    inputsFrom:
      - <manager or approved collaborators>
    outputsTo:
      - <manager>
    crossBranchRouting: through-management
  permissions:
    canCreateAgents: <true for parent; false for leaf>
    canCreateSkills: <true for parent; false for leaf>
```

Use `reportsTo: null` only for an explicitly authorized root agent. Resolve IDs
from live company state before creating or updating anything.

## Supported Paperclip roles

Use only:

```text
ceo
cto
cmo
cfo
security
engineer
designer
pm
qa
devops
researcher
general
```

Never use a specialized title such as `analyst`, `architect`, `director`,
`manager`, `embedded`, `cloud`, or `systems` as the Paperclip role.

Map by primary function:

| Position function | Paperclip role |
|---|---|
| Root CEO or equivalent root executive | `ceo` |
| Chief technology executive | `cto` |
| Marketing executive | `cmo` |
| Finance executive | `cfo` |
| Security leadership or security specialist | `security` |
| Software, systems, embedded, architecture, data, or integration engineering | `engineer` |
| UX, interaction, accessibility, or visual design | `designer` |
| Product leadership or product management | `pm` |
| Quality, test, verification, validation, or test assurance | `qa` |
| Cloud platform, SRE, release engineering, infrastructure, or DevOps | `devops` |
| Technical research, evidence gathering, or experimental investigation | `researcher` |
| Business analysis, systems analysis, program coordination, compliance, governance, or unmatched functions | `general` |

Use the specific organizational function in the name, title, capabilities, and
instructions. Use `general` when more specific supported roles would
misrepresent the position.

Validate all role fields immediately before submission. If live Paperclip
advertises a different role contract, use the live contract and explain any
required normalization.

## Parent and leaf settings

Parent:

```yaml
permissions:
  canCreateAgents: true
  canCreateSkills: true
```

Leaf:

```yaml
permissions:
  canCreateAgents: false
  canCreateSkills: false
```

These are legacy operational settings, not membership grants. Do not represent
them as equivalent to protected configuration authority.

Preserve any platform-created task-assignment grant unless the user explicitly
requests a supported change. Parent agents must be able to receive and delegate
future work. Leaf instructions must constrain work to their branch even when
the platform supplies task-assignment capability by default.

Do not add, configure, or verify `agents:configure` or `skills:create` grants
unless the user explicitly requests them. Do not add `agent_config:read` as a
grant; it is an internal authorization action rather than an assignable
permission key.

## Adapter and instructions defaults

Use:

```yaml
adapterType: codex_local

adapterConfig:
  model: gpt-5.6-sol
  search: false
  fastMode: false
  graceSec: 15
  timeoutSec: 0
  dangerouslyBypassApprovalsAndSandbox: false
  paperclipSkillSync:
    desiredSkills:
      - paperclipai/paperclip/paperclip
      - paperclipai/paperclip/paperclip-converting-plans-to-tasks
      - paperclipai/paperclip/paperclip-create-agent
      - paperclipai/paperclip/para-memory-files

instructionsBundle:
  mode: managed
  entryFile: AGENTS.md
```

Always send `dangerouslyBypassApprovalsAndSandbox: false` explicitly. Omission
is not equivalent to disabling it.

Do not copy unrelated adapter flags from a manager. Do not enable approval,
sandbox, workspace-command, or host-command bypasses.

If the user establishes a different safe adapter or model for the target
company, apply that explicit current context instead of these defaults and
record the deviation.

## Run policy

Use:

```yaml
runtimeConfig:
  heartbeat:
    enabled: true
    intervalSec: 60
    wakeOnDemand: true
    cooldownSec: 10
    maxConcurrentRuns: 1
    skipTimerWhenNoActionableWork: true
```

Verify the saved effective policy when the executor has access. A known
mismatch is a stop condition.

## Required skills

Configure exactly these desired skill keys unless the user explicitly changes
the current company standard:

```text
paperclipai/paperclip/paperclip
paperclipai/paperclip/paperclip-converting-plans-to-tasks
paperclipai/paperclip/paperclip-create-agent
paperclipai/paperclip/para-memory-files
```

Do not substitute a catalog display name for a desired-skill key. Validate
availability and warnings when the executor can access the skill endpoint.

## Responsibility design

Write one concise capabilities statement that covers:

1. the domain owned;
2. decisions or analyses produced;
3. expected evidence or artifacts;
4. escalation and reporting boundary;
5. material risks, uncertainty, and dissent that must be preserved.

For managers, also describe the classes of work routed to future reports. For
leaves, state the focused contribution without assigning hiring authority.

Example:

> Model business processes, actors, data flows, rules, dependencies, and the
> relationship between operational needs and system behavior. Produce
> traceable analysis that connects stakeholder needs to product and system
> outcomes, and escalate unresolved product-policy conflicts to the responsible
> manager.

## Inference rules

Infer a position when the conversation identifies:

- a domain or gap in coverage;
- the intended manager or an unambiguous branch;
- whether the position will manage reports;
- an authorized output mode.

Derive a clear name and responsibility from that evidence. Preserve explicit
user exclusions and do not resurrect removed positions.

Ask for clarification when:

- two managers or branches are equally plausible;
- parent versus leaf status changes the intended authority;
- the user has not distinguished a design/preview from a live write;
- the target company cannot be resolved;
- two supported Paperclip roles would materially change expected behavior.

Ask only for the decision that cannot be inferred. Recommend the safest likely
choice in the question.

## Preflight and duplicate gate

Before creation:

1. Retrieve the target company and manager.
2. Verify exact manager ID, expected name/title/role, active status, and healthy
   organization chain.
3. For a manager executing the work, verify `canCreateAgents: true`.
4. Verify the expected adapter, desired skills, and heartbeat on the manager
   when accessible.
5. List company agents and current direct reports.
6. Search case-insensitively by exact name and stable slug.
7. Stop on an ambiguous match or unexpected branch member.
8. Reuse and verify a valid exact match rather than creating a duplicate.

Never delete or recreate an unexpected agent automatically.

## Create payload

Supply all supported fields in one create request:

```yaml
name: <exact name>
title: <exact title>
role: <validated supported role>
reportsTo: <resolved manager ID>
capabilities: <approved responsibility>
permissions:
  canCreateAgents: <parent boolean>
  canCreateSkills: <parent boolean>
adapterType: codex_local
adapterConfig: <complete safe adapter configuration>
runtimeConfig: <complete heartbeat configuration>
```

Use the current live create schema. Adapt field nesting only when schema
discovery shows that Paperclip requires it.

## Verification boundary

Always verify through accessible creation response and ordinary readback:

- returned ID and exact identity;
- title and supported role;
- approved capabilities;
- manager and reporting chain;
- status and organization-chain health;
- parent/leaf settings;
- duplicate and branch counts.

When the board or root agent has protected read access, also verify:

- adapter and model fields;
- the bypass flag is false;
- runtime and heartbeat fields;
- managed instructions entry file;
- desired and effective skills;
- empty skill and bundle warnings.

When a parent agent lacks protected peer-configuration readback:

- do not broaden its grants;
- do not make that denial a stop condition;
- record the protected fields as `board verification deferred`;
- include child ID and expected values;
- continue to the next approved sibling only when no known mismatch exists.

Deferral applies only to inaccessible readback. If a create response or any
accessible response exposes an unsafe or incorrect saved value, stop. Do not
ignore a known mismatch. Route correction and authoritative verification to the
board or root agent.

## Stop conditions

Stop and record expected versus actual state when:

- manager preflight fails;
- company, manager, or operation scope is ambiguous;
- a role is unsupported;
- a duplicate or ambiguous agent exists;
- creation returns an incomplete record;
- reporting relationship or organization chain is wrong;
- responsibility differs materially from the approved position;
- parent/leaf settings do not persist;
- a known unsafe adapter or runtime value exists;
- a requested skill is known to be missing or erroneous;
- the mutation would affect another branch;
- an unexpected mutation occurs.

Do not stop solely because a parent cannot access protected peer-configuration
readback. Defer that verification as described above.

## Ticket requirements

A hiring ticket must include:

- objective and strict scope;
- existing manager identity and responsibility;
- complete position manifests;
- adapter, instructions, heartbeat, skills, and parent/leaf settings;
- information flow;
- manager preflight;
- sequential duplicate/create/readback steps;
- accessible verification and board-deferred verification;
- acceptance counts;
- stop conditions;
- completion evidence;
- prohibition on unauthorized grandchildren or downstream tickets.

Make each ticket independently executable. Do not rely on a deleted, prior, or
parent ticket for essential requirements unless the user explicitly requests
that dependency.

## Completion evidence

Record:

- agent or ticket identifier;
- name, title, supported role, and manager;
- responsibility;
- parent/leaf settings;
- heartbeat and desired skills;
- accessible verification results;
- protected checks completed by the board;
- protected checks deferred to the board;
- corrections attempted;
- final direct-report and duplicate counts;
- any remaining blocker.
