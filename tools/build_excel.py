"""Generate one branded Excel workbook per model from the registry.

The Six Sigma Engineer -- Valuation Models
Each workbook has a branded header, an editable Inputs block, and an Outputs
block. For a curated set of formula-friendly models, the Outputs are LIVE Excel
formulas that reference the input cells; for the rest, Outputs are the values
computed by the Python model (clearly labeled).

Usage:  python tools/build_excel.py
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

import valuation_models as sv

NAVY = "1F3864"
BLUE = "2E5496"
LIGHT = "EAF0F8"
INPUT_FILL = "FFF6DA"
GREEN = "1E7A46"

H1 = Font(bold=True, size=14, color="FFFFFF")
H2 = Font(bold=True, size=10, color="FFFFFF")
HDR = Font(bold=True, color="FFFFFF")
LBL = Font(bold=True, color="333333")
NOTE = Font(italic=True, size=9, color="666666")
thin = Side(style="thin", color="CCCCCC")
BORD = Border(left=thin, right=thin, top=thin, bottom=thin)


def _is_scalar(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


# Live-formula templates: sheet -> function(ws, cells, out_row) that writes
# formula rows using the input cell references in `cells` (name -> "B7").
def _f_capbudg(ws, cells, r):
    # cashflows laid horizontally starting at the row noted in cells['_cashflows_range']
    rng = cells["_cashflows_range"]
    rate = cells["hurdle_rate"]
    ws.cell(r, 1, "NPV"); ws.cell(r, 2).value = f"={rng[0]}+NPV({rate},{rng[1]})"
    ws.cell(r + 1, 1, "IRR"); ws.cell(r + 1, 2).value = f"=IRR({rng[2]})"
    return 2


def _f_gordon(num_key, rate_key, g_key, label):
    def fn(ws, cells, r):
        n, rate, g = cells[num_key], cells[rate_key], cells[g_key]
        ws.cell(r, 1, label)
        ws.cell(r, 2).value = f"={n}*(1+{g})/({rate}-{g})"
        return 1
    return fn


def _f_wacc(ws, cells, r):
    e, d = cells["equity_value"], cells["debt_value"]
    ke, kd, t = cells["cost_of_equity"], cells["pretax_cost_of_debt"], cells["tax_rate"]
    ws.cell(r, 1, "WACC")
    ws.cell(r, 2).value = f"=({e}/({e}+{d}))*{ke}+({d}/({e}+{d}))*{kd}*(1-{t})"
    return 1


def _f_levbeta(ws, cells, r):
    b, t, de = cells["unlevered_beta"], cells["tax_rate"], cells["debt_equity"]
    ws.cell(r, 1, "Levered beta")
    ws.cell(r, 2).value = f"={b}*(1+(1-{t})*{de})"
    return 1


def _f_blackscholes(ws, cells, r):
    s, k, rt = cells["spot"], cells["strike"], cells["rate"]
    sig, mat, dy = cells["sigma"], cells["maturity"], cells["dividend_yield"]
    ws.cell(r, 1, "d1")
    ws.cell(r, 2).value = f"=(LN({s}/{k})+({rt}-{dy}+0.5*{sig}^2)*{mat})/({sig}*SQRT({mat}))"
    ws.cell(r + 1, 1, "d2"); ws.cell(r + 1, 2).value = f"=B{r}-{sig}*SQRT({mat})"
    ws.cell(r + 2, 1, "Call value")
    ws.cell(r + 2, 2).value = (
        f"={s}*EXP(-{dy}*{mat})*NORM.S.DIST(B{r},TRUE)"
        f"-{k}*EXP(-{rt}*{mat})*NORM.S.DIST(B{r+1},TRUE)"
    )
    return 3


def _f_bstobin(ws, cells, r):
    sig, mat = cells["sigma"], cells["maturity"]
    steps = cells["steps"]
    ws.cell(r, 1, "dt"); ws.cell(r, 2).value = f"={mat}/{steps}"
    ws.cell(r + 1, 1, "Up factor"); ws.cell(r + 1, 2).value = f"=EXP({sig}*SQRT(B{r}))"
    ws.cell(r + 2, 1, "Down factor"); ws.cell(r + 2, 2).value = f"=1/B{r+1}"
    return 3


FORMULAS = {
    "capbudg.xls": _f_capbudg,
    "ddmst.xls": _f_gordon("dividend0", "cost_of_equity", "growth", "Value/share"),
    "fcfest.xls": _f_gordon("fcfe0", "cost_of_equity", "growth", "Equity value"),
    "fcffst.xls": _f_gordon("fcff0", "wacc", "growth", "Firm value"),
    "wacccalc.xls": _f_wacc,
    "levbeta.xls": _f_levbeta,
    "optst.xls": _f_blackscholes,
    "optlt.xls": _f_blackscholes,
    "bstobin.xls": _f_bstobin,
}


def build_workbook(entry, out_dir):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Model"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 34
    for c in "BCDEFGHIJ":
        ws.column_dimensions[c].width = 13

    ws.merge_cells("A1:F1")
    ws["A1"] = "THE SIX SIGMA ENGINEER  |  Valuation Models"
    ws["A1"].font = H1
    ws["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A1"].alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 24

    ws.merge_cells("A2:F2")
    ws["A2"] = f"{entry['title']}   (recreates {entry['sheet']})"
    ws["A2"].font = H2
    ws["A2"].fill = PatternFill("solid", fgColor=BLUE)
    ws.merge_cells("A3:F3")
    ws["A3"] = entry["desc"]
    ws["A3"].font = NOTE

    r = 5
    cells = {}
    ws.cell(r, 1, "INPUTS").font = HDR
    ws.cell(r, 1).fill = PatternFill("solid", fgColor=BLUE)
    ws.cell(r, 2).fill = PatternFill("solid", fgColor=BLUE)
    r += 1
    for name, val in entry["kwargs"].items():
        ws.cell(r, 1, name).font = LBL
        if _is_scalar(val):
            cell = ws.cell(r, 2, val)
            cell.fill = PatternFill("solid", fgColor=INPUT_FILL)
            cell.border = BORD
            cells[name] = f"B{r}"
            r += 1
        elif isinstance(val, (list, tuple)):
            start_col = 2
            for j, item in enumerate(val):
                c = ws.cell(r, start_col + j, item)
                c.fill = PatternFill("solid", fgColor=INPUT_FILL)
                c.border = BORD
            first = f"{get_column_letter(start_col)}{r}"
            last = f"{get_column_letter(start_col + len(val) - 1)}{r}"
            full = f"{first}:{last}"
            cells["_cashflows_range"] = (first, f"{get_column_letter(start_col+1)}{r}:{last}", full)
            cells[name + "_range"] = full
            r += 1
        else:
            ws.cell(r, 2, str(val)).border = BORD
            r += 1

    r += 1
    has_formula = entry["sheet"] in FORMULAS
    header = "OUTPUTS (live Excel formulas)" if has_formula else "OUTPUTS (computed by the Python model)"
    ws.cell(r, 1, header).font = HDR
    ws.cell(r, 1).fill = PatternFill("solid", fgColor=GREEN)
    ws.cell(r, 2).fill = PatternFill("solid", fgColor=GREEN)
    r += 1

    if has_formula:
        FORMULAS[entry["sheet"]](ws, cells, r)
    # Always also show the model's computed outputs (full set) below.
    try:
        outputs = entry["func"](**entry["kwargs"])
    except Exception as ex:  # documentation entries etc.
        outputs = {"info": str(ex)}
    r2 = r + (6 if has_formula else 0)
    if has_formula:
        ws.cell(r2 - 1, 1, "Python model outputs (reference):").font = NOTE
    for k, v in outputs.items():
        ws.cell(r2, 1, k).font = LBL
        if isinstance(v, float):
            ws.cell(r2, 2, round(v, 4))
        elif isinstance(v, (list, dict)):
            ws.cell(r2, 2, str(v)[:200])
        else:
            ws.cell(r2, 2, v)
        ws.cell(r2, 1).border = BORD
        ws.cell(r2, 2).border = BORD
        r2 += 1

    ws.cell(r2 + 1, 1, "Edit yellow inputs; re-run tools/build_excel.py to refresh.").font = NOTE

    name = entry["sheet"].rsplit(".", 1)[0]
    wb.save(os.path.join(out_dir, f"{name}.xlsx"))


def main():
    out_dir = os.path.join(HERE, "..", "excel")
    os.makedirs(out_dir, exist_ok=True)
    for entry in sv.REGISTRY:
        build_workbook(entry, out_dir)
    print(f"Generated {len(sv.REGISTRY)} workbooks in {os.path.abspath(out_dir)}")


if __name__ == "__main__":
    main()
