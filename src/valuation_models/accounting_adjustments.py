"""Accounting adjustments: operating leases, R&D capitalization, net capex.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations


def capitalize_operating_leases(commitments, pretax_cost_of_debt):
    """oplease.xls -- convert lease commitments to a debt-equivalent and adjust EBIT."""
    debt_value = sum(c / (1 + pretax_cost_of_debt) ** t
                     for t, c in enumerate(commitments, 1))
    first_year = commitments[0] if commitments else 0.0
    depreciation = debt_value / len(commitments) if commitments else 0.0
    adj_operating_income = first_year - depreciation  # added back, then depreciated
    return {
        "debt_value_of_leases": debt_value,
        "imputed_depreciation": depreciation,
        "operating_income_adjustment": adj_operating_income,
    }


def capitalize_rd(rd_expenses, amortizable_life):
    """R&DConv.xls -- capitalize R&D into a research asset and restate income.

    rd_expenses: list from current year (index 0) back `life` years.
    """
    life = amortizable_life
    research_asset = 0.0
    amortization = 0.0
    for age, spend in enumerate(rd_expenses):
        if age == 0:
            unamortized = 1.0  # current year's R&D not yet amortized
        else:
            unamortized = max(0.0, (life - age) / life)
        research_asset += spend * unamortized
        if age > 0:
            amortization += spend / life
    current_rd = rd_expenses[0] if rd_expenses else 0.0
    return {
        "research_asset": research_asset,
        "rd_amortization": amortization,
        "operating_income_adjustment": current_rd - amortization,
    }


def net_capex_stable_growth(ebit, tax_rate, growth, return_on_capital):
    """cpxest.xls -- reinvestment (net capex + WC) needed in stable growth."""
    reinvestment_rate = growth / return_on_capital if return_on_capital else 0.0
    nopat = ebit * (1 - tax_rate)
    reinvestment = nopat * reinvestment_rate
    return {
        "reinvestment_rate": reinvestment_rate,
        "reinvestment_dollar": reinvestment,
        "fcff": nopat - reinvestment,
    }
