---
name: supabase-postgres-best-practices
description: Design and optimize PostgreSQL schemas, queries, indexes, pooling, tenant security, concurrency, job processing and diagnostics using measured evidence.
---

# supabase-postgres-best-practices

## Workflow
1. Establish actual PostgreSQL version, project limits, roles, schema, workload, data distribution and query baselines. Retrieve relevant pinned upstream rule links from the integration guide and current version-specific official docs. Do not treat upstream illustrative speedups or configuration formulas as measured results.
2. Query performance: inspect plans, cardinality estimates, selectivity, existing indexes and workload. Index frequently used filters, joins and foreign keys when evidence warrants; select composite column order, partial predicates, INCLUDE columns and B-tree/GIN/GiST/BRIN types for actual operators and data. Consider write cost, storage, lock impact and visibility map; sequential scans can be optimal. Plan safe index builds and measure before/after under representative data.
3. Connections: use appropriately sized pools, enforce limits and observe active/idle connections. Choose direct/session/transaction mode for actual networking, driver and session needs; verify prepared-statement support and pooler compatibility with current docs. Preserve TLS certificate validation and authorized network boundaries. Set bounded statement and idle-transaction timeouts appropriate to workload; avoid changing global settings, terminating other sessions or resetting production statistics without authorization.
4. Security: use least-privilege grants, trusted tenant predicates and RLS tests under real roles. Index policy predicates and consider cached scalar expressions such as (select auth.uid()) only where semantics are invariant for the statement. Prefer invoker functions; scrutinize any privileged helper, explicit caller checks, schema qualification, fixed search_path and execution grants. Combine supabase skill when using Supabase.
5. Schema: choose appropriate types (timestamptz for instants, numeric for exact decimals where needed, boolean for flags), stable primary keys, unique/check/foreign-key constraints and consistent names. Review existing data before adding constraints, verify constraint definition not merely its name. Evaluate identity vs UUID and extension availability; partition only for demonstrated workload, retention and pruning needs. Maintain reviewed migration history and rollback/recovery plan.
6. Concurrency: keep transactions short, lock in consistent order, use transaction-level advisory locks when compatible, and bounded retry for retryable errors. For durable queues, atomically claim eligible rows using a transaction or supported UPDATE/RETURNING with FOR UPDATE SKIP LOCKED; add leases, fencing/ownership, attempt limits, stale-claim reconciliation and idempotency keys. Do not hold locks during network calls. A database claim or upsert alone does not guarantee exactly-once external delivery; use provider idempotency or receipts and reconcile unknown outcomes before retry.
7. Data access: eliminate N+1 round trips with parameterized joins/batches; use stable keyset pagination with unique tie-breaker and appropriate indexes; use bounded batch inserts or COPY under approved privileges. Use ON CONFLICT only with intended unique constraints and conflict semantics; avoid overwriting immutable history. Verify duplicate and concurrent-write cases.
8. Diagnostics: inspect pg_stat_activity, available pg_stat_statements, table statistics, lock waits and advisors without leaking private query values. EXPLAIN ANALYZE actually executes statements; use plain EXPLAIN for potentially mutating/expensive statements, and analyze safe representative queries in an authorized environment. Evaluate vacuum/analyze and autovacuum needs without disruptive maintenance. For full-text and JSONB choose correct GIN/operator class, expression index or search configuration and test relevant queries. Verify version/extension support for advanced features.
9. Report observed results, regressions, resource cost and remaining limitations. Use Superpowers systematic debugging and verification before completion for causal and independent readback evidence.

## Output
An evidence-backed implementation or diagnostic report with project identity (redacted where necessary), test outcomes, migration and rollback details, security findings and limitations.

## Acceptance checks
- Baseline and after-change plans/metrics use representative workload and equivalent conditions.
- Concurrent claims, retries, uniqueness and stale lease recovery are tested; no duplicate external effects claimed without evidence.
- Validate grants and cross-tenant denials, connection compatibility, schema constraints and rollback plan.
- Report actual measured outcomes, not illustrative performance figures.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Supabase Agent Skills](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/SKILL.md). Copyright (c) 2026 Supabase. MIT; see [license](../../docs/licenses/supabase-MIT.txt) and [integration guide](../../docs/supabase-integration.md).
