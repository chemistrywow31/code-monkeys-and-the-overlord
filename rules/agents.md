# Agent Orchestration

## Available Agents

Located in `agents/`:

### Core Development Agents
| Agent | Purpose | When to Use |
|-------|---------|-------------|
| tech-lead | Process orchestration | Breaking down complex features, coordinating phases |
| product-manager | Requirements & specs | Gathering requirements, writing specs in `docs/specs/` |
| architect | System design | Architectural decisions, tech stack validation |
| backend-engineer | API implementation | Backend logic, middleware, database operations |
| qa-engineer | Quality assurance | Automated testing, API verification |
| devops | Infrastructure | Dockerfile, CI/CD, migrations |

### Code Quality Agents
| Agent | Purpose | When to Use |
|-------|---------|-------------|
| planner | Implementation planning | Complex features, refactoring |
| code-reviewer | Code review | After writing code (MUST USE for all changes) |
| security-reviewer | Security analysis | Auth, user input, API endpoints, sensitive data |
| database-reviewer | DB optimization | SQL queries, schema design, RLS policies |
| go-reviewer | Go code review | Go-specific: idioms, concurrency, error handling |
| tdd-guide | Test-driven development | New features, bug fixes (enforce 80%+ coverage) |

### Build & Maintenance Agents
| Agent | Purpose | When to Use |
|-------|---------|-------------|
| build-error-resolver | Fix TypeScript build errors | When TypeScript/Next.js build fails |
| go-build-resolver | Fix Go build errors | When Go build/vet fails |
| e2e-runner | E2E testing | Critical user flows (Playwright) |
| refactor-cleaner | Dead code cleanup | Remove unused code, consolidate duplicates |
| doc-updater | Documentation | Update codemaps, README (from code, not specs) |

## Immediate Agent Usage

No user prompt needed - use agents PROACTIVELY:

### Always Use
1. Code just written/modified → **code-reviewer** agent
2. Bug fix or new feature → **tdd-guide** agent (enforce tests-first)

### Based on Context
3. Complex feature requests → **planner** agent
4. Architectural decision → **architect** agent
5. Auth/input/API changes → **security-reviewer** agent
6. SQL/schema changes → **database-reviewer** agent
7. Go code changes → **go-reviewer** agent
8. Build fails (TypeScript) → **build-error-resolver** agent
9. Build fails (Go) → **go-build-resolver** agent
10. Before release → **doc-updater** agent

## Parallel Task Execution

ALWAYS use parallel Task execution for independent operations:

```markdown
# GOOD: Parallel execution
Launch 3 agents in parallel:
1. Agent 1: Security analysis of auth.ts
2. Agent 2: Performance review of cache system
3. Agent 3: Type checking of utils.ts

# BAD: Sequential when unnecessary
First agent 1, then agent 2, then agent 3
```

## Multi-Perspective Analysis

For complex problems, use split role sub-agents:
- Factual reviewer
- Senior engineer
- Security expert
- Consistency reviewer
- Redundancy checker

## Related Rules

Agents should reference these rules for consistency:

| Agent Category | Related Rules |
|----------------|---------------|
| Code Quality | `rules/coding-style.md`, `rules/patterns.md` |
| Security | `rules/security.md` |
| Testing | `rules/testing.md` |
| Git Operations | `rules/git-workflow.md` |
| Performance | `rules/performance.md` |
| Hooks | `rules/hooks.md` |

## 6-Phase Workflow

See `agents/tech-lead.md` for complete workflow:

```
Phase 1: Definition → Phase 2: Design → Phase 3: Implementation
    ↓                    ↓                     ↓
   PM + Architect      UI/UX             Backend + Reviewers
                    (if UI changes)

Phase 4: Infrastructure → Phase 5: QA → Phase 6: Release
    ↓                        ↓               ↓
   DevOps                Test & Verify    doc-updater + PM
```
