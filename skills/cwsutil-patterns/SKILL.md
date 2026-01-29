---
name: cwsutil-patterns
description: Patterns and conventions for cwsutil library (github.com/codeworks-tw/cwsutil). Covers HTTP handlers, response formats, localization, SQL/NoSQL repositories, and FSM workflows.
---

# cwsutil Library Patterns

Comprehensive reference for `github.com/codeworks-tw/cwsutil` project patterns, designed for Gin-based Go services.

## Module Overview

| Module | Purpose | When to Use |
|--------|---------|-------------|
| `cwsutil` | HTTP handler wrappers, unified response/error, localized responses | API handlers |
| `cwsbase` | Environment variables, localization, AES crypto, utilities | Config, crypto |
| `cwssql` | GORM SQL repository, where clause builder, JSON queries | PostgreSQL/SQLite |
| `cwsnosql` | MongoDB repository, lazy mongo, filter/updater builders | MongoDB |
| `cwsfsm` | Generic FSM step registry, transaction runner | Workflow orchestration |

## Environment Variables

### cwsbase

| Variable | Description | Example |
|----------|-------------|---------|
| `CRYPTO_KEY_HEX` | AES key (hex) | `openssl rand -hex 32` |
| `CRYPTO_IV_HEX` | AES IV (hex) | `openssl rand -hex 16` |
| `ENV` | Environment (`test`/`prod`) | `prod` |
| `IS_LOCAL` | Local mode toggle | `true`/`false`/`1`/`0` |
| `DEBUG` | Debug mode (error detail) | `true`/`false` |
| `LOCALIZATION_LANGUAGE` | Default language | `en`/`zh_tw`/`zh_cn` |

## HTTP Handler Patterns

### WrapHandler (Unified Error Handling)

```go
// ALWAYS wrap handlers for consistent error responses
router.GET("/users/:id", cwsutil.WrapHandler(func(ctx *gin.Context) error {
    user, err := service.GetUser(ctx.Param("id"))
    if err != nil {
        // Return CWSLocalizedErrorResponse for localized error
        return cwsutil.NotFoundResponse.WithMessage("User not found")
    }

    // Write success response
    cwsutil.WriteResponse(ctx, http.StatusOK, user)
    return nil
}))
```

### Error Propagation Flow

```
handler return error
    ↓
WrapHandler catches
    ↓
├── CWSLocalizedErrorResponse → WriteResponse (localized)
└── Other error → InternalServerError + panic (for logging)
```

### Request Binding

```go
// Body binding (JSON/XML/YAML/form)
var req CreateUserRequest
if err := cwsutil.ParseBody(ctx, &req); err != nil {
    return err  // Returns 400 with localized error
}

// Query binding
var query ListQuery
if err := cwsutil.ParseQuery(ctx, &query); err != nil {
    return err
}
```

## Response Format

### Success Response

```go
cwsutil.WriteResponse(ctx, http.StatusOK, data)
// Output:
// {
//   "code": "200",
//   "message": "OK",
//   "data": { ... }
// }
```

### Error Response

```go
cwsutil.WriteResponse(ctx, http.StatusNotFound,
    cwsutil.NotFoundResponse.WithMessage("User not found - Id: %s", id))
// Output:
// {
//   "code": "404",
//   "message": "User not found - Id: 123",
//   "error": null
// }
```

### Custom Domain Error

```go
// Define in constants/errors.go
var ErrUserNotFound = cwsutil.NewCWSLocalizedErrorResponse(
    http.StatusNotFound,
    "10001",
)

// Usage
return ErrUserNotFound.WithMessage("User not found - Id: %s", id)
```

## Localization

### Initialize Default Messages

```go
func init() {
    cwsutil.InitBasicLocalizationData()
}
```

### Add Custom Domain Codes

```go
// Define custom localization data
customLocalization := `{
    "10001": {
        "en": "User not found",
        "zh_tw": "找不到使用者"
    },
    "10002": {
        "en": "Duplicate user",
        "zh_tw": "使用者已存在"
    }
}`

cwsutil.SetLocalizationData(customLocalization)
```

### Get Localized Message

```go
msg := cwsbase.GetLocalizationMessage("10001", userId)
```

## cwsbase Utilities

### Environment

```go
// Type-safe env reading
port := cwsbase.GetEnv[int]("PORT", 8080)
debug := cwsbase.GetEnv[bool]("DEBUG", false)
secret := cwsbase.GetEnv[string]("SECRET")  // Fatal if not set

// Environment info
info := cwsbase.GetEnvironmentInfo()
// Returns: ENV, DEBUG, IS_LOCAL
```

### Crypto (AES-CBC)

```go
// Encrypt map to base64 URL-encoded string
encrypted := cwsbase.EncryptMap(map[string]any{
    "user_id": "123",
    "exp":     time.Now().Add(24 * time.Hour).Unix(),
})

// Decrypt back to map
decrypted := cwsbase.DecryptToMap(encrypted)
```

### Common Utilities

```go
cwsbase.ToSnakeCase("UserName")           // "user_name"
cwsbase.StructToMap(user)                 // map[string]any
cwsbase.StructToMapEscapeEmpty(user)      // Exclude empty fields
cwsbase.GetCurrentTimestamp()             // Unix timestamp
cwsbase.GetCurrentTimestampString()       // ISO-8601 string
cwsbase.IntToDateTime(timestamp)          // time.Time
```

## cwssql (GORM SQL Repository)

### Database Initialization

