"""Reconcile different DCF approaches to the same firm/equity value.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import gordon_growth


def fcfe_vs_ddm(fcfe0, dividend0, cost_of_equity, growth):
    """fcfevsddm.xls -- gap between paying out FCFE vs actual dividends."""
    v_fcfe = gordon_growth(fcfe0 * (1 + growth), cost_of_equity, growth)
    v_ddm = gordon_growth(dividend0 * (1 + growth), cost_of_equity, growth)
    return {"value_fcfe": v_fcfe, "value_ddm": v_ddm,
            "cash_build_up": v_fcfe - v_ddm}


def fcff_vs_fcfe(fcff0, wacc, net_debt, fcfe0, cost_of_equity, growth):
    """fcffvsfcfe.xls -- equity value via FCFF (minus debt) vs direct FCFE."""
    firm = gordon_growth(fcff0 * (1 + growth), wacc, growth)
    eq_via_fcff = firm - net_debt
    eq_direct = gordon_growth(fcfe0 * (1 + growth), cost_of_equity, growth)
    return {"equity_via_fcff": eq_via_fcff, "equity_via_fcfe": eq_direct,
            "difference": eq_via_fcff - eq_direct}


def dcf_vs_eva(invested_capital, nopat, wacc, growth):
    """fcffeva.xls -- show DCF firm value equals capital + PV(EVA)."""
    eva = nopat - wacc * invested_capital
    pv_eva = eva * (1 + growth) / (wacc - growth)
    dcf_value = gordon_growth(nopat * (1 + growth) * (1 - growth / wacc), wacc, growth) \
        if wacc > growth else float("nan")
    return {"EVA": eva, "capital_plus_pv_eva": invested_capital + pv_eva,
            "dcf_firm_value": dcf_value}


def gross_vs_net_debt(firm_value, cash, debt, cost_of_equity, after_tax_kd,
                      equity_value, growth=0.0):
    """GrossvsNet.xls -- why gross-debt and net-debt approaches can diverge."""
    net_debt = debt - cash
    equity_gross = firm_value - debt + cash
    equity_net = firm_value - net_debt
    return {"net_debt": net_debt, "equity_gross_approach": equity_gross,
            "equity_net_approach": equity_net,
            "difference": equity_gross - equity_net}
