"""Powerful Marketer MCP server. Local stdio by default; Streamable HTTP by configuration."""

from __future__ import annotations

import os
import sys
import logging
from typing import Literal

from mcp.server import MCPServer
from powerful_marketer_core import (
    diagnose_company_stage as _diagnose,
    calculate_unit_economics as _unit_economics,
    analyze_conversion_funnel as _funnel,
    score_icp_fit as _icp,
    score_growth_experiment as _ice,
    build_experiment_brief as _brief,
    build_30_60_90_plan as _plan,
)

mcp = MCPServer(
    "Powerful Marketer",
    instructions=(
        "Use deterministic marketing and growth tools only with user-supplied inputs. "
        "State assumptions. Do not treat heuristics as verified outcomes. Resources contain "
        "stage mandates, metric definitions and evidence safeguards."
    ),
)


@mcp.tool()
def diagnose_company_stage(
    company_stage: Literal["concept_pre_seed", "mvp", "launch", "seed", "series_a"],
    business_model: str, product_maturity: str, runway_months: int | None,
    paying_customers: int, repeatable_acquisition: bool, retention_evidence: bool,
) -> dict:
    """Return stage priorities and evidence gaps from supplied company inputs."""
    return _diagnose(company_stage, business_model, product_maturity, runway_months,
                     paying_customers, repeatable_acquisition, retention_evidence)


@mcp.tool()
def calculate_unit_economics(
    acquisition_spend: float, new_customers: int, average_revenue_per_account: float,
    gross_margin_pct: float, monthly_customer_churn_pct: float,
) -> dict:
    """Calculate CAC, gross-profit payback and simplified gross-profit LTV."""
    return _unit_economics(acquisition_spend, new_customers, average_revenue_per_account,
                           gross_margin_pct, monthly_customer_churn_pct)


@mcp.tool()
def analyze_conversion_funnel(
    visitors: int, leads: int, qualified_leads: int, opportunities: int, customers: int,
) -> dict:
    """Calculate sequential funnel conversion rates for consistent cohort counts."""
    return _funnel(visitors, leads, qualified_leads, opportunities, customers)


@mcp.tool()
def score_icp_fit(
    urgency: int, budget_authority: int, reachability: int, product_fit: int,
    retention_potential: int,
) -> dict:
    """Score five user-assigned ICP fit dimensions on a 1–5 scale."""
    return _icp(urgency, budget_authority, reachability, product_fit, retention_potential)


@mcp.tool()
def score_growth_experiment(
    impact: int, confidence: int, ease: int, estimated_effort_days: int,
) -> dict:
    """Calculate the ICE score and display effort separately."""
    return _ice(impact, confidence, ease, estimated_effort_days)


@mcp.tool()
def build_experiment_brief(
    problem: str, hypothesis: str, target_segment: str, intervention: str,
    primary_metric: str, guardrail_metric: str, decision_rule: str,
    duration_days: int, owner: str,
) -> dict:
    """Create a test brief from explicit user inputs without inventing thresholds."""
    return _brief(problem, hypothesis, target_segment, intervention, primary_metric,
                  guardrail_metric, decision_rule, duration_days, owner)


@mcp.tool()
def build_30_60_90_growth_plan(
    company_stage: Literal["concept_pre_seed", "mvp", "launch", "seed", "series_a"],
    business_model: str, primary_constraint: str, customer_evidence: str,
    runway_months: int | None,
) -> dict:
    """Create an initial stage-aware 30/60/90-day operating scaffold."""
    return _plan(company_stage, business_model, primary_constraint, customer_evidence, runway_months)


@mcp.resource("powerful-marketer://frameworks/company-stage-mandates")
def company_stage_mandates() -> str:
    """Read the core stage mandates."""
    return (
        "# Company stage mandates\n"
        "- Concept/pre-seed: validate problem, beachhead customer, urgency and willingness to pay.\n"
        "- MVP: prove a narrow use case delivers repeatable customer value.\n"
        "- Launch: establish positioning, initial acquisition, onboarding and commercial proof.\n"
        "- Seed: improve repeatability, conversion, retention and unit economics.\n"
        "- Series A: scale proven systems with cohort reporting, forecasting and operating controls.\n"
        "Stage labels do not replace evidence gates."
    )


@mcp.resource("powerful-marketer://frameworks/metric-dictionary")
def metric_dictionary() -> str:
    """Read definitions and caveats for core metrics."""
    return (
        "# Metric dictionary\n"
        "- CAC = acquisition spend / new customers in the same cohort and period.\n"
        "- Gross-profit payback = CAC / monthly gross profit per account.\n"
        "- Simplified gross-profit LTV = monthly gross profit / monthly customer churn.\n"
        "- Funnel conversion = next-stage count / immediately preceding-stage count.\n"
        "- ICE = impact × confidence × ease, each rated 1–5. It is a heuristic.\n"
        "Always state formula, source, time window, cohort, owner and limitations."
    )


@mcp.resource("powerful-marketer://principles/evidence-and-ethics")
def evidence_and_ethics() -> str:
    """Read evidence, privacy and responsible-marketing safeguards."""
    return (
        "# Evidence and ethics\n"
        "Separate facts, sourced evidence, estimates, targets, assumptions and unknowns. "
        "Do not fabricate traction, testimonials, market data, certifications, benchmarks or investor claims. "
        "Respect consent, opt-outs, privacy, access controls and applicable law. "
        "This server does not write to CRM, send campaigns, spend money, contact customers, persist data "
        "or call external APIs. Apply human review to consequential decisions."
    )


@mcp.prompt()
def growth_diagnostic(company_context: str) -> str:
    """Prompt for a stage-aware company growth diagnostic."""
    return (
        "Diagnose the company using only this context. Separate facts, evidence, assumptions and unknowns. "
        "Identify stage gate, commercial constraint, smallest useful experiment, metrics, owners and stop/scale criteria.\n\n"
        f"Company context:\n{company_context}"
    )


@mcp.prompt()
def experiment_design(problem: str, target_segment: str, hypothesis: str) -> str:
    """Prompt for a falsifiable and measurable experiment."""
    return (
        "Design a falsifiable experiment with primary and guardrail metrics, baseline, cohort, instrumentation, "
        "duration, decision rule, stop conditions, owner and dependencies. Mark missing inputs as unknown.\n\n"
        f"Problem: {problem}\nTarget segment: {target_segment}\nHypothesis: {hypothesis}"
    )


@mcp.prompt()
def board_growth_update(reporting_period: str, metrics_and_context: str) -> str:
    """Prompt for a board-level evidence-led growth update."""
    return (
        "Draft a concise board growth update. State period, results vs target, definitions, sources, cohort context, "
        "assumptions, risks, cash/runway implications, decisions required and next priorities. Do not invent missing data.\n\n"
        f"Reporting period: {reporting_period}\nMetrics and context:\n{metrics_and_context}"
    )


def main() -> None:
    """Start a stdio server locally or a Streamable HTTP endpoint when deployed."""
    logging.basicConfig(stream=sys.stderr, level=logging.INFO)
    transport = os.getenv("POWERFUL_MARKETER_TRANSPORT", "stdio").strip().lower()
    if transport not in {"stdio", "streamable-http"}:
        raise SystemExit("POWERFUL_MARKETER_TRANSPORT must be stdio or streamable-http.")
    mcp.run(transport=transport)


if __name__ == "__main__":
    main()
