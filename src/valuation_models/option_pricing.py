"""Black-Scholes option models, warrants, and binomial-input conversion.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
import math
from ._core import black_scholes


def black_scholes_short_term(spot, strike, rate, sigma, maturity,
                             dividend_yield=0.0, option="call"):
    """optst.xls -- dividend-adjusted Black-Scholes for short-term options."""
    return black_scholes(spot, strike, rate, sigma, maturity, dividend_yield, option)


def black_scholes_long_term(spot, strike, rate, sigma, maturity,
                            dividend_yield, option="call"):
    """optlt.xls -- long-term option value using continuous dividend yield."""
    return black_scholes(spot, strike, rate, sigma, maturity, dividend_yield, option)


def warrant_value(spot, strike, rate, sigma, maturity, dividend_yield,
                  shares_outstanding, warrants_issued, iterations=100):
    """warrant.xls -- dilution-adjusted option value for warrants / mgmt options."""
    dilution = shares_outstanding / (shares_outstanding + warrants_issued)
    w = spot
    for _ in range(iterations):
        adj_spot = spot + (warrants_issued / shares_outstanding) * w
        raw = black_scholes(adj_spot, strike, rate, sigma, maturity,
                            dividend_yield, "call")["value"]
        w = dilution * raw
    return {"warrant_value": w, "dilution_factor": dilution}


def bs_to_binomial(sigma, maturity, steps):
    """bstobin.xls -- convert a Black-Scholes sigma into binomial up/down moves."""
    dt = maturity / steps
    u = math.exp(sigma * math.sqrt(dt))
    d = 1 / u
    return {"dt": dt, "up_factor": u, "down_factor": d}
