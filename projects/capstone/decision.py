"""FIN 43900 capstone decision model. Student analyst: Oladapo Olaniyan."""

import argparse
import csv
import hashlib
import json
import math
import sys
from datetime import date
from pathlib import Path

PROJECTS = Path(__file__).resolve().parents[1]
PROJECT_1 = PROJECTS / "project-1/submission/repository-package"
VALUATION = PROJECT_1 / "outputs/final-working-run/results.json"
SOURCE_REGISTER = PROJECT_1 / "source-register-v3.csv"
sys.path.insert(0, str(PROJECTS / "project-2"))

from src.engine import build_covariance, optimize_constrained_mix
from src.mandate import (
    BASE_CORRELATION, MAX_SINGLE_ISSUER_WEIGHT, PORTFOLIO_SIZE, RESERVE_BUFFER_FLOOR,
    SLEEVES, TARGET_RETURN,
)

SCENARIO_VT_MOVES = {"low": -0.20, "base": 0.0, "high": 0.15}
ROUND_TRIP_COST_BPS = 25


def load_case(valuation=VALUATION, source_register=SOURCE_REGISTER):
    raw = valuation.read_bytes()
    result = json.loads(raw)
    with source_register.open(encoding="utf-8-sig", newline="") as ledger:
        price_rows = [row for row in csv.reader(ledger) if row[1:2] == ["market.price"]]
    if len(price_rows) != 1:
        raise ValueError("Expected exactly one reference-close record in the source register.")
    price_row = price_rows[0]
    price = float(result["bridge"]["price"])
    as_of = date.fromisoformat(result["as_of"])
    if not math.isfinite(price) or price <= 0 or price != float(price_row[2]):
        raise ValueError("Valuation price and reference close must match and be positive.")
    if as_of != date.fromisoformat(price_row[4]) or price_row[3] != "USD per share":
        raise ValueError("Valuation and USD reference close must share the same as-of date.")
    values = {
        name: float(result["scenarios"][name]["value_per_diluted_share"])
        for name in ("low", "base", "high")
    }
    if not all(math.isfinite(value) and value >= 0 for value in values.values()):
        raise ValueError("Scenario values must be finite, nonnegative USD per diluted share.")
    if not values["low"] <= values["base"] <= values["high"]:
        raise ValueError("Scenario values are out of order.")
    return {
        "as_of": as_of.isoformat(),
        "reference_close": price,
        "values": values,
        "valuation_status": result["status"],
        "valuation_sha256": hashlib.sha256(raw).hexdigest(),
        "price_source": price_row[7],
    }


def evaluate(case, weight=0.02):
    baseline = optimize_constrained_mix(SLEEVES, build_covariance(SLEEVES, BASE_CORRELATION))
    if baseline is None or not baseline["audit"]["overall_pass"]:
        raise ValueError("The existing mandate baseline failed.")
    weights = dict(zip((sleeve["ticker"] for sleeve in SLEEVES), baseline["weights"]))
    if not 0 <= weight <= weights["VT"]:
        raise ValueError("The scenario weight must fit within the VT funding sleeve.")
    shock = case["values"]["low"] / case["reference_close"] - 1
    # Hold VT and all other positions flat to isolate the incremental PEP shock.
    impact = weight * shock
    candidate = {**weights, "VT": weights["VT"] - weight, "PEP": weight}
    authorized = any(sleeve["ticker"] == "PEP" for sleeve in SLEEVES)
    cost_rate = ROUND_TRIP_COST_BPS / 10_000
    comparisons = {}
    for name, vt_move in SCENARIO_VT_MOVES.items():
        pep_move = case["values"][name] / case["reference_close"] - 1
        retain = weights["VT"] * vt_move
        fund = candidate["VT"] * vt_move + weight * (pep_move - cost_rate)
        comparisons[name] = {
            "vt_move": vt_move,
            "pep_move": pep_move,
            "retain_return": retain,
            "fund_return": fund,
            "incremental_dollars": (fund - retain) * PORTFOLIO_SIZE,
            "break_even_vt_move": pep_move - cost_rate,
            "preferred_in_scenario": (
                "Tie" if math.isclose(fund, retain, abs_tol=1e-12)
                else "Fund PEP" if fund > retain else "Retain VT"
            ),
        }
    # The DCF return is an instantaneous repricing. Use an annual hurdle bridge instead.
    vt_expected_return = next(sleeve["return"] for sleeve in SLEEVES if sleeve["ticker"] == "VT")
    candidate_required_pep_return = (
        vt_expected_return + (TARGET_RETURN - baseline["net_return"]) / weight
        if weight else None
    )
    return {
        "baseline_weights": weights,
        "baseline_expected_return": baseline["net_return"],
        "baseline_volatility": baseline["volatility"],
        "baseline_reserve_weight": baseline["reserve_weight"],
        "baseline_mandate": baseline["mandate_verdict"],
        "candidate_weights": candidate,
        "direct_issuer_cap_pass": weight <= MAX_SINGLE_ISSUER_WEIGHT,
        "configured_universe_contains_pep": authorized,
        "pep_downside_shock": shock,
        "reserve_impact": impact,
        "reserve_impact_dollars": impact * PORTFOLIO_SIZE,
        "trade_cost_bps_on_reallocated_capital": ROUND_TRIP_COST_BPS,
        "matched_scenarios": comparisons,
        "candidate_required_pep_annual_return_before_cost": candidate_required_pep_return,
        "baseline_return_cushion_bps": (baseline["net_return"] - TARGET_RETURN) * 10_000,
        "candidate_checks": {
            "Long-only and fully funded": "Pass",
            "Reserve buffer": "Pass" if baseline["reserve_weight"] >= RESERVE_BUFFER_FLOOR else "Fail",
            "Direct issuer limit": "Pass" if weight <= MAX_SINGLE_ISSUER_WEIGHT else "Fail",
            "Configured investment universe": "Pass" if authorized or weight == 0 else "Blocked",
            "Total look-through issuer exposure": "Unverified",
            "Net annual return": "Unverified",
            "Five-day liquidity": "Unverified",
            "Portfolio volatility": "Unverified",
        },
        "action": "Keep PEP on watch. Retain the modeled baseline.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the historical PEP reserve scenario.")
    parser.add_argument("--weight-percent", type=float, default=2.0, help="PEP weight funded from VT")
    args = parser.parse_args()
    case = load_case()
    print(json.dumps({"valuation": case, "decision": evaluate(case, args.weight_percent / 100)}, indent=2))
