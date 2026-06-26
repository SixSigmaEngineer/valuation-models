"""Real-option models in corporate finance and valuation.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
import math
from ._core import black_scholes


def option_to_delay(pv_cashflows, investment, rate, sigma, years, dividend_yield=0.0):
    """delay.xls -- value the option to delay a project (a call on the asset)."""
    bs = black_scholes(pv_cashflows, investment, rate, sigma, years,
                       dividend_yield, "call")
    return {"option_value": bs["value"], "intrinsic": max(0.0, pv_cashflows - investment)}


def option_to_expand(pv_expansion, expansion_cost, rate, sigma, years,
                     dividend_yield=0.0):
    """expand.xls -- value the option to expand into a larger project."""
    bs = black_scholes(pv_expansion, expansion_cost, rate, sigma, years,
                       dividend_yield, "call")
    return {"expansion_option_value": bs["value"]}


def option_to_abandon(continuation_value, salvage_value, rate, sigma, years):
    """abandon.xls -- value the option to abandon (a put at salvage value)."""
    bs = black_scholes(continuation_value, salvage_value, rate, sigma, years,
                       0.0, "put")
    return {"abandonment_option_value": bs["value"]}


def financial_flexibility(annual_reinvestment_need, quality_of_projects_excess,
                          rate, sigma, years):
    """flexval.xls -- value of maintaining excess debt capacity as an option."""
    underlying = annual_reinvestment_need
    strike = annual_reinvestment_need
    bs = black_scholes(underlying * (1 + quality_of_projects_excess), strike,
                       rate, sigma, years, 0.0, "call")
    return {"value_of_flexibility": bs["value"]}


def equity_as_option(firm_value, face_value_debt, rate, sigma, maturity,
                     dividend_yield=0.0):
    """equity.xls -- value equity in a levered firm as a call on firm value."""
    bs = black_scholes(firm_value, face_value_debt, rate, sigma, maturity,
                       dividend_yield, "call")
    return {"equity_value": bs["value"],
            "implied_debt_value": firm_value - bs["value"],
            "prob_default": 1 - bs["N_d2"]}


def natural_resource_option(reserve_value, development_cost, rate, sigma,
                            years_to_expiry, net_production_yield):
    """natres.xls -- value an undeveloped natural-resource reserve as an option."""
    bs = black_scholes(reserve_value, development_cost, rate, sigma,
                       years_to_expiry, net_production_yield, "call")
    return {"resource_option_value": bs["value"]}


def patent_option(pv_cashflows, development_cost, rate, sigma, years_to_expiry,
                  cost_of_delay=None):
    """project.xls -- value a product patent as an option to develop."""
    dy = cost_of_delay if cost_of_delay is not None else 1.0 / years_to_expiry
    bs = black_scholes(pv_cashflows, development_cost, rate, sigma, years_to_expiry,
                       dy, "call")
    return {"patent_value": bs["value"]}
