"""Test suite for the Six Sigma Engineer Valuation Models.

Runs every registered model with its example inputs and checks the outputs are
well-formed and finite, plus a set of targeted correctness assertions.
"""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import valuation_models as sv
from valuation_models import _core


@pytest.mark.parametrize("entry", sv.REGISTRY, ids=[e["sheet"] for e in sv.REGISTRY])
def test_model_runs(entry):
    out = entry["func"](**entry["kwargs"])
    assert isinstance(out, dict) and out, f"{entry['sheet']} returned no dict"
    for k, v in out.items():
        if isinstance(v, float):
            assert math.isfinite(v), f"{entry['sheet']}:{k} not finite"


def test_registry_complete():
    assert len(sv.REGISTRY) == 73
    assert len({e["sheet"] for e in sv.REGISTRY}) == 73  # all unique


def test_npv_irr():
    assert abs(_core.npv(0.0, [-100, 50, 60]) - 10) < 1e-9
    assert abs(_core.irr([-100, 60, 60]) - 0.1306623) < 1e-4


def test_gordon_growth():
    # value = D1 / (r - g)
    assert abs(_core.gordon_growth(10, 0.1, 0.05) - 200) < 1e-9


def test_black_scholes_atm():
    bs = _core.black_scholes(100, 100, 0.05, 0.2, 1.0)
    assert 10.0 < bs["value"] < 11.0  # known ~10.45


def test_capbudg_accepts():
    out = sv.run("capbudg.xls")
    assert out["NPV"] > 0 and out["accept"] is True


def test_ddm_stable_matches_core():
    out = sv.run("ddmst.xls")
    expected = _core.gordon_growth(2.0 * 1.04, 0.09, 0.04)
    assert abs(out["value_per_share"] - expected) < 1e-9


def test_lever_beta_increases_with_leverage():
    from valuation_models import corporate_finance as cf
    b0 = cf.lever_beta(0.9, 0.25, 0.0)["levered_beta"]
    b1 = cf.lever_beta(0.9, 0.25, 1.0)["levered_beta"]
    assert b1 > b0


def test_synthetic_rating_grades():
    from valuation_models import cost_of_capital as cc
    safe = cc.synthetic_rating(1000, 50, 0.04)["synthetic_rating"]
    risky = cc.synthetic_rating(100, 90, 0.04)["synthetic_rating"]
    assert safe == "AAA" and risky != "AAA"


def test_lbo_returns_positive():
    out = sv.run("lboval.xls")
    assert out["MOIC"] > 1 and out["IRR"] > 0
