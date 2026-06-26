"""Fundamental (intrinsic) equity and firm-value multiples.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations


def equity_multiples(payout_ratio, cost_of_equity, g_high, years_high, g_stable,
                     roe_stable):
    """eqmult.xls -- justified P/E and P/BV from a two-stage DDM's fundamentals."""
    # Justified forward P/E for a two-stage dividend payer (simplified).
    pe_high = payout_ratio * sum(((1 + g_high) / (1 + cost_of_equity)) ** t
                                 for t in range(1, years_high + 1))
    stable_payout = 1 - g_stable / roe_stable
    terminal_pe = stable_payout * (1 + g_stable) / (cost_of_equity - g_stable)
    pe = pe_high + terminal_pe / (1 + cost_of_equity) ** years_high
    pbv = roe_stable * stable_payout * (1 + g_stable) / (cost_of_equity - g_stable)
    return {"justified_PE": pe, "justified_PBV": pbv,
            "stable_payout": stable_payout}


def firm_multiples(reinvestment_rate, wacc, g_high, years_high, g_stable,
                   roc_stable, tax_rate, ebit_margin=None):
    """firmmult.xls -- justified EV/EBIT(1-t) (firm-value multiple) from 2-stage FCFF."""
    fwd = sum(((1 + g_high) / (1 + wacc)) ** t for t in range(1, years_high + 1))
    ev_ebit_high = (1 - reinvestment_rate) * fwd
    stable_rir = g_stable / roc_stable
    terminal = (1 - stable_rir) * (1 + g_stable) / (wacc - g_stable)
    ev_ebit_after_tax = ev_ebit_high + terminal / (1 + wacc) ** years_high
    return {"EV_to_aftertax_EBIT": ev_ebit_after_tax,
            "EV_to_EBIT": ev_ebit_after_tax * (1 - tax_rate),
            "stable_reinvestment_rate": stable_rir}
