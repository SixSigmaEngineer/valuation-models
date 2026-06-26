"""Income-property valuation.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import npv, gordon_growth


def income_property_value(noi0, growth_explicit, years, discount_rate,
                          terminal_cap_rate, debt=0.0):
    """reval.xls -- value an income property and the equity stake in it."""
    pv, noi = 0.0, noi0
    for t in range(1, years + 1):
        noi *= (1 + growth_explicit)
        pv += noi / (1 + discount_rate) ** t
    terminal = noi * (1 + growth_explicit) / terminal_cap_rate
    pv_terminal = terminal / (1 + discount_rate) ** years
    property_value = pv + pv_terminal
    return {"property_value": property_value, "pv_operations": pv,
            "pv_terminal": pv_terminal, "equity_value": property_value - debt}
