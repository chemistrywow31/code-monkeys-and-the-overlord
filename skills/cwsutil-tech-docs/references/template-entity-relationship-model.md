# {{PROJECT}}: Entity Relationship Model

## Overview

- **Project**: {{PROJECT}}
- **Last Updated**: {{DATE}}
- **Audience**: Backend / Frontend / Data / QA / Operations

## Scope

### In Scope

- (List entities covered)

### Out of Scope

- (List entities not covered)

## Terminology & Assumptions

- (Domain-specific terms and their meanings)

## ERD (Mermaid)

> Use Mermaid for GitHub/Notion/Markdown preview compatibility.

```mermaid
erDiagram
    ENTITY_A ||--o{ ENTITY_B : "has_many"
    ENTITY_A {
        uuid id PK
        string name
        datetime created_at
    }
    ENTITY_B {
        uuid id PK
        uuid entity_a_id FK
        string status
        datetime created_at
    }
```

## Entity Dictionary

### Entity: EntityA

- **Purpose**: (What this entity represents)
- **Primary Key**: `id` (uuid)
- **Indexes**: (List indexes)
- **Relationships**: (List relationships)

| Field | Type | Nullable | Default | Constraints/Notes |
|-------|------|----------|---------|-------------------|
| id | uuid | No | gen_random_uuid() | PK |
| name | varchar(255) | No | | |
| status | varchar(50) | No | 'active' | CHECK (status IN (...)) |
| created_at | timestamp | No | now() | |
| updated_at | timestamp | No | now() | |

### Entity: EntityB

- **Purpose**: (What this entity represents)
- **Primary Key**: `id` (uuid)
- **Indexes**: (List indexes)
- **Relationships**: (List relationships)

| Field | Type | Nullable | Default | Constraints/Notes |
|-------|------|----------|---------|-------------------|
| id | uuid | No | gen_random_uuid() | PK |
| entity_a_id | uuid | No | | FK → entity_a(id) |
| created_at | timestamp | No | now() | |

## Relationships & Constraints

### One-to-One

- (List 1:1 relationships)

### One-to-Many

| Parent | Child | FK Column | On Delete |
|--------|-------|-----------|-----------|
| EntityA | EntityB | entity_a_id | CASCADE |

### Many-to-Many

- (List M:N relationships with junction tables)

### Foreign Key Constraints

| FK Name | From Table | To Table | On Delete | On Update |
|---------|------------|----------|-----------|-----------|
| fk_entity_b_entity_a | entity_b | entity_a | CASCADE | CASCADE |

### Unique Constraints

| Constraint Name | Table | Columns |
|-----------------|-------|---------|
| uq_entity_a_name | entity_a | name |

## Data Consistency & Transactions

### Consistency Requirements

- (List data consistency requirements)

### Transaction Boundaries

| Operation | Tables Involved | Isolation Level |
|-----------|-----------------|-----------------|
| Create Order | orders, order_items, inventory | SERIALIZABLE |

### Concurrency Control

- (Optimistic locking / Pessimistic locking strategies)

## Migration & Compatibility

### Schema Migration Strategy

- Tool: (golang-migrate / goose / etc.)
- Naming: `YYYYMMDDHHMMSS_description.sql`

### Backfill Requirements

- (Data migration needs)

### Backward Compatibility

- (How to handle breaking changes)

## Audit / Privacy / Compliance (If Applicable)

### PII Fields

| Table | Field | Classification |
|-------|-------|----------------|
| users | email | PII |

### Retention Policy

- (Data retention requirements)

### Audit Trail

- (Audit logging requirements)
