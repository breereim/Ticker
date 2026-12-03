"""Material cross-component and AI-output validation checks."""

import unittest

from ai_review import DISCLOSURE, validate_output
from app import validate_drivers
from decision import evaluate_decision
from jnj_project1_fcff import BASE_ASSUMPTIONS, calculate_wacc, evaluate_model


class CapstoneChecks(unittest.TestCase):
    def test_corporate_output_changes_investment_margin_and_downside(self):
        base = evaluate_model()
        slower = evaluate_model({"revenue_growth": [x - .01 for x in BASE_ASSUMPTIONS["revenue_growth"]]})
        before = evaluate_decision(base, price=266.35, price_date="2026-09-10")
        after = evaluate_decision(slower, price=266.35, price_date="2026-09-10")
        self.assertLess(after["margin_of_safety"], before["margin_of_safety"])
        self.assertLess(after["downside_value"], before["downside_value"])
        self.assertEqual(before["action"], "WATCH / DEFER")
        self.assertIn("beta_basis_documented", before["failed_gates"])

    def test_sector_beta_reprices_same_cash_flows(self):
        legacy = evaluate_model()
        sector_wacc = calculate_wacc(.18, beta=.91)["wacc"]
        sector = evaluate_model({"wacc": sector_wacc})
        self.assertLess(sector["valuation"]["value_per_share"], legacy["valuation"]["value_per_share"])
        self.assertAlmostEqual(sector["valuation"]["value_per_share"], 170.60, places=2)

    def test_ai_guard_rejects_unsupported_bounded_claim(self):
        raw = '{"status":"bounded","evidence":"potential loss beyond amounts accrued cannot be estimated","reason":"Reserve is enough."}'
        with self.assertRaises(ValueError):
            validate_output(raw, DISCLOSURE)

    def test_ai_status_material_when_other_gates_clear(self):
        model = evaluate_model({"wacc": calculate_wacc(.18, beta=.91)["wacc"]})
        # Synthetic $100 price isolates the disclosure gate; it is not a market observation.
        kwargs = dict(price=100.0, price_date="2026-09-10", beta_basis_documented=True)
        bounded = evaluate_decision(model, ai_review={"status": "bounded", "source_date": "2026-02-11"}, **kwargs)
        ongoing = evaluate_decision(model, ai_review={"status": "ongoing", "source_date": "2026-02-11"}, **kwargs)
        self.assertEqual(bounded["action"], "ELIGIBLE FOR COMMITTEE CONSIDERATION")
        self.assertEqual(ongoing["action"], "WATCH / DEFER")

    def test_future_disclosure_cannot_enter_frozen_decision(self):
        model = evaluate_model({"wacc": calculate_wacc(.18, beta=.91)["wacc"]})
        verdict = evaluate_decision(
            model, price=100.0, price_date="2026-09-10",
            beta_basis_documented=True,
            ai_review={"status": "bounded", "source_date": "2026-10-01"},
        )
        self.assertEqual(verdict["action"], "WATCH / DEFER")
        self.assertIn("disclosure_known_by_price_date", verdict["failed_gates"])

    def test_bad_shared_price_date_fails(self):
        with self.assertRaises(ValueError):
            evaluate_decision(evaluate_model(), price=266.35, price_date="2026-01-01")

    def test_direct_api_driver_cannot_bypass_bounds(self):
        with self.assertRaises(ValueError):
            validate_drivers({"wacc": .20})
        with self.assertRaises(ValueError):
            validate_drivers({"revenue_growth": [.50] * 5})
        with self.assertRaises(ValueError):
            validate_drivers({"terminal_growth": float("nan")})


if __name__ == "__main__":
    unittest.main()
