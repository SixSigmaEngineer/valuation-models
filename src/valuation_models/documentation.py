"""Documentation entries (the page's readme and spreadsheet guide).

The Six Sigma Engineer -- Valuation Models
These mirror non-model items on the source page and return descriptive text.
"""
from __future__ import annotations


def inputs_readme():
    """readme1s.xls -- overview of the valuation-input models in this toolkit."""
    return {
        "section": "Valuation Inputs",
        "covers": "Cost of capital, implied ROC/ROE, capex, lease & R&D "
                  "capitalization, and the implied equity risk premium.",
        "note": "Reimplemented as Python functions in the cost_of_capital and "
                "accounting_adjustments modules.",
    }


def spreadsheet_guide():
    """SpreadsheetGuide.xls -- pointers on building and auditing valuation models."""
    return {
        "topic": "Spreadsheet building & auditing",
        "tips": "Separate inputs from calculations; label units; sanity-check "
                "terminal value vs. explicit-period value; stress-test growth "
                "and discount-rate assumptions.",
    }
