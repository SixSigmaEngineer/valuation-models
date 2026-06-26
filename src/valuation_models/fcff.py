"""Free Cash Flow to Firm models and the all-in-one ('ginzu') valuations.

The Six Sigma Engineer -- Valuation Models
"""
from __future__ import annotations
from ._core import gordon_growth
from ._dcf import two_stage_value, three_stage_value


def fcff_from_fundamentals(ebit, tax_rate, depreciation, capex, change_wc):
    """FCFF = EBIT(1-t) + D&A - capex - change in working capital."""
    return ebit * (1 - tax_rate) + depreciation - capex - change_wc


def fcff_stable(fcff0, wacc, growth):
    """fcffst.xls -- stable-growth firm value; subtract net debt for equity."""
    return {"firm_value": gordon_growth(fcff0 * (1 + growth), wacc, growth)}


def fcff_two_stage(fcff0, g_high, years_high, wacc_high, g_stable, wacc_stable,
                   net_debt=0.0):
    """fcff2st.xls -- two-stage FCFF; returns firm and equity value."""
    r = two_stage_value(fcff0, g_high, years_high, wacc_high, g_stable, wacc_stable)
    r["firm_value"] = r["value"]
    r["equity_value"] = r["value"] - net_debt
    return r


def fcff_three_stage(fcff0, g_high, years_high, wacc_high, years_transition,
                     g_stable, wacc_stable, net_debt=0.0):
    """fcff3st.xls -- three-stage FCFF."""
    r = three_stage_value(fcff0, g_high, years_high, wacc_high, years_transition,
                          g_stable, wacc_stable)
    r["firm_value"] = r["value"]
    r["equity_value"] = r["value"] - net_debt
    return r


def _revenue_driven_fcff(revenue0, rev_growths, start_margin, target_margin,
                         tax_rate, sales_to_capital, wacc, stable_growth,
                         stable_wacc, net_debt=0.0):
    """Core engine for the revenue-driven ginzu models with converging margins.

    Margins glide linearly from start_margin to target_margin across the
    explicit window; reinvestment is tied to revenue change via a sales-to-
    capital ratio. The terminal value assumes ROC equals the stable WACC.
    """
    n = len(rev_growths)
    pv, rev = 0.0, revenue0
    for t in range(1, n + 1):
        prev_rev = rev
        rev = rev * (1 + rev_growths[t - 1])
        margin = start_margin + (target_margin - start_margin) * t / n
        nopat = rev * margin * (1 - tax_rate)
        reinvestment = (rev - prev_rev) / sales_to_capital
        fcff = nopat - reinvestment
        pv += fcff / (1 + wacc) ** t

    terminal_nopat = rev * target_margin * (1 - tax_rate)
    reinvest_rate = stable_growth / stable_wacc  # implies ROC == stable WACC
    terminal_fcff_next = terminal_nopat * (1 + stable_growth) * (1 - reinvest_rate)
    terminal = terminal_fcff_next / (stable_wacc - stable_growth)
    pv_terminal = terminal / (1 + wacc) ** n
    firm = pv + pv_terminal
    return {"pv_explicit": pv, "terminal_value": terminal, "pv_terminal": pv_terminal,
            "firm_value": firm, "equity_value": firm - net_debt}


def fcff_general(revenue0, rev_growths, start_margin, target_margin, tax_rate,
                 sales_to_capital, wacc, stable_growth, stable_wacc, net_debt=0.0):
    """fcffgen.xls -- generalized FCFF with margins changing each year."""
    return _revenue_driven_fcff(revenue0, rev_growths, start_margin, target_margin,
                                tax_rate, sales_to_capital, wacc, stable_growth,
                                stable_wacc, net_debt)


def fcff_simple_ginzu(revenue0, rev_growth, years, operating_margin, tax_rate,
                      sales_to_capital, wacc, stable_growth, stable_wacc,
                      net_debt=0.0, shares=1.0):
    """fcffsimpleginzu.xlsx -- compact all-in-one FCFF model with defaults."""
    growths = [rev_growth] * years
    r = _revenue_driven_fcff(revenue0, growths, operating_margin, operating_margin,
                             tax_rate, sales_to_capital, wacc, stable_growth,
                             stable_wacc, net_debt)
    r["value_per_share"] = r["equity_value"] / shares
    return r


