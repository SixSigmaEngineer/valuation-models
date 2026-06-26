"""Dividend policy and buyback analysis.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations


def potential_dividends(net_income, depreciation, capex, change_wc,
                        net_debt_issued, dividends_paid):
    """dividends.xls -- FCFE (potential dividends) vs actual dividends."""
    fcfe = net_income + depreciation - capex - change_wc + net_debt_issued
    return {
        "FCFE": fcfe,
        "actual_dividends": dividends_paid,
        "surplus_or_deficit": fcfe - dividends_paid,
        "payout_vs_potential": dividends_paid / fcfe if fcfe else float("nan"),
    }


def buyback_effect(net_income, shares, price, cash_used, interest_rate_on_cash,
                   tax_rate):
    """buybacks.xls -- effect of a buyback on EPS and value per share."""
    eps_before = net_income / shares
    shares_bought = cash_used / price
    forgone_after_tax_income = cash_used * interest_rate_on_cash * (1 - tax_rate)
    new_ni = net_income - forgone_after_tax_income
    new_shares = shares - shares_bought
    eps_after = new_ni / new_shares
    return {
        "eps_before": eps_before,
        "shares_repurchased": shares_bought,
        "eps_after": eps_after,
        "eps_change_pct": eps_after / eps_before - 1,
        "accretive": eps_after > eps_before,
    }
