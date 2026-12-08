# Powerful Marketer

**Corporate-grade growth strategy and execution from pre-seed through Series A — with a deterministic MCP server for compatible AI hosts.**

Powerful Marketer is a founder and executive growth toolkit covering market validation, positioning, go-to-market, developer marketing, product-led growth, customer acquisition, retention, RevOps, analytics, pricing, unit economics and board reporting.

## Company stages

| Stage | Primary mandate |
|---|---|
| Concept / pre-seed | Validate a painful problem, beachhead customer, urgency and willingness to pay |
| Product development / MVP | Prove activation, time-to-value and repeat use for a narrow workflow |
| Launch / early commercialization | Establish positioning, pricing, onboarding and the first repeatable acquisition path |
| Seed | Improve channel repeatability, pipeline, conversion, retention and unit economics |
| Series A | Scale proven systems with cohort reporting, forecasting, capacity planning and capital-allocation gates |

## MCP server

This repository contains a Python MCP server built on the official Model Context Protocol Python SDK v2. It exposes **Tools**, **Resources** and **Prompts**.

### Tools

| Tool | Purpose |
|---|---|
| diagnose_company_stage | Stage priorities and evidence gaps from user-supplied inputs |
| calculate_unit_economics | CAC, gross-profit payback and simplified gross-profit LTV |
| analyze_conversion_funnel | Sequential funnel conversion rates |
| score_icp_fit | User-scored ICP screening heuristic |
| score_growth_experiment | ICE prioritisation score |
| build_experiment_brief | Structured experiment brief and decision rule |
| build_30_60_90_growth_plan | Stage-aware operating scaffold |

### Resources

- powerful-marketer://frameworks/company-stage-mandates
- powerful-marketer://frameworks/metric-dictionary
- powerful-marketer://principles/evidence-and-ethics

### Prompts

- growth_diagnostic
- experiment_design
- board_growth_update

The server computes only from caller-supplied inputs. It does not call third-party APIs, write to CRM systems, send campaigns, spend money, contact customers or persist customer data. Scores are heuristics, not independently verified results.

## Install

Requirements: Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync --extra dev
uv run pytest
```

Start the local stdio server:

```bash
uv run python server.py
```

The server waits for an MCP host on stdin/stdout. Do not run it as a normal interactive CLI in the same terminal session as the host.

For protocol discovery with MCP Inspector:

```bash
uv run mcp dev server.py
```

Inspector requires Node.js and npx.

## Environment

| Variable | Default | Allowed values | Purpose |
|---|---|---|---|
| POWERFUL_MARKETER_TRANSPORT | stdio | stdio, streamable-http | Select MCP transport |

No API key is required for the built-in deterministic tools.

### Streamable HTTP

For a controlled deployment:

```bash
POWERFUL_MARKETER_TRANSPORT=streamable-http uv run python server.py
```

Before exposing an HTTP endpoint outside localhost, deploy behind TLS and configure authentication/authorization, rate limiting, logging, network restrictions and monitoring. The example does not implement a public authentication layer.

## Claude Code plugin structure

The repository includes:

```text
.claude-plugin/plugin.json
.mcp.json
skills/
  mcp-integration/
    SKILL.md
    references/api-guide.md
    scripts/helper.py
agents/reviewer.md
commands/deploy.md
hooks/hooks.json
server.py
powerful_marketer_core.py
pyproject.toml
tests/
```

Install Python and uv, then install/enable the repository as a Claude Code plugin using the normal plugin workflow. The .mcp.json launches the server with uv from the plugin root. Verify the server appears as connected and its tools are discoverable; a config file alone does not prove a successful connection.

The hooks file is intentionally empty. No automatic shell hooks are enabled. The deploy command is a readiness review only; it does not publish, deploy, send or spend.

## Other MCP hosts

The local .mcp.json is a stdio configuration for Claude Code. Other hosts generally need their own MCP connection registration. A remote host usually requires a reachable HTTPS Streamable HTTP endpoint and host-specific authorization/configuration.

A ChatGPT skill/plugin package does not automatically start this separate Python process. The MCP server must be deployed or launched by a compatible client and connected using that host's supported MCP configuration.

## Optional UI

No widget UI is required for the tools, resources or prompts. An interactive Apps UI can be added separately using the MCP Apps resource pattern and HTML UI metadata supported by the target host. See skills/mcp-integration/references/api-guide.md. The UI is not included in this release.

## Skills

The plugin contains 24 focused skills: market intelligence, customer research, brand architecture, pricing, product marketing, go-to-market, pre-seed-to-Series-A growth, demand generation, campaigns, content/SEO, sales, ABM, partnerships, CRO, experimentation, lifecycle/retention, marketing performance, marketing finance, marketing operations, developer marketing/PLG, martech/RevOps, PR/reputation, international expansion and MCP integration.

## Operating principles

- Diagnose company stage, business model, product readiness, customer evidence, runway and team capacity before prescribing tactics.
- Separate observed facts, sourced evidence, estimates, targets, assumptions and unknowns.
- Protect runway; prioritise the smallest credible experiment before large commitments.
- Define metrics with formulas, sources, cohorts, owners and limitations.
- Scale only when customer quality, retention, delivery capacity and incremental economics support it.
- Never fabricate traction, testimonials, market data, guarantees, scarcity, certifications or investor claims.
- Respect privacy, consent, opt-outs, platform rules and applicable law.

## Version

Current source version: **1.5.0**. See [CHANGELOG.md](CHANGELOG.md).

## License

See [LICENSE](LICENSE), if present in this repository.
