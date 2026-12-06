"""Investment decision layer fed by the reused corporate valuation engine."""

from datetime import date
from math import isfinite

from jnj_project1_fcff import dcf

VALUATION_DATE = date(2026, 9, 10)
DEFAULT_MIN_MARGIN = 0.25  # Student confirmed Dec 6, 2026; committee challenge remains.
DEFAULT_MAX_DOWNSIDE = 0.15  # Student confirmed Dec 6, 2026; one-input WACC stress.
WACC_STRESS = 0.0075  # +75 basis points, holding operating forecasts fixed.


def evaluate_decision(model: dict, *, price: float, price_date: str,
                      ai_review: dict | None = None,
                      beta_basis_documented: bool = False,
                      min_margin: float = DEFAULT_MIN_MARGIN,
                      max_downside: float = DEFAULT_MAX_DOWNSIDE) -> dict:
    if not isfinite(price) or price <= 0:
        raise ValueError("Price must be a positive finite USD/share value.")
    try:
        observed = date.fromisoformat(price_date)
    except ValueError as exc:
        raise ValueError("Price date must be YYYY-MM-DD.") from exc
    if observed < VALUATION_DATE or observed > date.today():
        raise ValueError("Price date must be between the valuation date and today.")
    if not 0 < min_margin < 1 or not 0 <= max_downside < 1:
        raise ValueError("Policy thresholds must be valid decimal fractions.")

    checks = model["checks"]
    accounting_pass = all(
        value if isinstance(value, bool) else abs(value) <= 0.05
        for value in checks.values()
    )
    base_value = model["valuation"]["value_per_share"]
    assumptions = model["assumptions"]
    stressed_wacc = assumptions["wacc"] + WACC_STRESS
    stressed = dcf(model["forecasts"], {**assumptions, "wacc": stressed_wacc})
    downside_value = stressed["value_per_share"]
    margin = 1 - price / base_value
    downside_return = downside_value / price - 1
    disclosure_status = None if ai_review is None else ai_review.get("status")
    disclosure_cleared = disclosure_status == "bounded"
    try:
        disclosure_date = date.fromisoformat(ai_review["source_date"]) if ai_review else None
    except (ValueError, KeyError, TypeError) as exc:
        raise ValueError("AI review needs a valid source date.") from exc

    gates = {
        "accounting_checks": accounting_pass,
        "price_and_valuation_dates_aligned": observed == VALUATION_DATE,
        "base_margin_at_least_draft_minimum": margin >= min_margin,
        "one_input_downside_within_draft_limit": downside_return >= -max_downside,
        "beta_basis_documented": beta_basis_documented,
        "disclosure_known_by_price_date": disclosure_date is not None and disclosure_date <= observed,
        "disclosure_risk_bounded": disclosure_cleared,
    }
    if not accounting_pass:
        action = "DO NOT USE MODEL OUTPUT"
    elif all(gates.values()):
        action = "ELIGIBLE FOR COMMITTEE CONSIDERATION"
    else:
        action = "WATCH / DEFER"
    return {
        "action": action,
        "system_verdict": "REVISE BEFORE DECISION USE" if not all(gates.values()) else "APPROVE FOR CONDITIONAL DECISION USE",
        "price": price,
        "price_date": price_date,
        "base_value": base_value,
        "margin_of_safety": margin,
        "downside_driver": "WACC +75 basis points only",
        "downside_wacc": stressed_wacc,
        "downside_value": downside_value,
        "downside_return_from_price": downside_return,
        "policy": {"minimum_margin": min_margin, "maximum_downside": max_downside,
                   "status": "student-confirmed December 6, 2026; proposed for committee use"},
        "gates": gates,
        "failed_gates": [name for name, passed in gates.items() if not passed],
        "cannot_establish": [
            "A JNJ-specific beta measured at the frozen valuation date; sector proxies are a judgment choice",
            "A current investment decision from the frozen FY2025 financial bridge alone",
            "Future litigation cash costs beyond the filing's accrual",
        ],
    }
