---
name: cwsutil-tech-docs
description: Generate technical documentation (domain rules, usecases, ER model, REST API interface) aligned with cwsutil conventions. Includes templates and initialization script.
---

# cwsutil Technical Documentation Generator

Generate standardized technical documentation for cwsutil-based services.

## Quick Start

Use the built-in script to generate blank templates, then fill in details based on your PRD/requirements.

```bash
python3 "skills/cwsutil-tech-docs/scripts/init_cws_docs.py" --project "your-service" --out "spec" --all
```

## Inputs to Collect

Before generating documentation, gather:

| Input | Source | Description |
|-------|--------|-------------|
| Project name | User | Project slug for document headers |
| Requirements | PRD/spec/RFC/issue | Existing requirements or need Q&A clarification |
| Domain rules | Business logic | Constraints, validations, invariants, key terms |
| Usecases | Functional requirements | Actor, preconditions, main/exception flows, outcomes |
| Data model | Database design | Entities, fields, constraints, transaction boundaries |
| API interface | API design | Endpoints, request/response, error codes, HTTP status |

## Output Artifacts

Generated to `spec/<project>/` (or `--out/<project>/`):

| File | Purpose |
|------|---------|
| `domain-rules.md` | Business domain rules and terminology |
| `usecases.md` | Usecase specifications with actors and flows |
| `entity-relationship-model.md` | ER diagram and data dictionary |
| `rest-api-interface.md` | RESTful API documentation |

## Script Usage

```bash
# Generate all documents
python3 scripts/init_cws_docs.py --project "my-service" --all

# Generate specific documents
python3 scripts/init_cws_docs.py --project "my-service" \
    --artifact domain-rules \
    --artifact usecases

# Custom output directory
python3 scripts/init_cws_docs.py --project "my-service" --out "docs/specs" --all

# Overwrite existing files
python3 scripts/init_cws_docs.py --project "my-service" --all --force
```

### Available Artifacts

| Artifact | Template | Output |
|----------|----------|--------|
| `domain-rules` | `template-domain-rules.md` | `domain-rules.md` |
| `usecases` | `template-usecases.md` | `usecases.md` |
| `er-model` | `template-entity-relationship-model.md` | `entity-relationship-model.md` |
| `rest-api` | `template-rest-api-interface.md` | `rest-api-interface.md` |

## Conventions (Strict)

### Response Format

All API response examples MUST align with cwsutil format:

```json
{
  "code": "200",
  "message": "OK",
  "data": {}
}
```

### Error Codes

- Use localization codes (string type)
- Domain codes: 5-digit starting from `10001`
- Manage centrally in `constants/errors.go` with `InitLocalData()`
- Always specify corresponding HTTP status

### Documentation Rules

1. **No Self-Invention**: Only organize/transcribe content from provided requirements
2. **No New Architecture**: Follow existing patterns in `rules/` and `skills/`
3. **Complete Mapping**: Every domain rule must map to validation + error code
4. **Mermaid ERD**: Use Mermaid syntax for ER diagrams (GitHub/Notion compatible)

## Template Structure

### Domain Rules Template

```markdown
# {{PROJECT}}: Domain Rules

## Terminology
- [Term]: [Definition]

## Domain Rules (From Requirements Only)
1. [Rule 1]
2. [Rule 2]

## Validation & Error Codes
| Rule | Validation | Code | HTTP Status |
|------|------------|------|-------------|
| Rule 1 | ... | 10001 | 400 |
```

### Usecase Template

```markdown
# {{PROJECT}}: Usecases

## UC-001: [Name]
- **Actor**: [Who triggers this]
- **Preconditions**: [Required state]
- **Main Flow**: [Step-by-step]
- **Exception Flow**: [Error handling]
- **Success Outcome**: [Expected result]
- **Failure/Error Codes**: [Code + HTTP status]
```

### ER Model Template

```markdown
# {{PROJECT}}: Entity Relationship Model

## ERD (Mermaid)
erDiagram
  ENTITY_A ||--o{ ENTITY_B : relates_to

## Entity Dictionary
### Entity: [Name]
| Field | Type | Nullable | Default | Constraints |
|-------|------|----------|---------|-------------|

## Relationships & Constraints
## Data Consistency & Transactions
## Migration & Compatibility
```

### REST API Template

```markdown
# {{PROJECT}}: RESTful API Interface

## Common Specifications
- Content-Type: application/json
- Pagination: limit/cursor
- Tracking: X-Request-Id

## Resources
### GET /v1/<resources>
### POST /v1/<resources>
### GET /v1/<resources>/{id}
### PATCH /v1/<resources>/{id}
### DELETE /v1/<resources>/{id}
```

## Workflow

1. **Initialize**: Run script to generate blank templates
2. **Gather**: Collect requirements from PM/stakeholder
3. **Fill**: Complete templates based on gathered information
4. **Review**: Use **architect** agent to validate against tech constraints
5. **Iterate**: Refine based on feedback
6. **Approve**: Get PM sign-off before implementation

## References

- `references/template-domain-rules.md`
- `references/template-usecases.md`
- `references/template-entity-relationship-model.md`
- `references/template-rest-api-interface.md`

## Related Resources

- `rules/api-response-format.md` → Mandatory response format
- `skills/cwsutil-patterns/SKILL.md` → cwsutil library patterns
- `agents/architect.md` → For validating specs
- `agents/product-manager.md` → For requirements gathering
