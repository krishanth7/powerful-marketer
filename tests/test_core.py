import unittest

from powerful_marketer_core import (
    analyze_conversion_funnel, build_30_60_90_plan, build_experiment_brief,
    calculate_unit_economics, diagnose_company_stage, score_growth_experiment, score_icp_fit,
)


class CoreTests(unittest.TestCase):
    def test_unit_economics(self):
        result = calculate_unit_economics(10000, 20, 500, 80, 5)
        self.assertEqual(result["customer_acquisition_cost"], 500)
        self.assertEqual(result["gross_profit_payback_months"], 1.25)

    def test_zero_churn_is_not_infinite_ltv(self):
        result = calculate_unit_economics(1000, 10, 100, 50, 0)
        self.assertIsNone(result["simple_gross_profit_ltv"])

    def test_funnel_rates(self):
        result = analyze_conversion_funnel(1000, 100, 50, 20, 5)
        self.assertEqual(result["conversion_rates_pct"]["visitor_to_lead"], 10)

    def test_inconsistent_funnel_is_rejected(self):
        with self.assertRaises(ValueError):
            analyze_conversion_funnel(100, 120, 50, 20, 5)

    def test_stage_flags_missing_proof(self):
        result = diagnose_company_stage("seed", "B2B SaaS", "MVP", 5, 0, False, False)
        self.assertEqual(len(result["constraints_and_evidence_gaps"]), 4)

    def test_icp_and_ice_are_heuristics(self):
        self.assertEqual(score_icp_fit(5, 4, 3, 5, 4)["normalised_score_pct"], 84)
        self.assertEqual(score_growth_experiment(5, 4, 3, 7)["ice_score"], 60)

    def test_brief_requires_decision_rule(self):
        with self.assertRaises(ValueError):
            build_experiment_brief("problem", "hypothesis", "SMB", "onboarding", "activation",
                                   "refund", "", 14, "owner")

    def test_plan_has_30_60_90_phases(self):
        result = build_30_60_90_plan("mvp", "B2B SaaS", "activation", "5 design partners", 8)
        self.assertEqual(len(result["days_1_30"]), 3)
        self.assertEqual(len(result["days_31_60"]), 3)
        self.assertEqual(len(result["days_61_90"]), 3)


if __name__ == "__main__":
    unittest.main()
