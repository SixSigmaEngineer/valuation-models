"""Value-enhancement diagnostics: EVA, CFROI, restructuring.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import gordon_growth


def eva(nopat, invested_capital, wacc):
    """fcffeva.xls -- Economic Value Added and its capitalized value."""
    economic_value_added = nopat - wacc * invested_capital
    return {"EVA": economic_value_added,
            "capitalized_EVA": economic_value_added / wacc if wacc else float("nan")}


def cfroi(gross_cash_flow, gross_investment, asset_life, salvage_value):
    """cfroi.xls -- Cash Flow Return on Investment (an IRR on existing assets)."""
    from ._core import irr
    flows = [-gross_investment] + [gross_cash_flow] * (asset_life - 1) \
        + [gross_cash_flow + salvage_value]
    return {"CFROI": irr(flows)}


def value_enhancement(base_fcff, wacc, growth, new_margin_uplift, base_revenue,
                      tax_rate):
    """valenh.xls -- quick estimate of value created by a restructuring."""
    base_value = gordon_growth(base_fcff * (1 + growth), wacc, growth)
    extra_fcff = base_revenue * new_margin_uplift * (1 - tax_rate)
    new_value = gordon_growth((base_fcff + extra_fcff) * (1 + growth), wacc, growth)
    return {"base_value": base_value, "restructured_value": new_value,
            "value_created": new_value - base_value}


def eva_three_stage(fcff0, g_high, years_high, wacc_high, years_transition,
                    g_stable, wacc_stable, invested_capital, nopat0, net_debt=0.0):
    """evavaln.xls -- three-stage FCFF valuation expressed in EVA terms."""
    from .fcff import fcff_three_stage
    dcf = fcff_three_stage(fcff0, g_high, years_high, wacc_high, years_transition,
                           g_stable, wacc_stable, net_debt)
    current_eva = nopat0 - wacc_stable * invested_capital
    return {"firm_value": dcf["firm_value"], "equity_value": dcf["equity_value"],
            "current_EVA": current_eva,
            "value_added_over_capital": dcf["firm_value"] - invested_capital}
