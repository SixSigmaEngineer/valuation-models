# Valuation Models

**73 corporate-finance and valuation models, reimplemented from scratch in Python — with a branded Excel workbook for every one.**

> By **Kyle Kramer — The Six Sigma Engineer** ([thesixsigmaengineer.wordpress.com](https://thesixsigmaengineer.wordpress.com/) · [kylekramer.ai](https://kylekramer.ai))

This toolkit recreates the full set of valuation models from the standard corporate-finance curriculum — capital budgeting, cost of capital, the complete family of DCF models (DDM / FCFE / FCFF in stable, two-stage and three-stage forms), relative valuation, option pricing, and real options. Every model is an **original, dependency-light implementation** built from first principles, wired to a central registry that also generates a matching Excel workbook and a full test suite.

### Why this exists
Most finance models live in opaque spreadsheets. This project rebuilds them as clean, tested, readable Python so the logic is transparent, version-controlled, and reusable — then regenerates branded Excel versions for anyone who still wants to work in a grid.

### Highlights

- **73 models** across 18 categories, one registry as the single source of truth
- **Pure-Python core** (the library itself needs no third-party packages)
- **Branded Excel workbooks** auto-generated for all 73 models, with live formulas on the formula-friendly ones
- **84 automated checks** covering every model plus targeted correctness tests

## Quick start

```bash
python run_all.py                 # run all 73 models with example inputs
python tools/build_excel.py       # regenerate the Excel workbooks (needs openpyxl)
pytest tests/ -q                  # run the test suite
```

```python
import valuation_models as sv

print(sv.run("fcff2st.xls"))      # two-stage FCFF firm & equity value

from valuation_models import option_pricing as op
print(op.black_scholes_long_term(spot=50, strike=52, rate=0.04,
                                 sigma=0.35, maturity=5, dividend_yield=0.02))
```

## Repository layout

```
src/valuation_models/   # the library (themed modules + registry)
excel/                    # 73 branded .xlsx workbooks, one per model
tools/build_excel.py      # regenerates the workbooks from the registry
tests/                    # pytest suite over the whole registry
run_all.py                # run every model and print results
```

## The 73 models

Each model lists the original spreadsheet it recreates, the Python entry point, and what it does.

### Corporate Finance

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `capbudg.xls` | Capital Budgeting | `corporate_finance.capital_budgeting` | Project NPV, IRR, discounted payback, profitability index. |
| `risk.xls` | Estimate a Beta | `corporate_finance.estimate_beta` | Regress stock on market for beta, Jensen's alpha, R-squared. |
| `riskchecker.xls` | Regression Analyzer | `corporate_finance.regression_checker` | Check regression outputs: beta range, expected return, alpha. |
| `levbeta.xls` | Lever / Unlever Beta | `corporate_finance.lever_beta` | Relever an asset beta at a target debt/equity ratio. |
| `ratings.xls` | Synthetic Rating & Cost of Debt | `cost_of_capital.synthetic_rating` | Interest-coverage based synthetic rating and pre-tax cost of debt. |
| `apv.xls` | Adjusted Present Value | `capital_structure.apv` | Optimal structure via unlevered value + tax shield - distress cost. |
| `capstru.xlsx` | Optimal Capital Structure | `capital_structure.optimal_capital_structure` | Debt ratio that minimizes WACC (cost-of-capital approach). |
| `returncalculator.xls` | Accounting Returns (ROE, ROIC) | `corporate_finance.accounting_returns` | Return on invested capital and return on equity. |
| `macrodur.xls` | Design Debt (Duration) | `capital_structure.debt_design_duration` | Asset duration for matching debt to macro sensitivity. |
| `dividends.xls` | Potential vs Actual Dividends | `dividends_buybacks.potential_dividends` | FCFE (potential dividends) vs what the firm actually paid. |
| `buybacks.xls` | Buyback Effect on EPS | `dividends_buybacks.buyback_effect` | Accretion/dilution of a buyback on EPS and value. |

### Valuation Inputs

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `readme1s.xls` | Inputs Readme | `documentation.inputs_readme` | Overview of the valuation-input models (documentation). |
| `ImpliedROCROE.xls` | Implied ROC / ROE | `cost_of_capital.implied_roc_roe` | Return on capital implied by growth and reinvestment. |
| `wacccalc.xls` | Cost of Capital (WACC) | `cost_of_capital.wacc` | Weighted average cost of capital. |
| `cpxest.xls` | Net Capital Expenditures | `accounting_adjustments.net_capex_stable_growth` | Reinvestment needed to sustain stable growth. |
| `R&DConv.xls` | Capitalize R&D | `accounting_adjustments.capitalize_rd` | Convert R&D into a research asset and restate income. |
| `implprem.xls` | Implied Equity Risk Premium | `cost_of_capital.implied_premium` | Solve for the ERP that prices the index. |
| `oplease.xls` | Capitalize Operating Leases | `accounting_adjustments.capitalize_operating_leases` | Convert lease commitments to a debt equivalent. |

### Model Reconciliation

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `fcfevsddm.xls` | FCFE vs DDM | `reconciliations.fcfe_vs_ddm` | Reconcile FCFE value vs dividend discount value. |
| `fcffvsfcfe.xls` | FCFF vs FCFE | `reconciliations.fcff_vs_fcfe` | Equity value via FCFF (minus debt) vs direct FCFE. |
| `fcffeva.xls` | DCF vs EVA | `reconciliations.dcf_vs_eva` | Show DCF firm value equals capital + PV(EVA). |
| `GrossvsNet.xls` | Gross vs Net Debt | `reconciliations.gross_vs_net_debt` | Reconcile gross-debt and net-debt valuation approaches. |

### All-in-one Models

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `model.xls` | Right Model Selector | `fcff.model_selector` | Recommend which DCF model fits the firm. |
| `higrowth.xls` | High-Growth Valuation | `fcff.high_growth_value` | Value tough-to-value, high-growth, negative-earnings firms. |
| `divginzu.xls` | General DDM | `ddm.ddm_general` | Complete dividend discount model (stable/2/3-stage). |
| `fcfeginzu.xls` | General FCFE | `fcfe.fcfe_general` | Complete FCFE valuation model. |
| `growthbreakdown.xls` | Growth Breakdown | `fcff.growth_breakdown` | Isolate the premium attributable to growth. |
| `fcffsimpleginzu.xlsx` | Simple FCFF Ginzu | `fcff.fcff_simple_ginzu` | Compact all-in-one FCFF model with defaults. |
| `fcffsimpleginzuCorona.xlsx` | Simple FCFF (Crisis) | `fcff.fcff_simple_ginzu_corona` | Simple FCFF model with a near-term crisis shock. |
| `fcffginzu.xlsx` | Comprehensive FCFF Ginzu | `fcff.fcff_ginzu` | Full FCFF valuation with cash/debt/options bridge. |
| `fcffginzulambda.xls` | FCFF with Lambda | `fcff.fcff_ginzu_lambda` | FCFF model with company-specific country-risk exposure. |

### Focused Valuation

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `ddmst.xls` | DDM - Stable | `ddm.ddm_stable` | Stable-growth dividend discount model. |
| `ddm2st.xls` | DDM - Two Stage | `ddm.ddm_two_stage` | Two-stage dividend discount model. |
| `ddm3st.xls` | DDM - Three Stage | `ddm.ddm_three_stage` | Three-stage dividend discount model. |
| `fcfest.xls` | FCFE - Stable | `fcfe.fcfe_stable` | Stable-growth FCFE model. |
| `fcfe2st.xls` | FCFE - Two Stage | `fcfe.fcfe_two_stage` | Two-stage FCFE model. |
| `fcfe3st.xls` | FCFE - Three Stage | `fcfe.fcfe_three_stage` | Three-stage FCFE model. |
| `fcffst.xls` | FCFF - Stable | `fcff.fcff_stable` | Stable-growth FCFF model. |
| `fcff2st.xls` | FCFF - Two Stage | `fcff.fcff_two_stage` | Two-stage FCFF model. |
| `fcff3st.xls` | FCFF - Three Stage | `fcff.fcff_three_stage` | Three-stage FCFF model. |
| `evavaln.xls` | EVA Valuation | `value_enhancement.eva_three_stage` | Three-stage FCFF presented in EVA terms. |
| `fcffgen.xls` | Generalized FCFF | `fcff.fcff_general` | FCFF with operating margins changing each year. |

### Financial Service Firms

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `eqexret.xls` | Excess Equity Return | `special_situations.excess_equity_return` | Value a bank via excess returns to equity over book. |

### Troubled Firms

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `normearn.xls` | Normalize Earnings | `special_situations.normalized_earnings` | Normalize earnings for a troubled/cyclical firm. |
| `distress.xls` | Probability of Distress | `special_situations.distress_probability` | Back out default probability from a bond price. |
| `fcffneg.xls` | FCFF - Negative Earnings | `fcff.fcff_negative_earnings` | Value a negative-earnings firm as a going concern. |

### Private Firms

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `pvtdiscrate.xls` | Private Firm Discount Rate | `special_situations.private_discount_rate` | Total-beta cost of equity for an undiversified owner. |
| `minoritydiscount.xls` | Minority Discount | `special_situations.minority_discount` | Discount for a minority (non-control) stake. |
| `liqdisc.xls` | Illiquidity Discount | `special_situations.illiquidity_discount` | Illiquidity discount by size and financial health. |

### High Growth Firms

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `revgrowth.xls` | Revenue Growth Estimator | `special_situations.revenue_growth` | Compounded revenue growth from share/size targets. |

### Multiples

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `eqmult.xls` | Equity Multiples | `multiples.equity_multiples` | Justified P/E and P/BV from 2-stage DDM fundamentals. |
| `firmmult.xls` | Firm-Value Multiples | `multiples.firm_multiples` | Justified EV/EBIT from 2-stage FCFF fundamentals. |

### Acquisitions

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `lboval.xls` | LBO Valuation | `acquisitions.lbo_value` | Equity and firm value in a leveraged buyout. |
| `synergyvaluation.xls` | Synergy Valuation | `acquisitions.synergy_value` | Value operating and growth synergies in a merger. |
| `controlvalue.xls` | Value of Control | `acquisitions.control_value` | Value of control as expected uplift from better management. |

### Loose Ends

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `brandnamevalue.xls` | Brand Name Value | `special_situations.brand_value` | Brand value from the margin premium it commands. |
| `complscore.xls` | Complexity Score | `special_situations.complexity_score` | Score a company's complexity. |
| `employeeoption.xls` | Employee Options | `special_situations.employee_options` | Value outstanding employee options for a bridge. |

### Other Assets

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `reval.xls` | Real Estate Valuation | `real_estate.income_property_value` | Value an income-generating property and its equity. |

### Value Enhancement

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `valenh.xls` | Value Enhancement | `value_enhancement.value_enhancement` | Quick estimate of value created by a restructuring. |
| `cfroi.xls` | CFROI | `value_enhancement.cfroi` | Cash Flow Return on Investment (IRR on existing assets). |

### Option Pricing

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `bstobin.xls` | Black-Scholes to Binomial | `option_pricing.bs_to_binomial` | Convert a Black-Scholes sigma to binomial up/down moves. |
| `optst.xls` | Short-Term Option | `option_pricing.black_scholes_short_term` | Dividend-adjusted Black-Scholes for short-term options. |
| `optlt.xls` | Long-Term Option | `option_pricing.black_scholes_long_term` | Long-term option using a continuous dividend yield. |
| `warrant.xls` | Warrant Valuation | `option_pricing.warrant_value` | Dilution-adjusted option value for warrants. |

### Real Options (Corp Fin)

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `expand.xls` | Option to Expand | `real_options.option_to_expand` | Value the option to expand into a larger project. |
| `delay.xls` | Option to Delay | `real_options.option_to_delay` | Value the option to delay an investment. |
| `flexval.xls` | Value of Flexibility | `real_options.financial_flexibility` | Value of maintaining excess debt capacity as an option. |
| `abandon.xls` | Option to Abandon | `real_options.option_to_abandon` | Value the option to abandon a project (put at salvage). |

### Real Options (Valuation)

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `equity.xls` | Equity as an Option | `real_options.equity_as_option` | Value equity in a levered firm as a call on firm value. |
| `natres.xls` | Natural Resource Option | `real_options.natural_resource_option` | Value an undeveloped natural-resource reserve as an option. |
| `project.xls` | Patent / Product Option | `real_options.patent_option` | Value a product patent as an option to develop. |

### Guide

| Recreates | Model | Python call | Description |
| --- | --- | --- | --- |
| `SpreadsheetGuide.xls` | Spreadsheet Guide | `documentation.spreadsheet_guide` | Tips on building and auditing valuation models (documentation). |

## Provenance & disclaimer

These are **original implementations** written by Kyle Kramer. They reproduce the *functionality* of well-known valuation models (the underlying finance — NPV, the Gordon growth model, multi-stage DCF, Black-Scholes — is standard and public). No third-party spreadsheet files, formulas, or layouts were copied. The example inputs are synthetic. This toolkit is independent and is not affiliated with or endorsed by any university or author.

## License

MIT — see [LICENSE](LICENSE). © 2026 Kyle Kramer (The Six Sigma Engineer).