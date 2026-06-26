"""Generic multi-stage DCF engines reused by the DDM / FCFE / FCFF models.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations


def two_stage_value(base_cf, g_high, years_high, r_high, g_stable, r_stable):
    """Value a two-stage growing cash-flow stream.

    base_cf grows at g_high for `years_high`, then a Gordon perpetuity at g_stable.
    Returns present value of the explicit phase + the discounted terminal value.
    """
    if r_stable <= g_stable:
        raise ValueError("stable discount rate must exceed stable growth")
    pv_explicit = 0.0
    cf = base_cf
    for t in range(1, years_high + 1):
        cf = base_cf * (1 + g_high) ** t
        pv_explicit += cf / (1 + r_high) ** t
    cf_terminal_next = base_cf * (1 + g_high) ** years_high * (1 + g_stable)
    terminal = cf_terminal_next / (r_stable - g_stable)
    pv_terminal = terminal / (1 + r_high) ** years_high
    return {"pv_explicit": pv_explicit, "terminal_value": terminal,
            "pv_terminal": pv_terminal, "value": pv_explicit + pv_terminal}


def three_stage_value(base_cf, g_high, years_high, r_high, years_transition,
                      g_stable, r_stable):
    """Three-stage model: high growth, linear transition, then stable perpetuity."""
    if r_stable <= g_stable:
        raise ValueError("stable discount rate must exceed stable growth")
    pv = 0.0
    cf = base_cf
    period = 0
    # Phase 1: constant high growth
    for _ in range(years_high):
        period += 1
        cf *= (1 + g_high)
        pv += cf / (1 + r_high) ** period
    # Phase 2: linear glide from g_high to g_stable and r_high to r_stable
    for k in range(1, years_transition + 1):
        period += 1
        frac = k / (years_transition + 1)
        g = g_high + (g_stable - g_high) * frac
        r = r_high + (r_stable - r_high) * frac
        cf *= (1 + g)
        pv += cf / (1 + r) ** period
    # Phase 3: terminal perpetuity on stable cash flow
    cf_terminal_next = cf * (1 + g_stable)
    terminal = cf_terminal_next / (r_stable - g_stable)
    pv_terminal = terminal / (1 + r_stable) ** period
    return {"pv_explicit": pv, "terminal_value": terminal,
            "pv_terminal": pv_terminal, "value": pv + pv_terminal}
