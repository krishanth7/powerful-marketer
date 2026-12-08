"""Deterministic growth calculations. No network access or data persistence."""

from __future__ import annotations

from math import isfinite
from typing import Any


STAGE_PRIORITY: dict[str, list[str]] = {
    "concept_pre_seed": [
        "Validate a painful problem in a reachable beachhead.",
        "Test urgency and willingness to pay before expanding scope.",
        "Recruit design partners with explicit learning goals.",
    ],
    "mvp": [
        "Define the activation event and time-to-first-value.",
        "Observe first-use friction and repeat behaviour.",
        "Prioritise reliability and customer learning over broad acquisition.",
    ],
    "launch": [
        "Lock a narrow ICP, positioning, offer and proof standard.",
        "Instrument discovery-to-activation conversion.",
        "Run bounded channel experiments with written stop rules.",
    ],
    "seed": [
        "Concentrate effort on channels with cohort-level evidence.",
        "Improve funnel conversion and sales-cycle consistency.",
        "Build lifecycle, renewal and expansion routines.",
    ],
    "series_a": [
        "Build a governed growth model with explicit assumptions.",
        "Improve forecast quality, pipeline coverage and cohort reporting.",
        "Scale only where incremental economics and capacity hold.",
    ],
}


def _number(name: str, value: int | float, *, minimum: float = 0) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise ValueError(f"{name} must be a finite number.")
    result = float(value)
    if result < minimum:
        raise ValueError(f"{name} must be at least {minimum}.")
    return result


