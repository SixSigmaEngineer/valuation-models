"""Free Cash Flow to Equity models (stable, two-stage, three-stage, general).

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import gordon_growth
from ._dcf import two_stage_value, three_stage_value


def fcfe_from_fundamentals(net_income, depreciation, capex, change_wc, net_borrowing):
    """Build FCFE from its components."""
    return net_income + depreciation - capex - change_wc + net_borrowing


def fcfe_stable(fcfe0, cost_of_equity, growth):
    """fcfest.xls -- stable-growth FCFE value of equity."""
    return {"equity_value": gordon_growth(fcfe0 * (1 + growth), cost_of_equity, growth)}


def fcfe_two_stage(fcfe0, g_high, years_high, ke_high, g_stable, ke_stable):
    """fcfe2st.xls -- two-stage FCFE model."""
    r = two_stage_value(fcfe0, g_high, years_high, ke_high, g_stable, ke_stable)
    r["equity_value"] = r["value"]
    return r


def fcfe_three_stage(fcfe0, g_high, years_high, ke_high, years_transition,
                     g_stable, ke_stable):
    """fcfe3st.xls -- three-stage FCFE model."""
    r = three_stage_value(fcfe0, g_high, years_high, ke_high, years_transition,
                          g_stable, ke_stable)
    r["equity_value"] = r["value"]
    return r


def fcfe_general(fcfe0, g_high, years_high, ke_high, years_transition,
                 g_stable, ke_stable):
    """fcfeginzu.xls -- general FCFE model (stable / 2-stage / 3-stage)."""
    if years_transition == 0:
        return fcfe_two_stage(fcfe0, g_high, years_high, ke_high, g_stable, ke_stable)
    return fcfe_three_stage(fcfe0, g_high, years_high, ke_high, years_transition,
                            g_stable, ke_stable)
