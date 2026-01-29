# {{PROJECT}}: Usecases

## Overview

- **Project**: {{PROJECT}}
- **Last Updated**: {{DATE}}

## Usecase Index

| ID | Name | Actor | Priority |
|----|------|-------|----------|
| UC-001 | (TBD) | (TBD) | (TBD) |

---

## UC-001: (TBD)

### Basic Information

- **Actor**: (Who triggers this usecase)
- **Priority**: (Critical / High / Medium / Low)
- **Frequency**: (How often this occurs)

### Preconditions

1. (Required state before execution)

### Main Flow (Happy Path)

1. Actor initiates...
2. System validates...
3. System performs...
4. System responds...

### Exception Flows

#### E1: Validation Failure

1. System detects invalid input
2. System returns error response with code `10001`
3. Usecase ends

#### E2: Resource Not Found

1. System cannot find requested resource
2. System returns error response with code `10002`
3. Usecase ends

### Success Outcome

- (Expected state after successful completion)

### Failure Outcomes & Error Codes

| Scenario | Code | HTTP Status | Message |
|----------|------|-------------|---------|
| Invalid input | 10001 | 400 | Validation failed |
| Not found | 10002 | 404 | Resource not found |

### Post-conditions

- (State changes after execution)

### Related Domain Rules

- DR-001: (Rule description)

---

## UC-002: (TBD)

(Copy structure from UC-001)
