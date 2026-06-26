"""Capital structure: APV, cost-of-capital optimization, debt design.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from .cost_of_capital import synthetic_rating, wacc, cost_of_equity


def apv(unlevered_value, debt, tax_rate, pretax_cost_of_debt, prob_default,
        bankruptcy_cost_pct):
    """apv.xls -- Adjusted Present Value: unlevered value + tax shield - distress."""
    tax_benefit = tax_rate * debt
    expected_bankruptcy_cost = prob_default * bankruptcy_cost_pct * (
        unlevered_value + tax_benefit
    )
    return {
        "unlevered_value": unlevered_value,
        "tax_benefit_of_debt": tax_benefit,
        "expected_bankruptcy_cost": expected_bankruptcy_cost,
        "levered_value": unlevered_value + tax_benefit - expected_bankruptcy_cost,
    }


def optimal_capital_structure(ebit, riskfree, erp, unlevered_beta, firm_value,
                              tax_rate, debt_ratios=None):
    """capstru.xls -- find the debt ratio that minimizes WACC (cost-of-capital view)."""
    if debt_ratios is None:
        debt_ratios = [i / 10 for i in range(0, 10)]
    rows = []
    for dr in debt_ratios:
        de = dr / (1 - dr) if dr < 1 else 1e9
        beta_l = unlevered_beta * (1 + (1 - tax_rate) * de)
        ke = cost_of_equity(riskfree, beta_l, erp)["cost_of_equity"]
        interest = firm_value * dr * (riskfree + 0.02)  # rough first pass
        rating = synthetic_rating(ebit, max(interest, 1e-6), riskfree)
        kd = rating["pretax_cost_of_debt"]
        w = wacc(firm_value * (1 - dr), firm_value * dr, ke, kd, tax_rate)
        rows.append({"debt_ratio": dr, "beta": beta_l, "cost_of_equity": ke,
                     "rating": rating["synthetic_rating"], "pretax_kd": kd,
                     "WACC": w["WACC"]})
    best = min(rows, key=lambda r: r["WACC"])
    return {"schedule": rows, "optimal_debt_ratio": best["debt_ratio"],
            "min_WACC": best["WACC"]}


def debt_design_duration(annual_cashflows, discount_rate):
    """macrodur.xls -- Macaulay duration of asset cash flows (debt-design input)."""
    pv_total = sum(cf / (1 + discount_rate) ** t
                   for t, cf in enumerate(annual_cashflows, 1))
    weighted = sum(t * cf / (1 + discount_rate) ** t
                   for t, cf in enumerate(annual_cashflows, 1))
    duration = weighted / pv_total if pv_total else float("nan")
    return {"asset_duration_yrs": duration, "pv_assets": pv_total}