def fcff_simple_ginzu_corona(revenue0, rev_growth, years, operating_margin,
                             tax_rate, sales_to_capital, wacc, stable_growth,
                             stable_wacc, covid_revenue_hit, covid_margin_hit,
                             net_debt=0.0, shares=1.0):
    """fcffsimpleginzuCorona.xlsx -- simple FCFF with a near-term crisis shock."""
    r0 = revenue0 * (1 - covid_revenue_hit)
    margin = operating_margin - covid_margin_hit
    return fcff_simple_ginzu(r0, rev_growth, years, margin, tax_rate,
                             sales_to_capital, wacc, stable_growth, stable_wacc,
                             net_debt, shares)


def fcff_ginzu(revenue0, rev_growths, start_margin, target_margin, tax_rate,
               sales_to_capital, wacc, stable_growth, stable_wacc,
               cash=0.0, debt=0.0, minority=0.0, options_value=0.0, shares=1.0):
    """fcffginzu.xlsx -- comprehensive FCFF valuation (cash, debt, options bridge)."""
    core = _revenue_driven_fcff(revenue0, rev_growths, start_margin, target_margin,
                                tax_rate, sales_to_capital, wacc, stable_growth,
                                stable_wacc, net_debt=0.0)
    equity = core["firm_value"] + cash - debt - minority
    equity_common = equity - options_value
    return {**core, "cash": cash, "debt": debt, "equity_value": equity,
            "value_per_share": equity_common / shares}


def fcff_ginzu_lambda(revenue0, rev_growths, target_margin, tax_rate,
                      sales_to_capital, base_wacc, lambda_exposure,
                      country_risk_premium, stable_growth, stable_wacc, net_debt=0.0):
    """fcffginzulambda.xls -- FCFF with company-specific country-risk (lambda)."""
    wacc = base_wacc + lambda_exposure * country_risk_premium
    return _revenue_driven_fcff(revenue0, rev_growths, target_margin, target_margin,
                                tax_rate, sales_to_capital, wacc, stable_growth,
                                stable_wacc, net_debt)


def fcff_negative_earnings(revenue0, rev_growths, target_margin, tax_rate,
                           sales_to_capital, wacc, stable_growth, stable_wacc,
                           net_debt=0.0):
    """fcffneg.xls -- value a currently-unprofitable firm as a going concern."""
    return _revenue_driven_fcff(revenue0, rev_growths, -abs(target_margin) * 0.5,
                                target_margin, tax_rate, sales_to_capital, wacc,
                                stable_growth, stable_wacc, net_debt)


def model_selector(pays_dividends, stable_leverage, high_growth, negative_earnings):
    """model.xls -- recommend which DCF model fits the firm."""
    if negative_earnings or high_growth:
        rec = "FCFF general / high-growth model"
    elif pays_dividends and not stable_leverage:
        rec = "Dividend Discount Model"
    elif stable_leverage:
        rec = "FCFE model"
    else:
        rec = "FCFF model"
    return {"recommended_model": rec}


def high_growth_value(revenue0, rev_growths, target_margin, tax_rate,
                      sales_to_capital, wacc, stable_growth, stable_wacc,
                      net_debt=0.0):
    """higrowth.xls -- generic high-growth, negative-earnings valuation."""
    return _revenue_driven_fcff(revenue0, rev_growths, 0.0, target_margin, tax_rate,
                                sales_to_capital, wacc, stable_growth, stable_wacc,
                                net_debt)


def growth_breakdown(value_with_growth, value_no_growth):
    """growthbreakdown.xls -- isolate the premium attributable to growth."""
    premium = value_with_growth - value_no_growth
    return {"value_of_assets_in_place": value_no_growth,
            "value_of_growth": premium,
            "growth_pct_of_value": premium / value_with_growth if value_with_growth else 0.0}
