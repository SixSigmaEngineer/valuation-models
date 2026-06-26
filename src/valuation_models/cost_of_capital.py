"""Cost of capital, ratings, risk premiums.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations

# Damodaran-style synthetic-rating grid (interest-coverage -> rating, default spread).
# Values are illustrative defaults; update spreads to current market levels.
_RATING_GRID = [
    (8.50, "AAA", 0.0069), (6.50, "AA", 0.0085), (5.50, "A+", 0.0107),
    (4.25, "A", 0.0118), (3.00, "A-", 0.0133), (2.50, "BBB", 0.0159),
    (2.25, "BB+", 0.0193), (2.00, "BB", 0.0237), (1.75, "B+", 0.0300),
    (1.50, "B", 0.0378), (1.25, "B-", 0.0462), (0.80, "CCC", 0.0778),
    (0.65, "CC", 0.0880), (0.20, "C", 0.1076), (-1e9, "D", 0.1500),
]


def cost_of_equity(riskfree, beta, erp):
    """CAPM cost of equity."""
    return {"cost_of_equity": riskfree + beta * erp}


def synthetic_rating(ebit, interest_expense, riskfree):
    """ratings.xls -- synthetic rating & pre-tax cost of debt from coverage."""
    coverage = ebit / interest_expense if interest_expense else float("inf")
    rating, spread = "AAA", _RATING_GRID[0][2]
    for threshold, r, s in _RATING_GRID:
        if coverage >= threshold:
            rating, spread = r, s
            break
    return {
        "interest_coverage": coverage,
        "synthetic_rating": rating,
        "default_spread": spread,
        "pretax_cost_of_debt": riskfree + spread,
    }


def wacc(equity_value, debt_value, cost_of_equity, pretax_cost_of_debt, tax_rate):
    """wacccalc.xls -- weighted average cost of capital."""
    v = equity_value + debt_value
    we, wd = equity_value / v, debt_value / v
    after_tax_kd = pretax_cost_of_debt * (1 - tax_rate)
    return {
        "weight_equity": we,
        "weight_debt": wd,
        "after_tax_cost_of_debt": after_tax_kd,
        "WACC": we * cost_of_equity + wd * after_tax_kd,
    }


def implied_premium(index_level, expected_cashflow, growth, riskfree, years=5,
                    terminal_growth=None):
    """implprem.xls -- solve for the equity risk premium that prices the index."""
    from ._core import npv
    tg = terminal_growth if terminal_growth is not None else riskfree
    cfs = [expected_cashflow * (1 + growth) ** t for t in range(1, years + 1)]

    def price(req_return):
        pv = sum(cf / (1 + req_return) ** t for t, cf in enumerate(cfs, 1))
        terminal = cfs[-1] * (1 + tg) / (req_return - tg)
        pv += terminal / (1 + req_return) ** years
        return pv

    lo, hi = riskfree + 1e-4, 0.40
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if price(mid) > index_level:
            lo = mid
        else:
            hi = mid
    req = 0.5 * (lo + hi)
    return {"required_return": req, "implied_erp": req - riskfree}


def implied_roc_roe(growth_rate, reinvestment_rate):
    """impliedROCROE.xls -- return on capital implied by g and reinvestment."""
    roc = growth_rate / reinvestment_rate if reinvestment_rate else float("nan")
    return {"implied_return_on_capital": roc}
