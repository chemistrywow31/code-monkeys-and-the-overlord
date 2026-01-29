# {{PROJECT}}: RESTful API Interface

## Overview

- **Project**: {{PROJECT}}
- **Last Updated**: {{DATE}}
- **Base URL**: `https://api.example.com`
- **Authentication**: Bearer token / Session cookie / API key
- **Versioning**: `/v1` prefix / Header versioning

## Common Specifications

### Request Headers

| Header | Required | Description |
|--------|----------|-------------|
| Content-Type | Yes | `application/json` |
| Authorization | Conditional | `Bearer <token>` |
| X-Request-Id | Recommended | Request tracing ID |
| Idempotency-Key | Conditional | For POST/PUT idempotency |

### Pagination

All list endpoints support pagination:

```
?limit=20&cursor=<cursor_token>
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| limit | int | 20 | Items per page (max: 100) |
| cursor | string | null | Cursor for next page |

### Sorting

```
?sort_by=created_at&sort_order=desc
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| sort_by | string | created_at | Field to sort by |
| sort_order | string | desc | `asc` or `desc` |

### Response Format (cwsutil)

**Success Response**

```json
{
  "code": "200",
  "message": "OK",
  "data": {}
}
```

**Error Response**

```json
{
  "code": "10001",
  "message": "User not found - Id: 123",
  "error": null
}
```

### Error Codes

#### HTTP Status Codes

| Code | Message | Description |
|------|---------|-------------|
| 200 | OK | Success |
| 400 | Bad Request | Validation error |
| 401 | Unauthorized | Missing or invalid auth |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource not found |
| 500 | Internal Server Error | Server error |

#### Domain Codes (This Service)

| Code | HTTP Status | Description |
|------|-------------|-------------|
| 10001 | 404 | (TBD) |
| 10002 | 400 | (TBD) |

---

## Resources

> Each resource should include: List, Create, Get, Update, Delete (as applicable)

---

## Resource: (ResourceName)

### Data Model (Summary)

| Field | Type | Description |
|-------|------|-------------|
| id | uuid | Unique identifier |
| name | string | Resource name |
| status | string | Current status |
| created_at | datetime | Creation timestamp |
| updated_at | datetime | Last update timestamp |

---

### GET /v1/resources

**Purpose**: List all resources with pagination and filtering

**Query Parameters**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| limit | int | No | Items per page (default: 20) |
| cursor | string | No | Pagination cursor |
| status | string | No | Filter by status |

**Response 200**

```json
{
  "code": "200",
  "message": "OK",
  "data": {
    "items": [
      {
        "id": "550e8400-e29b-41d4-a716-446655440000",
        "name": "Example",
        "status": "active",
        "created_at": "2024-01-01T00:00:00Z"
      }
    ],
    "next_cursor": "eyJpZCI6IjEyMyJ9"
  }
}
```

---

### POST /v1/resources

**Purpose**: Create a new resource

**Request Body**

```json
{
  "name": "Example",
  "description": "Optional description"
}
```

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| name | string | Yes | 1-255 characters |
| description | string | No | Max 1000 characters |

**Response 201**

```json
{
  "code": "201",
  "message": "Created",
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Example",
    "status": "active",
    "created_at": "2024-01-01T00:00:00Z"
  }
}
```

**Error Responses**

| Code | HTTP Status | Condition |
|------|-------------|-----------|
| 400 | 400 | Validation error |
| 10001 | 400 | Duplicate name |

---

### GET /v1/resources/{id}

**Purpose**: Get a single resource by ID

**Path Parameters**

| Parameter | Type | Description |
|-----------|------|-------------|
| id | uuid | Resource ID |

**Response 200**

```json
{
  "code": "200",
  "message": "OK",
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Example",
    "status": "active",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
  }
}
```

**Error Responses**

| Code | HTTP Status | Condition |
|------|-------------|-----------|
| 404 | 404 | Resource not found |

---

### PATCH /v1/resources/{id}

**Purpose**: Partially update a resource (only provided fields are updated)

**Path Parameters**

| Parameter | Type | Description |
|-----------|------|-------------|
| id | uuid | Resource ID |

**Request Body**

```json
{
  "name": "Updated Name"
}
```

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| name | string | No | 1-255 characters |
| status | string | No | Valid status value |

**Response 200**

```json
{
  "code": "200",
  "message": "OK",
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Updated Name",
    "status": "active",
    "updated_at": "2024-01-02T00:00:00Z"
  }
}
```

**Error Responses**

| Code | HTTP Status | Condition |
|------|-------------|-----------|
| 400 | 400 | Validation error |
| 404 | 404 | Resource not found |

---

### DELETE /v1/resources/{id}

**Purpose**: Delete a resource

**Path Parameters**

| Parameter | Type | Description |
|-----------|------|-------------|
| id | uuid | Resource ID |

**Response 204**

No content

**Error Responses**

| Code | HTTP Status | Condition |
|------|-------------|-----------|
| 404 | 404 | Resource not found |
| 10002 | 400 | Cannot delete (has dependencies) |
