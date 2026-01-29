# API Response Format (cwsutil Standard)

## Overview

All API responses MUST follow the cwsutil unified response format. This is a **MANDATORY** project-wide standard.

## Response Structure

### Success Response

```json
{
  "code": "200",
  "message": "OK",
  "data": {}
}
```

### Error Response

```json
{
  "code": "10001",
  "message": "User not found - Id: 123",
  "error": null
}
```

## Field Specifications

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `code` | string | Yes | Localization code (HTTP or domain-specific) |
| `message` | string | Yes | Human-readable message (supports localization) |
| `data` | object/array | Success only | Response payload |
| `error` | string/null | Error only | Underlying error (debug mode only for 5xx) |

## Error Code Conventions

### HTTP Status Codes

| Code | Constant | Description |
|------|----------|-------------|
| `200` | `LocalCode_200` | Success |
| `400` | `LocalCode_400` | Bad Request |
| `401` | `LocalCode_401` | Unauthorized |
| `403` | `LocalCode_403` | Forbidden |
| `404` | `LocalCode_404` | Not Found |
| `500` | `LocalCode_500` | Internal Server Error |

### Domain Codes

- Use 5-digit codes starting from `10001`
- Define in `constants/errors.go`
- Initialize via `InitLocalData()`
- Pattern: `1XYYY` where X = module, YYY = error number

Example:
```go
// constants/errors.go
const (
    ErrUserNotFound      = "10001"  // User module
    ErrUserDuplicate     = "10002"
    ErrOrderNotFound     = "11001"  // Order module
    ErrOrderInvalid      = "11002"
)
```

## Debug Behavior

| Condition | `error` Field |
|-----------|---------------|
| 4xx errors | May include `EmbedError()` value |
| 5xx errors (DEBUG=false) | `null` |
| 5xx errors (DEBUG=true) | Underlying `err.Error()` |

## Implementation (Go/Gin)

### Handler Pattern

```go
// ALWAYS use WrapHandler
router.GET("/users/:id", cwsutil.WrapHandler(func(ctx *gin.Context) error {
    user, err := service.GetUser(ctx.Param("id"))
    if err != nil {
        return NewUserNotFoundError(ctx.Param("id"))
    }
    cwsutil.WriteResponse(ctx, http.StatusOK, user)
    return nil
}))
```

### Request Parsing

```go
// Body binding
var req CreateUserRequest
if err := cwsutil.ParseBody(ctx, &req); err != nil {
    return err  // Auto returns 400 localized error
}

// Query binding
var query ListUsersQuery
if err := cwsutil.ParseQuery(ctx, &query); err != nil {
    return err
}
```

## Related Rules & Agents

- See `skills/cwsutil-patterns/SKILL.md` for detailed library conventions
- See `skills/cwsutil-tech-docs/SKILL.md` for documentation templates
- Use **backend-engineer** agent for API implementation
- Use **code-reviewer** agent to verify response format compliance
