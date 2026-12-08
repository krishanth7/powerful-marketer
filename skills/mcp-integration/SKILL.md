---
name: mcp-integration
description: Use to configure, run, inspect, troubleshoot or extend the Powerful Marketer Model Context Protocol server and compatible AI-host integrations.
---
# Powerful Marketer MCP Integration

Use this skill when a task involves the MCP server, host configuration, available tools/resources/prompts, server installation, transport, integration health or the optional Apps UI.

## Principles
- Use the deterministic MCP tools with explicit user-supplied inputs.
- Label heuristic scores and simplified financial calculations; do not present them as verified outcomes, financial advice or forecasts.
- Prefer local stdio for development. Use Streamable HTTP only behind controlled infrastructure.
- Never claim a host is connected merely because a config file exists. Verify process startup and tool/resource/prompt discovery in the target host.
- Do not invent credentials, endpoint URLs, customer data, benchmarks or attribution results.
- Do not add CRM writes, campaign delivery, external API calls or persistence without a separate reviewed design and explicit authorisation.

## Workflow
1. Read references/api-guide.md for the current server contract and host setup.
2. Check Python, uv, project files and installed MCP dependency.
3. Install using uv sync --extra dev.
4. Run unit tests, then run the server using the intended transport.
5. Use MCP Inspector or the target host to verify the actual connection.
6. Capture errors and distinguish a local package check from a successful host integration.

## Tool catalogue
The server exposes diagnose_company_stage, calculate_unit_economics, analyze_conversion_funnel, score_icp_fit, score_growth_experiment, build_experiment_brief and build_30_60_90_growth_plan.

Resources expose company-stage mandates, a metric dictionary and evidence/ethics safeguards. Prompts provide growth diagnostic, experiment design and board growth update templates.

## Safety
The server is side-effect-free. It does not send messages, contact customers, change business systems, spend budgets or persist customer information. Always require human review before a material commercial action.
