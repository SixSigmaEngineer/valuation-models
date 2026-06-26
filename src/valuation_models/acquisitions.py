"""Acquisition valuation: LBO, synergy, control.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import gordon_growth, irr


def lbo_value(ebitda, entry_multiple, exit_multiple, debt_multiple, ebitda_growth,
              interest_rate, fcf_conversion, tax_rate, hold_years):
    """lboval.xls -- equity and firm value in a leveraged buyout."""
    entry_ev = ebitda * entry_multiple
    debt = ebitda * debt_multiple
    sponsor_equity = entry_ev - debt
    e = ebitda
    for _ in range(hold_years):
        e *= (1 + ebitda_growth)
        interest = debt * interest_rate
        fcf = e * fcf_conversion - interest * (1 - tax_rate)
        debt -= max(0.0, fcf)
    exit_ev = e * exit_multiple
    exit_equity = exit_ev - max(debt, 0.0)
    moic = exit_equity / sponsor_equity if sponsor_equity else float("nan")
    return {"entry_ev": entry_ev, "sponsor_equity": sponsor_equity,
            "exit_equity": exit_equity, "MOIC": moic,
            "IRR": moic ** (1 / hold_years) - 1 if moic > 0 else float("nan")}


def synergy_value(combined_growth, standalone_growth, combined_ebit, tax_rate,
                  wacc, years_to_synergy, cost_savings):
    """synergyvaluation.xls -- value operating + growth synergies in a merger."""
    annual_savings_value = cost_savings * (1 - tax_rate) / wacc
    growth_synergy = combined_ebit * (1 - tax_rate) * (combined_growth - standalone_growth)
    pv_growth = growth_synergy / (wacc - combined_growth) if wacc > combined_growth else 0.0
    discount = (1 + wacc) ** years_to_synergy
    return {"value_cost_synergy": annual_savings_value,
            "value_growth_synergy": pv_growth / discount,
            "total_synergy": annual_savings_value + pv_growth / discount}


def control_value(status_quo_value, optimal_value, prob_of_change):
    """controlvalue.xls -- value of control = expected uplift from better management."""
    uplift = optimal_value - status_quo_value
    return {"value_of_control": uplift,
            "expected_control_premium": prob_of_change * uplift,
            "value_with_control": status_quo_value + prob_of_change * uplift}