```go
// PostgreSQL (singleton)
db := cwssql.NewPostgresDB(connStr)

// SQLite
db := cwssql.NewSQLiteDB(filePath)

// Pool settings: MaxIdleConns=10, MaxOpenConns=100, ConnMaxLifetime=1h
```

### Base Models

```go
type User struct {
    cwssql.BaseIdModel    // uuid id (gen_random_uuid)
    cwssql.BaseTimeModel  // created_at, updated_at
    Name  string
    Email string
}
```

### Repository CRUD

```go
// Create repository
repo := cwssql.NewRepository[User](ctx, db)

// Get with filters
users, err := repo.GetAll(
    cwssql.Eq("status", "active"),
    cwssql.Gt("age", 18),
)

// Single record
user, err := repo.Get(cwssql.Eq("id", id))

// Upsert (conflict on PK → update)
err := repo.Upsert(&user, "created_at")  // Exclude columns

// Update
err := repo.Update(&user)

// Delete
err := repo.Delete(cwssql.Eq("id", id))

// Transaction
err := repo.Transaction(func(txRepo Repository[User]) error {
    if err := txRepo.Upsert(&user1); err != nil {
        return err
    }
    return txRepo.Upsert(&user2)
})
```

### WhereClause Builder

```go
// Basic conditions
cwssql.Eq("name", "John")
cwssql.Ne("status", "deleted")
cwssql.Gt("age", 18)
cwssql.Gte("score", 60)
cwssql.Lt("price", 100)
cwssql.Lte("quantity", 10)
cwssql.In("status", []string{"active", "pending"})
cwssql.Nin("role", []string{"admin"})
cwssql.Like("name", "%john%")
cwssql.Between("created_at", start, end)
cwssql.IsNull("deleted_at")
cwssql.IsNotNull("verified_at")

// Combine
cwssql.And(
    cwssql.Eq("status", "active"),
    cwssql.Or(
        cwssql.Gt("score", 90),
        cwssql.Eq("vip", true),
    ),
)
```

### JSON/JSONB Queries

```go
cwssql.JSONContains("settings", `{"theme": "dark"}`)
cwssql.JSONBContains("metadata", `{"tags": ["go"]}`)
cwssql.JSONExtract("config", "$.database.host")
cwssql.JSONArrayContains("tags", "golang")
cwssql.JSONPathExists("data", "$.users[0].name")
```

## cwsnosql (MongoDB Repository)

### MongoDBRepository

```go
type UserPKey struct {
    TenantID string `bson:"tenant_id"`
    UserID   string `bson:"user_id"`
}

repo := cwsnosql.MongoDBRepository[UserPKey]{
    Url:            mongoURL,
    DbName:         "myapp",
    CollectionName: "users",
}

// Create unique index on PKey fields
repo.CreateSimpleUniqueAscendingIndex(ctx)

// Upsert
err := repo.Upsert(ctx, pkey, userDoc)

// Find
var user User
err := repo.Find(ctx, pkey, &user)

// With filter
err := repo.FindWithFilter(ctx, bson.M{"status": "active"}, &user)

// Exists
exists := repo.Exist(ctx, bson.M{"email": email})

// Delete
err := repo.Delete(ctx, pkey)
```

### LazyMongo (Advanced)

```go
lazyRepo := repo.ToLazyMongoRepository()

// Filter builder
filter := cwslazymongo.NewLazyMongoFilter().
    Eq("status", "active").
    Gte("created_at", startDate).
    In("tags", []string{"go", "api"}).
    All()

// Update builder
updater := cwslazymongo.NewLazyMongoUpdater().
    Set("status", "inactive").
    Inc("view_count", 1).
    Push("tags", "updated").
    All()

// Update many
err := lazyRepo.UpdateMany(ctx, filter, updater)
```

## cwsfsm (Finite State Machine)

### Step Registry

```go
type OrderContext struct {
    OrderID string
    Status  string
}

registry := cwsfsm.NewFSMStepRegistry[OrderContext]()

// Register steps
registry.SetFSMStep("validate", func(ctx context.Context, data *OrderContext) (cwsfsm.FSMStepName, error) {
    if !isValid(data.OrderID) {
        return "", errors.New("invalid order")
    }
    return "process", nil
})

registry.SetFSMStep("process", func(ctx context.Context, data *OrderContext) (cwsfsm.FSMStepName, error) {
    // Process order...
    data.Status = "processed"
    return "notify", nil
})

registry.SetFSMStep("notify", func(ctx context.Context, data *OrderContext) (cwsfsm.FSMStepName, error) {
    // Send notification...
    return "", nil  // Empty = done
})
```

### Run FSM

```go
transaction := cwsfsm.FSMStepTransaction[OrderContext]{
    NextStep: "validate",
    Data:     &OrderContext{OrderID: "123"},
}

err := cwsfsm.RunFSMSteps(ctx, registry, &transaction)
// Runs: validate → process → notify → done
```

## Documentation Patterns

When writing technical specs for cwsutil-based services:

1. **API Interface**: Response examples must follow `code/message/data` format
2. **Error Handling**: List domain codes (100xx) with HTTP status mapping
3. **Handler Design**: Describe error propagation via `WrapHandler`
4. **Data Layer**: Specify `Repository[T]` for SQL, `MongoDBRepository` for NoSQL
5. **Workflows**: Use `cwsfsm` step definitions for multi-step processes

## Related Resources

- `rules/api-response-format.md` → Mandatory response format rules
- `skills/cwsutil-tech-docs/SKILL.md` → Tech doc generation templates
- `skills/golang-patterns/SKILL.md` → General Go patterns
- `skills/backend-patterns/SKILL.md` → Backend architecture patterns
