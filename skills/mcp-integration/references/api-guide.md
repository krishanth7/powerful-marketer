# Powerful Marketer MCP API Guide

This reference describes the MCP server shipped in this repository. Keep host-specific setup separate from the server's portable MCP contract.

## Runtime and dependency

- Python 3.11+
- Official Python MCP SDK v2: mcp >=2.3.0,<3
- Install: uv sync --extra dev
- Local transport: stdio (default)
- Optional remote transport: Streamable HTTP
- Entry point: server.py or the powerful-marketer-mcp console script

The server uses MCPServer and the decorated @mcp.tool(), @mcp.resource() and @mcp.prompt() API. Consult the linked official SDK docs for version-specific details.

## Tools

| Name | Inputs | Output |
|---|---|---|
| diagnose_company_stage | Stage, business model, product maturity, runway, customer count, repeatable acquisition, retention evidence | Stage priorities and evidence gaps |
| calculate_unit_economics | Acquisition spend, new customers, ARPA, gross margin %, monthly churn % | CAC, monthly gross profit, simple payback, simplified gross-profit LTV |
| analyze_conversion_funnel | Visitors, leads, qualified leads, opportunities, customers | Sequential conversion rates |
| score_icp_fit | Urgency, budget authority, reachability, product fit, retention potential (1–5) | Average and normalised screening scores |
| score_growth_experiment | Impact, confidence, ease (1–5), estimated effort days | ICE score and effort |
| build_experiment_brief | Problem, hypothesis, segment, intervention, metrics, decision rule, duration, owner | Structured test brief |
| build_30_60_90_growth_plan | Stage, model, constraint, customer evidence, runway | Phased planning scaffold |

Inputs are checked for basic validity. Output is based only on supplied inputs. A successful calculation does not validate the source data.

## Resources

- powerful-marketer://frameworks/company-stage-mandates
- powerful-marketer://frameworks/metric-dictionary
- powerful-marketer://principles/evidence-and-ethics

## Prompts

- growth_diagnostic(company_context)
- experiment_design(problem, target_segment, hypothesis)
- board_growth_update(reporting_period, metrics_and_context)

## Environment

POWERFUL_MARKETER_TRANSPORT defaults to stdio. Set it to streamable-http to use the SDK's Streamable HTTP transport. No API key is needed for the built-in deterministic features.

Example:

```bash
uv run python server.py
POWERFUL_MARKETER_TRANSPORT=streamable-http uv run python server.py
```

For HTTP deployment, configure TLS, authentication and authorisation, rate limits, logs, network restrictions and monitoring before making the endpoint reachable externally. This sample does not implement public authentication.

## Claude Code plugin

The root .mcp.json launches uv with the project root set to CLAUDE_PLUGIN_ROOT and starts server.py using stdio. Keep .claude-plugin/plugin.json, skills, agents, commands and hooks at their documented plugin paths. Empty hooks are intentional; no automatic shell execution is enabled.

## ChatGPT and other hosts

The plugin/skill instructions and the separately running MCP server are different components. Packaging the instructions does not start the Python server. A host must launch the local process or connect to a deployed MCP endpoint using that host's supported registration and authentication.

For a remote host, use an HTTPS Streamable HTTP endpoint and follow the target host's current connection setup. Do not reuse a stdio JSON configuration as remote server registration.

## Optional Apps UI

An interactive UI is not required for Tools, Resources or Prompts and is not included in this release. When adding a UI for an OpenAI Apps host, use the target host's current MCP Apps UI resource pattern and UI metadata. Current OpenAI Apps guidance uses the MIME type text/html;profile=mcp-app and a resource URI referenced in tool metadata; do not rely on the older text/html+skybridge convention without checking host compatibility. Treat UI rendering as a separately tested integration.

## Security and limitations

- No external API calls, CRM mutations, campaign sends, customer contact or persistent customer storage.
- Do not put secrets in source control or skill files.
- Do not expose an unauthenticated HTTP service to the public internet.
- ICE and ICP ratings are user-scored heuristics, not calibrated models.
- Simple LTV is not a cohort forecast; attribution does not prove causality.
- Apply human review before publishing claims or taking business actions.

## Official references

- Python SDK: https://py.sdk.modelcontextprotocol.io/
- Python SDK source: https://github.com/modelcontextprotocol/python-sdk
- Claude Code plugins: https://code.claude.com/docs/en/plugins
- OpenAI MCP server guide: https://developers.openai.com/api/docs/mcp
- OpenAI Apps SDK UI: https://developers.openai.com/apps-sdk/build/chatgpt-ui