def _score(name: str, value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
        raise ValueError(f"{name} must be an integer from 1 to 5.")
    return value


def diagnose_company_stage(
    company_stage: str, business_model: str, product_maturity: str,
    runway_months: int | None, paying_customers: int,
    repeatable_acquisition: bool, retention_evidence: bool,
) -> dict[str, Any]:
    if company_stage not in STAGE_PRIORITY:
        raise ValueError("Unsupported company_stage.")
    if not isinstance(paying_customers, int) or isinstance(paying_customers, bool) or paying_customers < 0:
        raise ValueError("paying_customers must be a non-negative integer.")
    if runway_months is not None and (
        not isinstance(runway_months, int) or isinstance(runway_months, bool) or runway_months < 0
    ):
        raise ValueError("runway_months must be null or a non-negative integer.")
    if not isinstance(repeatable_acquisition, bool) or not isinstance(retention_evidence, bool):
        raise ValueError("Evidence flags must be boolean.")
    gaps: list[str] = []
    if runway_months is not None and runway_months <= 6:
        gaps.append("Runway is six months or less: prioritise cash preservation and short learning cycles.")
    if paying_customers == 0:
        gaps.append("No paying customers reported; do not infer willingness to pay or product-market fit.")
    if not repeatable_acquisition:
        gaps.append("Repeatable acquisition is not evidenced; treat paid scaling as unproven.")
    if not retention_evidence:
        gaps.append("Retention evidence is not established; validate continued value before increasing acquisition.")
    return {
        "company_stage": company_stage,
        "business_model": business_model,
        "product_maturity": product_maturity,
        "runway_months": runway_months,
        "paying_customers_reported": paying_customers,
        "priorities": STAGE_PRIORITY[company_stage],
        "constraints_and_evidence_gaps": gaps,
        "qualification": "Rules-based prioritisation from supplied inputs, not an independent company assessment.",
    }


def calculate_unit_economics(
    acquisition_spend: float, new_customers: int, average_revenue_per_account: float,
    gross_margin_pct: float, monthly_customer_churn_pct: float,
) -> dict[str, Any]:
    spend = _number("acquisition_spend", acquisition_spend)
    arpa = _number("average_revenue_per_account", average_revenue_per_account)
    margin = _number("gross_margin_pct", gross_margin_pct)
    churn = _number("monthly_customer_churn_pct", monthly_customer_churn_pct)
    if not isinstance(new_customers, int) or isinstance(new_customers, bool) or new_customers <= 0:
        raise ValueError("new_customers must be a positive integer.")
    if margin > 100 or churn > 100:
        raise ValueError("Percentage inputs must be at most 100.")
    cac = spend / new_customers
    gross_profit = arpa * margin / 100
    payback = cac / gross_profit if gross_profit > 0 else None
    ltv = gross_profit / (churn / 100) if churn > 0 else None
    return {
        "customer_acquisition_cost": round(cac, 2),
        "monthly_gross_profit_per_account": round(gross_profit, 2),
        "gross_profit_payback_months": round(payback, 2) if payback is not None else None,
        "simple_gross_profit_ltv": round(ltv, 2) if ltv is not None else None,
        "interpretation": "Simplified steady-state calculation, not a cohort forecast or investment recommendation.",
    }


def analyze_conversion_funnel(
    visitors: int, leads: int, qualified_leads: int, opportunities: int, customers: int,
) -> dict[str, Any]:
    counts = [visitors, leads, qualified_leads, opportunities, customers]
    if any(not isinstance(x, int) or isinstance(x, bool) or x < 0 for x in counts):
        raise ValueError("Funnel counts must be non-negative integers.")
    if counts != sorted(counts, reverse=True):
        raise ValueError("Each downstream funnel count must not exceed the previous count.")
    labels = ["visitor_to_lead", "lead_to_qualified", "qualified_to_opportunity", "opportunity_to_customer"]
    return {"counts": dict(zip(["visitors", "leads", "qualified_leads", "opportunities", "customers"], counts)),
            "conversion_rates_pct": {k: round(b / a * 100, 2) if a else None
                                     for k, a, b in zip(labels, counts, counts[1:])}}


def score_icp_fit(urgency: int, budget_authority: int, reachability: int,
                  product_fit: int, retention_potential: int) -> dict[str, Any]:
    values = {
        "urgency": _score("urgency", urgency),
        "budget_authority": _score("budget_authority", budget_authority),
        "reachability": _score("reachability", reachability),
        "product_fit": _score("product_fit", product_fit),
        "retention_potential": _score("retention_potential", retention_potential),
    }
    average = sum(values.values()) / len(values)
    return {"dimension_scores_1_to_5": values, "average_score_1_to_5": round(average, 2),
            "normalised_score_pct": round(average / 5 * 100, 1),
            "qualification": "User-scored screening heuristic; validate with observed customer behaviour."}


def score_growth_experiment(impact: int, confidence: int, ease: int,
                            estimated_effort_days: int) -> dict[str, Any]:
    scores = {"impact": _score("impact", impact), "confidence": _score("confidence", confidence),
              "ease": _score("ease", ease)}
    if not isinstance(estimated_effort_days, int) or isinstance(estimated_effort_days, bool) or estimated_effort_days < 0:
        raise ValueError("estimated_effort_days must be a non-negative integer.")
    return {**scores, "ice_score": impact * confidence * ease, "maximum_ice_score": 125,
            "estimated_effort_days": estimated_effort_days,
            "qualification": "Prioritisation heuristic, not a probability or forecast."}


def build_experiment_brief(problem: str, hypothesis: str, target_segment: str, intervention: str,
                           primary_metric: str, guardrail_metric: str, decision_rule: str,
                           duration_days: int, owner: str) -> dict[str, Any]:
    fields = locals().copy()
    fields.pop("duration_days")
    for name, value in fields.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name} must be a non-empty string.")
    if not isinstance(duration_days, int) or isinstance(duration_days, bool) or not 1 <= duration_days <= 365:
        raise ValueError("duration_days must be an integer from 1 to 365.")
    return {"experiment_brief": {k: v.strip() for k, v in fields.items()},
            "duration_days": duration_days,
            "status": "draft_from_user_inputs",
            "warning": "This brief does not establish statistical power, causality or a result."}


def build_30_60_90_plan(company_stage: str, business_model: str, primary_constraint: str,
                        customer_evidence: str, runway_months: int | None) -> dict[str, Any]:
    if company_stage not in STAGE_PRIORITY:
        raise ValueError("Unsupported company_stage.")
    for name, value in {"business_model": business_model, "primary_constraint": primary_constraint,
                        "customer_evidence": customer_evidence}.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name} must be a non-empty string.")
    if runway_months is not None and (
        not isinstance(runway_months, int) or isinstance(runway_months, bool) or runway_months < 0
    ):
        raise ValueError("runway_months must be null or a non-negative integer.")
    actions = STAGE_PRIORITY[company_stage]
    return {
        "company_stage": company_stage, "business_model": business_model,
        "primary_constraint": primary_constraint, "customer_evidence_reported": customer_evidence,
        "runway_months": runway_months,
        "days_1_30": [actions[0], f"Map the main constraint: {primary_constraint}", "Set baseline metrics, owners and a weekly learning review."],
        "days_31_60": [actions[1], actions[2], "Run bounded experiments with written hypotheses and stop rules."],
        "days_61_90": ["Review customer evidence and unit economics before committing further budget.",
                       "Publish an executive review with decisions, risks and next-period priorities."],
        "qualification": "Initial planning scaffold based only on supplied context; verify capacity, cost and evidence before execution.",
    }
