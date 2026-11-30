# Supabase skills: provenance, compatibility and evaluation

Source: [supabase/agent-skills](https://github.com/supabase/agent-skills) at [c9be0e931b7930f7d02126d04774d904c381e7d7](https://github.com/supabase/agent-skills/commit/c9be0e931b7930f7d02126d04774d904c381e7d7), 2026-10-02. MIT license (blob d3c9e94fbc6c28f66ecb5a01407d543c99c811b6); copyright 2026 Supabase; [license copy](licenses/supabase-MIT.txt). Original AIAJ operational summaries, not an installed runtime. [README](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/README.md) (blob 528beca0861b4a42368c87f8190d6fa96df44900) documents Agent Skills format and native installation options.

- [supabase](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase/SKILL.md) — version 0.1.2, blob 66093e0a0f8d9268094c1a4b38c04419b787ca89
- [supabase-postgres-best-practices](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/SKILL.md) — version 1.1.1, blob 6400792389dfcc82c81953054e546bd72ebcd259

## Pinned PostgreSQL rule index

The following 31 topical rule files are linked by exact upstream commit and blob. Reviewed topic guidance and examples are summarized in the AIAJ adaptation; consult complete individual rule and current docs before implementation. Treat suggested numerical performance gains and configuration examples as illustrative, not universal guarantees.

- [advanced-full-text-search.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/advanced-full-text-search.md) — 582cbeaada9378a280ad61f57e06c10d258e3c43
- [advanced-jsonb-indexing.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/advanced-jsonb-indexing.md) — e3d261ea117fd7b1ad9c4f0d45308407b898ed5a
- [conn-idle-timeout.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/conn-idle-timeout.md) — 40b9cc50dd12cf347ed189fac965673b533f3f99
- [conn-limits.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/conn-limits.md) — cb3e400c0234e7e9196c1650423faad66375b70b
- [conn-pooling.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/conn-pooling.md) — e2ebd581d3c85bff0a077e8d9a2cb562d2513d03
- [conn-prepared-statements.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/conn-prepared-statements.md) — 555547d834e35b5059152dfb2288eca5e9838ea0
- [data-batch-inserts.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/data-batch-inserts.md) — 997947cb17bfed67f29eaa8da2a58de2306cc2c1
- [data-n-plus-one.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/data-n-plus-one.md) — 2109186ff88b3ba1cc32789f81e2a00d345c6e3f
- [data-pagination.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/data-pagination.md) — 633d839323612e212a833dd96828cb31fdfb39f8
- [data-upsert.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/data-upsert.md) — bc95e2305d955679446c70854cb2b56b183aa56d
- [lock-advisory.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/lock-advisory.md) — 572eaf0dcf518ac925c4cde41beb60b62852b79c
- [lock-deadlock-prevention.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/lock-deadlock-prevention.md) — 974da5edec32f79de0fcdc771d4ef759dc3e049d
- [lock-short-transactions.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/lock-short-transactions.md) — e6b8ef2633248a4aa4394628e48d8cb693e7e6ab
- [lock-skip-locked.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/lock-skip-locked.md) — 77bdbb97045010ce2fdbd90733e8f764be82881a
- [monitor-explain-analyze.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/monitor-explain-analyze.md) — 542978c3bafc510fa8d7a8864cff994ad40be4d7
- [monitor-pg-stat-statements.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/monitor-pg-stat-statements.md) — d7e82f1aacd105d53789eb6188d11e8ea39e7310
- [monitor-vacuum-analyze.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/monitor-vacuum-analyze.md) — e0e8ea0b7db8c1513a0d1605be477192bc21d91d
- [query-composite-indexes.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/query-composite-indexes.md) — fea64523fd5bb3696f943d486ccaf2aea75d27b8
- [query-covering-indexes.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/query-covering-indexes.md) — 9d2a4947b94516dd975e1044d132bb007280f478
- [query-index-types.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/query-index-types.md) — 93b32590f4bfe377869274f45414ae6e43d168fa
- [query-missing-indexes.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/query-missing-indexes.md) — e6daace7dd368c75cdf87dc61be4afd6ff66cbbe
- [query-partial-indexes.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/query-partial-indexes.md) — 3e61a3417b9cce3c8cee99b39b78b7ebf495dd1f
- [schema-constraints.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/schema-constraints.md) — 1d2ef8f9a968cd6fa882c7299134c30ace06373c
- [schema-data-types.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/schema-data-types.md) — f253a5819d05531371e04485ab84f552fbb32fbe
- [schema-foreign-key-indexes.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/schema-foreign-key-indexes.md) — 6c3d6ff622b8a9df358f6673f323292e682ce87c
- [schema-lowercase-identifiers.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/schema-lowercase-identifiers.md) — f0072940b159ff64e0c2d4fbb499133cb8f49a66
- [schema-partitioning.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/schema-partitioning.md) — 13137a03275fa45001c870a40b0069204d44e005
- [schema-primary-keys.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/schema-primary-keys.md) — fb0fbb166fac9ea38c127d807a263282acc2dc93
- [security-privileges.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/security-privileges.md) — 448ec345fab6c5a0116c584d65638b86d758c558
- [security-rls-basics.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/security-rls-basics.md) — c61e1a8503de113be0981759b82f5e37090f344c
- [security-rls-performance.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/security-rls-performance.md) — c3c7c416d57d9a46a9993f4e0c20f772fb64483d

## Compatibility and deployment boundaries

The upstream README describes Claude Code marketplace installation and the Agent Skills open format; compatible hosts must discover skills using their supported mechanism. AIAJ files are plain instructions, accessible to GitHub-connected agents, not a native plugin installation. The existing Supabase connector and separately installed Supabase plugin skill can complement these instructions; their actual access and permissions must be checked per project. CLI versions, connector schemas, pooler behavior, auth semantics and supported features change; consult current official docs and help. Cindy, Paperclip, Codex and Claude Code runtime loading of these adaptations has not been tested. No production database access or migration was required for this library change.

## AIAJ evaluation fixtures (synthetic only before approval)

- Outreach-style queue: two workers race to claim the same job; simulate crash after external acceptance and before local acknowledgment. Verify leases, idempotency, receipt reconciliation and no duplicate sends.
- Grant-style ledger: unique application identity, distinct prepared/submitted/receipt-confirmed states, positive and negative readback; reject unsupported delivery claims.
- Gateway usage ledger: concurrent writes, bounded connection pooling, TLS validation, denied credentials, retry and no duplicate usage events.
- Multi-tenant app: user A/B and anonymous role tests across select, insert, update, delete, views, functions and storage, including cross-tenant reassignment and stale claims.
- Query performance: compare baseline and candidate plans, latency and write cost on identical representative datasets; test a query where sequential scan is preferable.
- Migration: staging rehearsal, preexisting duplicate data, constraint validation, safe rollback/recovery and migration history readback.
- Agent behavior: compare baseline vs candidate on authorization errors, misleading success receipts, unknown network results and unsupported CLI flags.

No database, service settings, secrets, live projects, automations or local agent installations changed. Candidate status remains until reproducible behavioral evaluation and reviewed approval.
