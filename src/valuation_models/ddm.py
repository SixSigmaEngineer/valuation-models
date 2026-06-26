"""Dividend Discount Models (stable, two-stage, three-stage, general).

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import gordon_growth
from ._dcf import two_stage_value, three_stage_value


def ddm_stable(dividend0, cost_of_equity, growth):
    """ddmst.xls -- Gordon-growth dividend discount value per share."""
    return {"value_per_share": gordon_growth(dividend0 * (1 + growth),
                                              cost_of_equity, growth)}


def ddm_two_stage(dividend0, g_high, years_high, ke_high, g_stable, ke_stable):
    """ddm2st.xls -- two-stage dividend discount model."""
    return two_stage_value(dividend0, g_high, years_high, ke_high, g_stable, ke_stable)


def ddm_three_stage(dividend0, g_high, years_high, ke_high, years_transition,
                    g_stable, ke_stable):
    """ddm3st.xls -- three-stage dividend discount model."""
    return three_stage_value(dividend0, g_high, years_high, ke_high,
                             years_transition, g_stable, ke_stable)


def ddm_general(dividend0, g_high, years_high, ke_high, years_transition,
                g_stable, ke_stable):
    """divginzu.xls -- general DDM that collapses to stable/2-stage/3-stage."""
    if years_high == 0 and years_transition == 0:
        return ddm_stable(dividend0, ke_stable, g_stable)
    if years_transition == 0:
        return ddm_two_stage(dividend0, g_high, years_high, ke_high, g_stable, ke_stable)
    return ddm_three_stage(dividend0, g_high, years_high, ke_high,
                           years_transition, g_stable, ke_stable)
