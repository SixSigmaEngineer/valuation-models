"""
Shared financial math primitives used across the toolkit.

The Six Sigma Engineer -- Valuation Models
Original implementations of standard corporate-finance and valuation math.
"""

from __future__ import annotations

import math
from typing import Sequence


# --------------------------------------------------------------------------- #
# Time value of money
# --------------------------------------------------------------------------- #
def npv(rate: float, cashflows: Sequence[float]) -> float:
    """Net present value. cashflows[0] is time 0 (usually the outflow)."""
    return sum(cf / (1.0 + rate) ** t for t, cf in enumerate(cashflows))


def irr(cashflows: Sequence[float], lo: float = -0.9999, hi: float = 10.0) -> float:
    """Internal rate of return via bisection (assumes one sign change)."""
    f_lo, f_hi = npv(lo, cashflows), npv(hi, cashflows)
    if f_lo * f_hi > 0:
        raise ValueError("IRR not bracketed; check the cash-flow signs.")
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        f_mid = npv(mid, cashflows)
        if abs(f_mid) < 1e-9:
            return mid
        if f_lo * f_mid < 0:
            hi = mid
        else:
            lo, f_lo = mid, f_mid
    return 0.5 * (lo + hi)


def gordon_growth(cashflow_next: float, discount_rate: float, growth: float) -> float:
    """Present value of a growing perpetuity (Gordon model)."""
    if discount_rate <= growth:
        raise ValueError("discount rate must exceed perpetual growth rate")
    return cashflow_next / (discount_rate - growth)


# --------------------------------------------------------------------------- #
# Statistics (simple OLS for beta estimation)
# --------------------------------------------------------------------------- #
def ols(y: Sequence[float], x: Sequence[float]) -> dict:
    """Ordinary least squares y = a + b*x. Returns slope, intercept, r2, se."""
    n = len(x)
    if n != len(y) or n < 3:
        raise ValueError("need equal-length series of length >= 3")
    mx = sum(x) / n
    my = sum(y) / n
    sxx = sum((xi - mx) ** 2 for xi in x)
    sxy = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
    syy = sum((yi - my) ** 2 for yi in y)
    beta = sxy / sxx
    alpha = my - beta * mx
    ss_res = sum((yi - (alpha + beta * xi)) ** 2 for xi, yi in zip(x, y))
    r2 = 1 - ss_res / syy if syy else 0.0
    se_beta = math.sqrt((ss_res / (n - 2)) / sxx) if n > 2 else float("nan")
    return {"beta": beta, "alpha": alpha, "r2": r2, "se_beta": se_beta, "n": n}


# --------------------------------------------------------------------------- #
# Normal distribution & Black-Scholes
# --------------------------------------------------------------------------- #
def norm_cdf(x: float) -> float:
    """Standard normal CDF via the error function."""
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def black_scholes(
    spot: float,
    strike: float,
    rate: float,
    sigma: float,
    maturity: float,
    dividend_yield: float = 0.0,
    option: str = "call",
) -> dict:
    """Dividend-adjusted Black-Scholes-Merton option value."""
    if maturity <= 0 or sigma <= 0:
        raise ValueError("maturity and sigma must be positive")
    d1 = (
        math.log(spot / strike)
        + (rate - dividend_yield + 0.5 * sigma**2) * maturity
    ) / (sigma * math.sqrt(maturity))
    d2 = d1 - sigma * math.sqrt(maturity)
    disc_s = spot * math.exp(-dividend_yield * maturity)
    disc_k = strike * math.exp(-rate * maturity)
    if option == "call":
        value = disc_s * norm_cdf(d1) - disc_k * norm_cdf(d2)
    elif option == "put":
        value = disc_k * norm_cdf(-d2) - disc_s * norm_cdf(-d1)
    else:
        raise ValueError("option must be 'call' or 'put'")
    return {"value": value, "d1": d1, "d2": d2, "N_d1": norm_cdf(d1), "N_d2": norm_cdf(d2)}
