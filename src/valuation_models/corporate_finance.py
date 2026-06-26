"""Corporate finance models: capital budgeting, risk/beta, returns.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import npv, irr, ols


def capital_budgeting(cashflows, hurdle_rate):
    """capbudg.xls -- project NPV, IRR, payback and profitability index.

    cashflows[0] is the initial outlay (negative).
    """
    project_npv = npv(hurdle_rate, cashflows)
    project_irr = irr(cashflows)
    # discounted payback
    cum, payback = 0.0, None
    for t, cf in enumerate(cashflows):
        cum += cf / (1 + hurdle_rate) ** t
        if cum >= 0 and payback is None and t > 0:
            payback = t
    inflow_pv = npv(hurdle_rate, [0] + list(cashflows[1:]))
    pi = inflow_pv / -cashflows[0] if cashflows[0] else float("nan")
    return {
        "NPV": project_npv,
        "IRR": project_irr,
        "discounted_payback_yrs": payback,
        "profitability_index": pi,
        "accept": project_npv > 0,
    }


def estimate_beta(stock_returns, market_returns, riskfree=0.0):
    """risk.xls -- regress stock on market to get beta, Jensen's alpha, R^2."""
    reg = ols(stock_returns, market_returns)
    jensen_alpha = reg["alpha"]
    return {
        "beta": reg["beta"],
        "jensen_alpha": jensen_alpha,
        "r_squared": reg["r2"],
        "se_beta": reg["se_beta"],
        "market_risk_pct": reg["r2"],
        "firm_specific_risk_pct": 1 - reg["r2"],
    }


def regression_checker(alpha, beta, se_beta, riskfree, erp):
    """riskchecker.xls -- sanity-check a return regression's outputs."""
    beta_low, beta_high = beta - 2 * se_beta, beta + 2 * se_beta
    expected_return = riskfree + beta * erp
    annualized_alpha = (1 + alpha) ** 12 - 1  # if monthly intercept
    return {
        "beta_95_low": beta_low,
        "beta_95_high": beta_high,
        "expected_return": expected_return,
        "annualized_alpha": annualized_alpha,
        "outperformed": alpha > 0,
    }


def lever_beta(unlevered_beta, tax_rate, debt_equity):
    """levbeta.xls -- relever an unlevered (asset) beta at a given D/E."""
    return {"levered_beta": unlevered_beta * (1 + (1 - tax_rate) * debt_equity)}


def unlever_beta(levered_beta, tax_rate, debt_equity):
    """levbeta.xls -- strip leverage out of an equity beta."""
    return {"unlevered_beta": levered_beta / (1 + (1 - tax_rate) * debt_equity)}


def accounting_returns(ebit, tax_rate, invested_capital, net_income, equity):
    """returncalculator.xls -- ROIC and ROE, and spreads over cost."""
    nopat = ebit * (1 - tax_rate)
    roic = nopat / invested_capital
    roe = net_income / equity
    return {"NOPAT": nopat, "ROIC": roic, "ROE": roe}
