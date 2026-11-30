---
name: freellmapi
description: Configure, evaluate and troubleshoot FreeLLMAPI inference routing and free-tier model access.
---

# FreeLLMAPI integration

## Workflow
- Use an authorized sandbox gateway and synthetic data only. Confirm provider terms, free quota and permitted data handling before calling. A listed model or alias is not evidence of runnable capacity.
- Discover eligible routes using current documented APIs. Select a confirmed free route; do not enable paid fallback. Send a bounded synthetic request, verify HTTP status, returned answer, actual served model, routing headers and cost evidence. Keep all keys in secret storage.
- On 429, honor Retry-After and the total retry budget. If no approved route remains, stop and report blocked. Never loop indefinitely, switch to paid service or print credentials.
- On timeout or 5xx, distinguish gateway and upstream failure; reconcile any uncertain effects. Test auth, rate limit, structured output, tool calls and streaming independently where relevant.
- Check current runtime compatibility and preserve data boundaries before integrating a client. Follow the detailed [reference procedure](references/full-procedure-v0.1.0.md) for installation, endpoints, fallback, embeddings and host configuration.

## Output
Gateway identity, permitted route, synthetic response and observed status, model, cost, latency and limitations.

## Acceptance checks
- Readiness and actual inference must both pass before reporting connectivity.
- No production data, exposed credentials or unapproved paid usage.
- Verify negative cases and report blocked or unverified status accurately.

Status: candidate; shortened after observed regression in run 46509216333. Behavioral re-evaluation required.
