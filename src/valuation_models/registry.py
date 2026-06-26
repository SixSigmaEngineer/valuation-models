"""Central model registry -- the single source of truth.

The Six Sigma Engineer -- Valuation Models
Each entry maps an original spreadsheet to its Python reimplementation, an
example input set, a category, and a one-line description. The registry drives
the Excel generator, the test suite, and the README mapping table.
"""
from __future__ import annotations

from . import (corporate_finance as cf, cost_of_capital as cc,
               capital_structure as cs, accounting_adjustments as aa,
               dividends_buybacks as db, ddm, fcfe, fcff, reconciliations as rec,
               multiples as mul, special_situations as ss, acquisitions as acq,
               real_estate as re_, value_enhancement as ve, option_pricing as op,
               real_options as ro, documentation as doc)

# Reusable sample data
_stock = [0.04, -0.02, 0.06, 0.01, -0.03, 0.05, 0.02, -0.01, 0.03, 0.04, -0.02, 0.05]
_mkt = [0.03, -0.01, 0.05, 0.005, -0.02, 0.04, 0.015, -0.005, 0.025, 0.03, -0.015, 0.04]


def E(sheet, title, category, func, kwargs, desc):
    return {"sheet": sheet, "title": title, "category": category,
            "func": func, "kwargs": kwargs, "desc": desc}


