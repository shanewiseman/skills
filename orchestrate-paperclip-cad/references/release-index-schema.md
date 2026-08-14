# Release index contract

The Configuration Controller must produce `release-index.json` in the project workspace:

```json
{
  "schema": "paperclip.cad-release.v1",
  "project": {
    "title": "Project title",
    "root_issue": "PC-123",
    "revision": "R1",
    "technical_status": "technically_ready"
  },
  "artifacts": [
    {
      "id": "ART-001",
      "kind": "parametric_source",
      "path": "/absolute/workspace/path/source.py",
      "sha256": "64 lowercase hexadecimal characters",
      "revision": "R1",
      "authoritative": true
    },
    {
      "id": "ART-002",
      "kind": "step",
      "path": "/absolute/workspace/path/model.step",
      "sha256": "64 lowercase hexadecimal characters",
      "revision": "R1",
      "authoritative": true
    }
  ],
  "requirements": [
    {"id": "AC-001", "status": "passed", "evidence": "Issue/comment/artifact reference"}
  ],
  "reviews": [
    {
      "gate": "requirements",
      "status": "passed",
      "issue": "PC-124",
      "reviewer": "Requirements Challenger",
      "open_findings": {"critical": 0, "major": 0, "minor": 0}
    }
  ],
  "risks": [
    {"id": "RISK-001", "severity": "low", "status": "accepted", "description": "Known residual risk"}
  ],
  "authority": {
    "technical_ready": true,
    "print_authorized": false,
    "external_release_authorized": false
  }
}
```

## Required content

- At least one existing authoritative `parametric_source` artifact.
- At least one existing authoritative `step` artifact.
- Every file artifact has an absolute path, revision, size greater than zero, and matching SHA-256.
- Derived kinds may include `drawing`, `stl`, `3mf`, `bambu_project`, `gcode`, `glb`, `snapshot`, `requirements_matrix`, `validation_report`, and `release_dossier`.
- Every acceptance criterion appears exactly once with `passed` or an explicitly approved deviation. The validator accepts only `passed` for an automatic clean release.
- Required gates are `requirements`, `architecture`, `cad`, `dfam`, `validation`, `slicing`, `release`, and `release_adversarial`. A genuinely inapplicable gate may use `not_applicable` only with a nonempty `rationale`.
- Passed/relevant gates have zero open Critical and Major findings.
- Risks remain visible; acceptance must identify the deciding authority in the description or supporting issue.
- Authority flags distinguish technical readiness from printing and external release.

The file is a manifest and audit index, not a substitute for PC issue history or the artifacts themselves.
