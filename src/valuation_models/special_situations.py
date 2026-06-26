"""Valuation for special cases: financial firms, distress, private, high growth.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import gordon_growth, npv


def excess_equity_return(book_equity, roe, cost_of_equity, g_high, years_high,
                         g_stable, roe_stable):
    """eqexret.xls -- value a bank via excess returns to equity over book value."""
    pv_excess, equity = 0.0, book_equity
    for t in range(1, years_high + 1):
        excess = (roe - cost_of_equity) * equity
        pv_excess += excess / (1 + cost_of_equity) ** t
        equity *= (1 + g_high)
    terminal_excess = (roe_stable - cost_of_equity) * equity * (1 + g_stable)
    terminal = terminal_excess / (cost_of_equity - g_stable)
    pv_excess += terminal / (1 + cost_of_equity) ** years_high
    return {"book_equity": book_equity, "pv_excess_returns": pv_excess,
            "equity_value": book_equity + pv_excess}


def normalized_earnings(earnings_history, method="average"):
    """normearn.xls -- normalize earnings for a troubled/cyclical firm."""
    n = len(earnings_history)
    if method == "average":
        norm = sum(earnings_history) / n
    else:  # most recent margin applied... here simple median
        s = sorted(earnings_history)
        norm = s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])
    return {"normalized_earnings": norm}


def distress_probability(bond_price, face_value, coupon, years, riskfree):
    """distress.xls -- back out cumulative default probability from a bond price."""
    coupons = [coupon] * years
    coupons[-1] += face_value
    riskfree_price = npv(riskfree, [0] + coupons)

    def price_given_p(p):
        # p = annual prob of default, zero recovery (simple version)
        survive = 1.0
        pv = 0.0
        for t, c in enumerate(coupons, 1):
            survive *= (1 - p)
            pv += survive * c / (1 + riskfree) ** t
        return pv

    lo, hi = 0.0, 0.99
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if price_given_p(mid) > bond_price:
            lo = mid
        else:
            hi = mid
    annual_p = 0.5 * (lo + hi)
    cumulative = 1 - (1 - annual_p) ** years
    return {"annual_default_prob": annual_p, "cumulative_default_prob": cumulative,
            "riskfree_bond_price": riskfree_price}


def private_discount_rate(riskfree, beta, erp, market_correlation):
    """pvtdiscrate.xls -- total-beta cost of equity for an undiversified owner."""
    total_beta = beta / market_correlation if market_correlation else float("inf")
    return {"total_beta": total_beta,
            "private_cost_of_equity": riskfree + total_beta * erp}


def minority_discount(control_value, status_quo_value):
    """minoritydiscount.xls -- discount for a minority (non-control) stake."""
    discount = 1 - status_quo_value / control_value if control_value else 0.0
    return {"control_premium": control_value / status_quo_value - 1,
            "minority_discount": discount}


def illiquidity_discount(revenue, cash_as_pct_assets, profitable, public=False):
    """liqdisc.xls -- illiquidity discount as a function of size and health."""
    base = 0.25  # restricted-stock starting point
    if revenue > 1e9:
        base -= 0.08
    elif revenue > 1e8:
        base -= 0.04
    if profitable:
        base -= 0.03
    base -= min(cash_as_pct_assets, 0.2) * 0.2
    if public:
        base *= 0.5
    return {"illiquidity_discount": max(0.0, base)}


def revenue_growth(market_size, current_share, target_share, years):
    """revgrowth.xls -- compounded revenue growth implied by share/size targets."""
    start_rev = market_size * current_share
    end_rev = market_size * target_share
    cagr = (end_rev / start_rev) ** (1 / years) - 1 if start_rev else float("nan")
    return {"start_revenue": start_rev, "target_revenue": end_rev,
            "implied_cagr": cagr}


def complexity_score(num_segments, num_subsidiaries, off_balance_items,
                     one_time_items, holdings_in_other_firms):
    """complscore.xls -- a simple firm-complexity score (higher = more complex)."""
    score = (num_segments * 1.0 + num_subsidiaries * 0.5 + off_balance_items * 2.0
             + one_time_items * 1.5 + holdings_in_other_firms * 1.5)
    band = "Low" if score < 10 else "Moderate" if score < 25 else "High"
    return {"complexity_score": score, "complexity_band": band}


def brand_value(firm_revenue, firm_margin, generic_margin, ev_to_sales, tax_rate):
    """brandnamevalue.xls -- brand value from the margin premium it commands."""
    excess_margin = firm_margin - generic_margin
    brand_earnings = firm_revenue * excess_margin * (1 - tax_rate)
    return {"excess_after_tax_earnings": brand_earnings,
            "brand_value": brand_earnings * ev_to_sales / firm_margin
            if firm_margin else float("nan")}


def employee_options(spot, strike, rate, sigma, maturity, dividend_yield,
                     shares_outstanding, options_outstanding):
    """employeeoption.xls -- value outstanding employee options for a bridge."""
    from .option_pricing import warrant_value
    w = warrant_value(spot, strike, rate, sigma, maturity, dividend_yield,
                      shares_outstanding, options_outstanding)
    total = w["warrant_value"] * options_outstanding
    return {"value_per_option": w["warrant_value"], "total_option_value": total}