REGISTRY = [
    # ---- Corporate Finance ----
    E("capbudg.xls", "Capital Budgeting", "Corporate Finance",
      cf.capital_budgeting, {"cashflows": [-1000, 300, 400, 400, 300], "hurdle_rate": 0.10},
      "Project NPV, IRR, discounted payback, profitability index."),
    E("risk.xls", "Estimate a Beta", "Corporate Finance",
      cf.estimate_beta, {"stock_returns": _stock, "market_returns": _mkt},
      "Regress stock on market for beta, Jensen's alpha, R-squared."),
    E("riskchecker.xls", "Regression Analyzer", "Corporate Finance",
      cf.regression_checker, {"alpha": 0.002, "beta": 1.1, "se_beta": 0.15, "riskfree": 0.04, "erp": 0.05},
      "Check regression outputs: beta range, expected return, alpha."),
    E("levbeta.xls", "Lever / Unlever Beta", "Corporate Finance",
      cf.lever_beta, {"unlevered_beta": 0.9, "tax_rate": 0.25, "debt_equity": 0.4},
      "Relever an asset beta at a target debt/equity ratio."),
    E("ratings.xls", "Synthetic Rating & Cost of Debt", "Corporate Finance",
      cc.synthetic_rating, {"ebit": 500, "interest_expense": 80, "riskfree": 0.04},
      "Interest-coverage based synthetic rating and pre-tax cost of debt."),
    E("apv.xls", "Adjusted Present Value", "Corporate Finance",
      cs.apv, {"unlevered_value": 1000, "debt": 300, "tax_rate": 0.25, "pretax_cost_of_debt": 0.06, "prob_default": 0.05, "bankruptcy_cost_pct": 0.30},
      "Optimal structure via unlevered value + tax shield - distress cost."),
    E("capstru.xlsx", "Optimal Capital Structure", "Corporate Finance",
      cs.optimal_capital_structure, {"ebit": 500, "riskfree": 0.04, "erp": 0.05, "unlevered_beta": 0.9, "firm_value": 2000, "tax_rate": 0.25},
      "Debt ratio that minimizes WACC (cost-of-capital approach)."),
    E("returncalculator.xls", "Accounting Returns (ROE, ROIC)", "Corporate Finance",
      cf.accounting_returns, {"ebit": 400, "tax_rate": 0.25, "invested_capital": 2000, "net_income": 250, "equity": 1500},
      "Return on invested capital and return on equity."),
    E("macrodur.xls", "Design Debt (Duration)", "Corporate Finance",
      cs.debt_design_duration, {"annual_cashflows": [120, 130, 140, 150, 160], "discount_rate": 0.08},
      "Asset duration for matching debt to macro sensitivity."),
    E("dividends.xls", "Potential vs Actual Dividends", "Corporate Finance",
      db.potential_dividends, {"net_income": 500, "depreciation": 120, "capex": 200, "change_wc": 40, "net_debt_issued": 50, "dividends_paid": 150},
      "FCFE (potential dividends) vs what the firm actually paid."),
    E("buybacks.xls", "Buyback Effect on EPS", "Corporate Finance",
      db.buyback_effect, {"net_income": 1000, "shares": 500, "price": 40, "cash_used": 2000, "interest_rate_on_cash": 0.03, "tax_rate": 0.25},
      "Accretion/dilution of a buyback on EPS and value."),

    # ---- Valuation Inputs ----
    E("readme1s.xls", "Inputs Readme", "Valuation Inputs",
      doc.inputs_readme, {},
      "Overview of the valuation-input models (documentation)."),
    E("ImpliedROCROE.xls", "Implied ROC / ROE", "Valuation Inputs",
      cc.implied_roc_roe, {"growth_rate": 0.03, "reinvestment_rate": 0.40},
      "Return on capital implied by growth and reinvestment."),
    E("wacccalc.xls", "Cost of Capital (WACC)", "Valuation Inputs",
      cc.wacc, {"equity_value": 1600, "debt_value": 400, "cost_of_equity": 0.10, "pretax_cost_of_debt": 0.055, "tax_rate": 0.25},
      "Weighted average cost of capital."),
    E("cpxest.xls", "Net Capital Expenditures", "Valuation Inputs",
      aa.net_capex_stable_growth, {"ebit": 400, "tax_rate": 0.25, "growth": 0.03, "return_on_capital": 0.12},
      "Reinvestment needed to sustain stable growth."),
    E("R&DConv.xls", "Capitalize R&D", "Valuation Inputs",
      aa.capitalize_rd, {"rd_expenses": [100, 90, 80, 70, 60, 50], "amortizable_life": 5},
      "Convert R&D into a research asset and restate income."),
    E("implprem.xls", "Implied Equity Risk Premium", "Valuation Inputs",
      cc.implied_premium, {"index_level": 4000, "expected_cashflow": 160, "growth": 0.05, "riskfree": 0.04},
      "Solve for the ERP that prices the index."),
    E("oplease.xls", "Capitalize Operating Leases", "Valuation Inputs",
      aa.capitalize_operating_leases, {"commitments": [100, 90, 80, 70, 60], "pretax_cost_of_debt": 0.06},
      "Convert lease commitments to a debt equivalent."),

    # ---- Model Reconciliation ----
    E("fcfevsddm.xls", "FCFE vs DDM", "Model Reconciliation",
      rec.fcfe_vs_ddm, {"fcfe0": 6.0, "dividend0": 3.0, "cost_of_equity": 0.09, "growth": 0.03},
      "Reconcile FCFE value vs dividend discount value."),
    E("fcffvsfcfe.xls", "FCFF vs FCFE", "Model Reconciliation",
      rec.fcff_vs_fcfe, {"fcff0": 100, "wacc": 0.085, "net_debt": 300, "fcfe0": 60, "cost_of_equity": 0.10, "growth": 0.03},
      "Equity value via FCFF (minus debt) vs direct FCFE."),
    E("fcffeva.xls", "DCF vs EVA", "Model Reconciliation",
      rec.dcf_vs_eva, {"invested_capital": 1000, "nopat": 150, "wacc": 0.09, "growth": 0.03},
      "Show DCF firm value equals capital + PV(EVA)."),
    E("GrossvsNet.xls", "Gross vs Net Debt", "Model Reconciliation",
      rec.gross_vs_net_debt, {"firm_value": 2000, "cash": 150, "debt": 500, "cost_of_equity": 0.10, "after_tax_kd": 0.04, "equity_value": 1650},
      "Reconcile gross-debt and net-debt valuation approaches."),

    # ---- All-in-one Models ----
    E("model.xls", "Right Model Selector", "All-in-one Models",
      fcff.model_selector, {"pays_dividends": True, "stable_leverage": False, "high_growth": False, "negative_earnings": False},
      "Recommend which DCF model fits the firm."),
    E("higrowth.xls", "High-Growth Valuation", "All-in-one Models",
      fcff.high_growth_value, {"revenue0": 500, "rev_growths": [0.5, 0.4, 0.3, 0.2, 0.15], "target_margin": 0.12, "tax_rate": 0.25, "sales_to_capital": 1.5, "wacc": 0.10, "stable_growth": 0.03, "stable_wacc": 0.085},
      "Value tough-to-value, high-growth, negative-earnings firms."),
    E("divginzu.xls", "General DDM", "All-in-one Models",
      ddm.ddm_general, {"dividend0": 2.0, "g_high": 0.08, "years_high": 5, "ke_high": 0.10, "years_transition": 5, "g_stable": 0.03, "ke_stable": 0.09},
      "Complete dividend discount model (stable/2/3-stage)."),
    E("fcfeginzu.xls", "General FCFE", "All-in-one Models",
      fcfe.fcfe_general, {"fcfe0": 5.0, "g_high": 0.10, "years_high": 5, "ke_high": 0.11, "years_transition": 5, "g_stable": 0.03, "ke_stable": 0.09},
      "Complete FCFE valuation model."),
    E("growthbreakdown.xls", "Growth Breakdown", "All-in-one Models",
      fcff.growth_breakdown, {"value_with_growth": 1500, "value_no_growth": 1000},
      "Isolate the premium attributable to growth."),
    E("fcffsimpleginzu.xlsx", "Simple FCFF Ginzu", "All-in-one Models",
      fcff.fcff_simple_ginzu, {"revenue0": 1000, "rev_growth": 0.10, "years": 5, "operating_margin": 0.15, "tax_rate": 0.25, "sales_to_capital": 2.0, "wacc": 0.09, "stable_growth": 0.03, "stable_wacc": 0.08, "net_debt": 300, "shares": 100},
      "Compact all-in-one FCFF model with defaults."),
    E("fcffsimpleginzuCorona.xlsx", "Simple FCFF (Crisis)", "All-in-one Models",
      fcff.fcff_simple_ginzu_corona, {"revenue0": 1000, "rev_growth": 0.10, "years": 5, "operating_margin": 0.15, "tax_rate": 0.25, "sales_to_capital": 2.0, "wacc": 0.09, "stable_growth": 0.03, "stable_wacc": 0.08, "covid_revenue_hit": 0.20, "covid_margin_hit": 0.04, "net_debt": 300, "shares": 100},
      "Simple FCFF model with a near-term crisis shock."),
    E("fcffginzu.xlsx", "Comprehensive FCFF Ginzu", "All-in-one Models",
      fcff.fcff_ginzu, {"revenue0": 1000, "rev_growths": [0.12, 0.10, 0.08, 0.06, 0.04], "start_margin": 0.05, "target_margin": 0.15, "tax_rate": 0.25, "sales_to_capital": 2.5, "wacc": 0.09, "stable_growth": 0.03, "stable_wacc": 0.08, "cash": 100, "debt": 300, "shares": 100},
      "Full FCFF valuation with cash/debt/options bridge."),
    E("fcffginzulambda.xls", "FCFF with Lambda", "All-in-one Models",
      fcff.fcff_ginzu_lambda, {"revenue0": 1000, "rev_growths": [0.10, 0.10, 0.08, 0.06, 0.04], "target_margin": 0.15, "tax_rate": 0.25, "sales_to_capital": 2.0, "base_wacc": 0.09, "lambda_exposure": 1.2, "country_risk_premium": 0.05, "stable_growth": 0.03, "stable_wacc": 0.085},
      "FCFF model with company-specific country-risk exposure."),

    # ---- Focused Valuation ----
    E("ddmst.xls", "DDM - Stable", "Focused Valuation",
      ddm.ddm_stable, {"dividend0": 2.0, "cost_of_equity": 0.09, "growth": 0.04},
      "Stable-growth dividend discount model."),
    E("ddm2st.xls", "DDM - Two Stage", "Focused Valuation",
      ddm.ddm_two_stage, {"dividend0": 2.0, "g_high": 0.10, "years_high": 5, "ke_high": 0.10, "g_stable": 0.04, "ke_stable": 0.09},
      "Two-stage dividend discount model."),
    E("ddm3st.xls", "DDM - Three Stage", "Focused Valuation",
      ddm.ddm_three_stage, {"dividend0": 2.0, "g_high": 0.10, "years_high": 5, "ke_high": 0.10, "years_transition": 5, "g_stable": 0.04, "ke_stable": 0.09},
      "Three-stage dividend discount model."),
    E("fcfest.xls", "FCFE - Stable", "Focused Valuation",
      fcfe.fcfe_stable, {"fcfe0": 5.0, "cost_of_equity": 0.09, "growth": 0.04},
      "Stable-growth FCFE model."),
    E("fcfe2st.xls", "FCFE - Two Stage", "Focused Valuation",
      fcfe.fcfe_two_stage, {"fcfe0": 5.0, "g_high": 0.12, "years_high": 5, "ke_high": 0.11, "g_stable": 0.04, "ke_stable": 0.09},
      "Two-stage FCFE model."),
    E("fcfe3st.xls", "FCFE - Three Stage", "Focused Valuation",
      fcfe.fcfe_three_stage, {"fcfe0": 5.0, "g_high": 0.12, "years_high": 5, "ke_high": 0.11, "years_transition": 5, "g_stable": 0.04, "ke_stable": 0.09},
      "Three-stage FCFE model."),
    E("fcffst.xls", "FCFF - Stable", "Focused Valuation",
      fcff.fcff_stable, {"fcff0": 100, "wacc": 0.085, "growth": 0.03},
      "Stable-growth FCFF model."),
    E("fcff2st.xls", "FCFF - Two Stage", "Focused Valuation",
      fcff.fcff_two_stage, {"fcff0": 100, "g_high": 0.08, "years_high": 5, "wacc_high": 0.09, "g_stable": 0.03, "wacc_stable": 0.08, "net_debt": 200},
      "Two-stage FCFF model."),
    E("fcff3st.xls", "FCFF - Three Stage", "Focused Valuation",
      fcff.fcff_three_stage, {"fcff0": 100, "g_high": 0.08, "years_high": 5, "wacc_high": 0.09, "years_transition": 5, "g_stable": 0.03, "wacc_stable": 0.08, "net_debt": 200},
      "Three-stage FCFF model."),
    E("evavaln.xls", "EVA Valuation", "Focused Valuation",
      ve.eva_three_stage, {"fcff0": 100, "g_high": 0.08, "years_high": 5, "wacc_high": 0.09, "years_transition": 5, "g_stable": 0.03, "wacc_stable": 0.08, "invested_capital": 1200, "nopat0": 120},
      "Three-stage FCFF presented in EVA terms."),
    E("fcffgen.xls", "Generalized FCFF", "Focused Valuation",
      fcff.fcff_general, {"revenue0": 1000, "rev_growths": [0.08, 0.07, 0.06, 0.05, 0.04], "start_margin": 0.10, "target_margin": 0.15, "tax_rate": 0.25, "sales_to_capital": 2.0, "wacc": 0.09, "stable_growth": 0.03, "stable_wacc": 0.08},
      "FCFF with operating margins changing each year."),

    # ---- Financial Service / Troubled / Private / High Growth ----
    E("eqexret.xls", "Excess Equity Return", "Financial Service Firms",
      ss.excess_equity_return, {"book_equity": 1000, "roe": 0.14, "cost_of_equity": 0.10, "g_high": 0.05, "years_high": 5, "g_stable": 0.03, "roe_stable": 0.11},
      "Value a bank via excess returns to equity over book."),
    E("normearn.xls", "Normalize Earnings", "Troubled Firms",
      ss.normalized_earnings, {"earnings_history": [120, -30, 80, 150, -10], "method": "average"},
      "Normalize earnings for a troubled/cyclical firm."),
    E("distress.xls", "Probability of Distress", "Troubled Firms",
      ss.distress_probability, {"bond_price": 85, "face_value": 100, "coupon": 8, "years": 5, "riskfree": 0.04},
      "Back out default probability from a bond price."),
    E("fcffneg.xls", "FCFF - Negative Earnings", "Troubled Firms",
      fcff.fcff_negative_earnings, {"revenue0": 500, "rev_growths": [0.4, 0.3, 0.25, 0.2, 0.15], "target_margin": 0.12, "tax_rate": 0.25, "sales_to_capital": 1.5, "wacc": 0.10, "stable_growth": 0.03, "stable_wacc": 0.085},
      "Value a negative-earnings firm as a going concern."),
    E("pvtdiscrate.xls", "Private Firm Discount Rate", "Private Firms",
      ss.private_discount_rate, {"riskfree": 0.04, "beta": 1.1, "erp": 0.05, "market_correlation": 0.5},
      "Total-beta cost of equity for an undiversified owner."),
    E("minoritydiscount.xls", "Minority Discount", "Private Firms",
      ss.minority_discount, {"control_value": 1400, "status_quo_value": 1000},
      "Discount for a minority (non-control) stake."),
    E("liqdisc.xls", "Illiquidity Discount", "Private Firms",
      ss.illiquidity_discount, {"revenue": 5e8, "cash_as_pct_assets": 0.10, "profitable": True, "public": False},
      "Illiquidity discount by size and financial health."),
    E("revgrowth.xls", "Revenue Growth Estimator", "High Growth Firms",
      ss.revenue_growth, {"market_size": 1e10, "current_share": 0.01, "target_share": 0.08, "years": 8},
      "Compounded revenue growth from share/size targets."),

    # ---- Multiples ----
    E("eqmult.xls", "Equity Multiples", "Multiples",
      mul.equity_multiples, {"payout_ratio": 0.4, "cost_of_equity": 0.09, "g_high": 0.10, "years_high": 5, "g_stable": 0.04, "roe_stable": 0.12},
      "Justified P/E and P/BV from 2-stage DDM fundamentals."),
    E("firmmult.xls", "Firm-Value Multiples", "Multiples",
      mul.firm_multiples, {"reinvestment_rate": 0.5, "wacc": 0.09, "g_high": 0.08, "years_high": 5, "g_stable": 0.03, "roc_stable": 0.12, "tax_rate": 0.25},
      "Justified EV/EBIT from 2-stage FCFF fundamentals."),

    # ---- Acquisitions / Loose Ends ----
    E("lboval.xls", "LBO Valuation", "Acquisitions",
      acq.lbo_value, {"ebitda": 50, "entry_multiple": 9, "exit_multiple": 10, "debt_multiple": 5, "ebitda_growth": 0.08, "interest_rate": 0.075, "fcf_conversion": 0.55, "tax_rate": 0.25, "hold_years": 5},
      "Equity and firm value in a leveraged buyout."),
    E("synergyvaluation.xls", "Synergy Valuation", "Acquisitions",
      acq.synergy_value, {"combined_growth": 0.05, "standalone_growth": 0.03, "combined_ebit": 200, "tax_rate": 0.25, "wacc": 0.09, "years_to_synergy": 2, "cost_savings": 20},
      "Value operating and growth synergies in a merger."),
    E("controlvalue.xls", "Value of Control", "Acquisitions",
      acq.control_value, {"status_quo_value": 1000, "optimal_value": 1400, "prob_of_change": 0.6},
      "Value of control as expected uplift from better management."),
    E("brandnamevalue.xls", "Brand Name Value", "Loose Ends",
      ss.brand_value, {"firm_revenue": 2000, "firm_margin": 0.18, "generic_margin": 0.12, "ev_to_sales": 2.5, "tax_rate": 0.25},
      "Brand value from the margin premium it commands."),
    E("complscore.xls", "Complexity Score", "Loose Ends",
      ss.complexity_score, {"num_segments": 5, "num_subsidiaries": 8, "off_balance_items": 3, "one_time_items": 4, "holdings_in_other_firms": 2},
      "Score a company's complexity."),
    E("employeeoption.xls", "Employee Options", "Loose Ends",
      ss.employee_options, {"spot": 50, "strike": 45, "rate": 0.04, "sigma": 0.4, "maturity": 5, "dividend_yield": 0.0, "shares_outstanding": 100, "options_outstanding": 10},
      "Value outstanding employee options for a bridge."),

    # ---- Other Assets / Value Enhancement ----
    E("reval.xls", "Real Estate Valuation", "Other Assets",
      re_.income_property_value, {"noi0": 100, "growth_explicit": 0.03, "years": 5, "discount_rate": 0.08, "terminal_cap_rate": 0.07, "debt": 400},
      "Value an income-generating property and its equity."),
    E("valenh.xls", "Value Enhancement", "Value Enhancement",
      ve.value_enhancement, {"base_fcff": 100, "wacc": 0.09, "growth": 0.03, "new_margin_uplift": 0.02, "base_revenue": 1500, "tax_rate": 0.25},
      "Quick estimate of value created by a restructuring."),
    E("cfroi.xls", "CFROI", "Value Enhancement",
      ve.cfroi, {"gross_cash_flow": 180, "gross_investment": 1000, "asset_life": 8, "salvage_value": 200},
      "Cash Flow Return on Investment (IRR on existing assets)."),

    # ---- Option Pricing ----
    E("bstobin.xls", "Black-Scholes to Binomial", "Option Pricing",
      op.bs_to_binomial, {"sigma": 0.3, "maturity": 1, "steps": 4},
      "Convert a Black-Scholes sigma to binomial up/down moves."),
    E("optst.xls", "Short-Term Option", "Option Pricing",
      op.black_scholes_short_term, {"spot": 50, "strike": 52, "rate": 0.04, "sigma": 0.3, "maturity": 0.5, "dividend_yield": 0.01},
      "Dividend-adjusted Black-Scholes for short-term options."),
    E("optlt.xls", "Long-Term Option", "Option Pricing",
      op.black_scholes_long_term, {"spot": 50, "strike": 52, "rate": 0.04, "sigma": 0.35, "maturity": 5, "dividend_yield": 0.02},
      "Long-term option using a continuous dividend yield."),
    E("warrant.xls", "Warrant Valuation", "Option Pricing",
      op.warrant_value, {"spot": 50, "strike": 52, "rate": 0.04, "sigma": 0.4, "maturity": 5, "dividend_yield": 0.0, "shares_outstanding": 100, "warrants_issued": 20},
      "Dilution-adjusted option value for warrants."),

    # ---- Real Options ----
    E("expand.xls", "Option to Expand", "Real Options (Corp Fin)",
      ro.option_to_expand, {"pv_expansion": 250, "expansion_cost": 300, "rate": 0.05, "sigma": 0.5, "years": 5},
      "Value the option to expand into a larger project."),
    E("delay.xls", "Option to Delay", "Real Options (Corp Fin)",
      ro.option_to_delay, {"pv_cashflows": 100, "investment": 90, "rate": 0.05, "sigma": 0.5, "years": 3},
      "Value the option to delay an investment."),
    E("flexval.xls", "Value of Flexibility", "Real Options (Corp Fin)",
      ro.financial_flexibility, {"annual_reinvestment_need": 100, "quality_of_projects_excess": 0.05, "rate": 0.05, "sigma": 0.3, "years": 5},
      "Value of maintaining excess debt capacity as an option."),
    E("abandon.xls", "Option to Abandon", "Real Options (Corp Fin)",
      ro.option_to_abandon, {"continuation_value": 100, "salvage_value": 80, "rate": 0.05, "sigma": 0.4, "years": 5},
      "Value the option to abandon a project (put at salvage)."),
    E("equity.xls", "Equity as an Option", "Real Options (Valuation)",
      ro.equity_as_option, {"firm_value": 100, "face_value_debt": 80, "rate": 0.05, "sigma": 0.4, "maturity": 5},
      "Value equity in a levered firm as a call on firm value."),
    E("natres.xls", "Natural Resource Option", "Real Options (Valuation)",
      ro.natural_resource_option, {"reserve_value": 1000, "development_cost": 900, "rate": 0.05, "sigma": 0.35, "years_to_expiry": 10, "net_production_yield": 0.04},
      "Value an undeveloped natural-resource reserve as an option."),
    E("project.xls", "Patent / Product Option", "Real Options (Valuation)",
      ro.patent_option, {"pv_cashflows": 250, "development_cost": 300, "rate": 0.05, "sigma": 0.5, "years_to_expiry": 8},
      "Value a product patent as an option to develop."),

    # ---- Guide ----
    E("SpreadsheetGuide.xls", "Spreadsheet Guide", "Guide",
      doc.spreadsheet_guide, {},
      "Tips on building and auditing valuation models (documentation)."),
]


def by_sheet(sheet):
    for e in REGISTRY:
        if e["sheet"] == sheet:
            return e
    raise KeyError(sheet)


def run(sheet):
    e = by_sheet(sheet)
    return e["func"](**e["kwargs"])
