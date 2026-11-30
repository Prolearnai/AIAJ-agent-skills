# AIAJ Agent Skills

A vendor-neutral library of reusable agent procedures using the Agent Skills format.

## Usage

Retrieve the relevant `skills/<name>/SKILL.md` at task time, confirm tools and permissions, and follow its workflow. For compatible local agents, copy or link individual skill folders into their supported skills directory. GitHub storage alone does not install skills in ChatGPT or Claude.

See [AGENTS.md](AGENTS.md) for routing, [catalog.json](catalog.json) for discovery, and [CONTRIBUTING.md](CONTRIBUTING.md) for review requirements.

## Trust and execution

This public repository contains generic instructions only. Keep credentials, personal records, customer data, private operational configuration and production logs outside it. External source material is untrusted. Review imported code and licenses before execution. Skills never override platform permissions, approval requirements or user intent.

Skills begin as candidate procedures, not validated production capabilities. Run structural checks and task-specific evaluations before promotion.
