---
name: supabase
description: Develop, diagnose and verify Supabase applications, migrations, authentication, storage, RLS, Edge Functions and integrations with least-privilege access.
---

# supabase

## Workflow
1. Establish authorized project identity, environment (local/staging/production), schema, task scope and allowed changes. Read the current [changelog](https://supabase.com/changelog.md) for relevant breaking changes, then retrieve applicable official docs via supported search or direct documentation. For errors consult [monitoring and debugging](https://supabase.com/docs/guides/monitoring-and-debugging.md). Inspect actual connector schema, CLI version and help; do not invent endpoints or flags.
2. Prefer project-scoped read-only access for diagnosis. Verify actual organization/project and environment before SQL or API calls. Use scoped management tokens where supported, store credentials in secret managers, and protect database passwords separately; token scopes do not constrain a direct database login. Frontend code uses only authorized publishable credentials, never service-role or secret keys. Pin dependencies and lockfiles. For MCP check reachability, verified configuration, authenticated session and tool-specific permissions in that order; do not confuse HTTP 401 with authenticated access. Follow official OAuth or scoped-token configuration, never extract credentials or alter grants to bypass access.
3. Distinguish Data API exposed schemas, role grants and row policies. Enable RLS on exposed application tables and use explicit role and tenant/owner predicates based on trusted identity and the actual membership model. For UPDATE check both old and proposed row, and ensure required SELECT policy. Test two different tenants and unauthorized callers. Do not use mutable user_metadata for authorization; trusted app_metadata may be stale until refresh. Verify session revocation behavior; deleting a user alone does not instantly invalidate an existing JWT. For anonymous sign-ins distinguish anonymous identities from ordinary signed-in accounts. Prefer security-invoker views where supported (Postgres 15+); otherwise restrict exposure. Default to invoker functions; if privileged definer is necessary, use explicit authorization, trusted search_path, schema-qualified references, minimal grants and revoke unintended PUBLIC execution. Privilege behavior depends on owner and roles; do not assume all definers bypass all RLS. Storage upsert requires appropriate INSERT, SELECT and UPDATE policies. Verify each operation under actual intended roles, not only administrative credentials.
4. Determine declarative schema vs imperative migration workflow from repository configuration. For declarative projects edit desired schema files and generate a reviewed diff; for imperative projects create migration using supported CLI. Prototype only in authorized disposable/local or staging DB; never treat connected production execute_sql as a sandbox. Avoid recording speculative migration history. Review forward migration, locks, existing data constraints, backups, compatible rollout and recovery before production changes. Use approved migration workflow, verify history and schema readback; never run a destructive reset or broad privilege grant without authorization.
5. Check real API/DB behavior, relevant logs, version-specific CLI/MCP advisors and policy tests. For Auth, SSR, Edge Functions, Storage, Realtime, Vectors, Cron and Queues consult current feature-specific docs before implementation. For Postgres changes combine supabase-postgres-best-practices and Superpowers debugging, TDD and verification candidates. After repeated failures change the hypothesis rather than retrying blindly. Distinguish a migration receipt, actual query behavior, authenticated end-to-end access and deployment status.

## Output
An evidence-backed implementation or diagnostic report with project identity (redacted where necessary), test outcomes, migration and rollback details, security findings and limitations.

## Acceptance checks
- Verify intended project/environment and actual CLI/MCP capabilities.
- Verify schema and migration history plus positive and negative role/tenant tests.
- Confirm secrets are not exposed; check security advisors and document unresolved findings.
- Record actual query/API results, rollback options and remaining blockers.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Supabase Agent Skills](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase/SKILL.md). Copyright (c) 2026 Supabase. MIT; see [license](../../docs/licenses/supabase-MIT.txt) and [integration guide](../../docs/supabase-integration.md).
