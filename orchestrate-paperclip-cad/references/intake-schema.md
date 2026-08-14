# CAD intake contract

Create UTF-8 JSON with this shape:

```json
{
  "schema": "paperclip.cad-intake.v1",
  "title": "Short project title",
  "original_request": "Verbatim user request",
  "objective": "Outcome, not a presumed solution",
  "context": {
    "location": "Known geographic/environmental context",
    "subject_or_user": "Intended animal, person, equipment, or system",
    "installation": "Mounting/use context",
    "downstream": "Expected manufacturing/slicer target"
  },
  "constraints": ["Explicit user constraint"],
  "assumptions": ["Assumption requiring confirmation or verification"],
  "open_questions": ["Consequential unresolved question"],
  "research_questions": ["Fact that requirements development must verify"],
  "source_leads": [
    {"title": "Source title", "url": "https://example.org", "relevance": "Claim to verify"}
  ],
  "acceptance_criteria": [
    {"id": "AC-001", "text": "Testable outcome", "verification": "Evidence required"}
  ],
  "deliverables": [
    {"id": "DEL-001", "name": "Validated STEP", "description": "Required content"}
  ],
  "authority_boundaries": ["No printing without operator approval"]
}
```

## Normalization rules

- Preserve the original request exactly, including ambiguity or misspellings.
- Express the objective without locking in an unvalidated geometry.
- Separate facts, assumptions, questions, and external source leads.
- Give every acceptance criterion and deliverable a unique stable ID.
- Make criteria observable: dimension, load, interface, material/environment, maintenance, manufacturing, validation, or documentation evidence.
- Include requirements traceability, editable parametric source, validated STEP, derived manufacturing files, independent reviews, `release-index.json`, and a final dossier in deliverables.
- Include installation safety, maintenance, environmental exposure, biological/user suitability, and downstream tool compatibility when relevant.
- Never include secrets, tokens, private agent instructions, or an authorization to print/release that the user did not grant.

The renderer adds the fixed CoS orchestration and release-index directives. Do not duplicate them in user-derived requirements.
