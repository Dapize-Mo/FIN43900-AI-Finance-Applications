"""Capstone validation cases. Author: Oladapo Olaniyan."""

import json
import tempfile
import threading
import unittest
from io import BytesIO
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from unittest.mock import patch

import app
import decision
from decision import VALUATION, evaluate, load_case
from src.engine import build_covariance, optimize_constrained_mix
from src.mandate import BASE_CORRELATION, SLEEVES
from evidence import ENDPOINT, EVIDENCE, PROMPT, request_review, validate_review

VALID_REVIEW = {
    "source_id": "P1_LOW",
    "quote": EVIDENCE["P1_LOW"].split(";")[0],
    "mechanism": "Weak unit demand undermines the value reset.",
    "monitoring_check": "Compare unit volume and price/mix across successive filings.",
    "monitoring_id": "unit_volume",
}


class CapstoneTests(unittest.TestCase):
    def test_purdue_request_and_response_contract(self):
        raw = json.dumps(VALID_REVIEW)
        payload = {"choices": [{"message": {"content": raw}}]}
        with patch.dict("os.environ", {"GENAI_API_KEY": "test-key", "GENAI_MODEL": "test-model"}):
            with patch("evidence.build_opener") as opener:
                transport = opener.return_value.open
                transport.return_value = BytesIO(json.dumps(payload).encode())
                self.assertEqual(validate_review(request_review()), VALID_REVIEW)
                request = transport.call_args.args[0]
                self.assertEqual(request.full_url, ENDPOINT)
                self.assertEqual(request.get_header("Authorization"), "Bearer test-key")
                self.assertEqual(json.loads(request.data), {
                    "model": "test-model",
                    "messages": [{"role": "user", "content": PROMPT}],
                    "stream": False,
                })
                transport.side_effect = HTTPError(ENDPOINT, 401, "Unauthorized", {}, None)
                with self.assertRaisesRegex(ValueError, "HTTP 401"):
                    request_review()

    def test_known_answer_and_mandate_boundary(self):
        case = load_case()
        result = evaluate(case)
        self.assertEqual(result["baseline_weights"], {"BIL": 0, "IEF": 0.08, "LQD": 0.4, "VT": 0.52})
        self.assertEqual(result["baseline_mandate"], "PASS")
        self.assertAlmostEqual(result["reserve_impact_dollars"], -788361.255986, places=5)
        self.assertAlmostEqual(sum(result["candidate_weights"].values()), 1.0)
        self.assertTrue(result["direct_issuer_cap_pass"])
        self.assertFalse(result["configured_universe_contains_pep"])
        self.assertEqual(result["candidate_checks"]["Configured investment universe"], "Blocked")
        self.assertAlmostEqual(result["candidate_required_pep_annual_return_before_cost"], 0.078)
        scenarios = result["matched_scenarios"]
        self.assertAlmostEqual(scenarios["low"]["incremental_dollars"], -393361.255986, places=5)
        self.assertEqual(scenarios["low"]["preferred_in_scenario"], "Retain VT")
        self.assertEqual(scenarios["high"]["preferred_in_scenario"], "Fund PEP")
        self.assertAlmostEqual(scenarios["high"]["incremental_dollars"], 404371.931046, places=5)
        self.assertAlmostEqual(result["baseline_expected_return"], 0.06504, places=6)
        self.assertAlmostEqual(result["baseline_volatility"], 0.0930046, places=6)
        locked = evaluate(case, 0.09)
        self.assertAlmostEqual(locked["matched_scenarios"]["low"]["incremental_dollars"], -1770125.651937, places=5)
        self.assertFalse(locked["direct_issuer_cap_pass"])
        self.assertEqual(locked["candidate_checks"]["Direct issuer limit"], "Fail")

    def test_trading_cost_stress(self):
        """Cost stress: the PEP comparison at 0, 25 and 60 bp, and the baseline at 5 bp drag."""
        case = load_case()
        expected_low = {0: -388361.255986, 25: -393361.255986, 60: -400361.255986}
        for bps, low_dollars in expected_low.items():
            with patch.object(decision, "ROUND_TRIP_COST_BPS", bps):
                result = evaluate(case)
            low = result["matched_scenarios"]["low"]
            # Each basis point of round-trip cost on a 2% sleeve costs the $100M reserve $200.
            self.assertAlmostEqual(low["incremental_dollars"], low_dollars, places=5)
            self.assertEqual(low["preferred_in_scenario"], "Retain VT")
            self.assertEqual(result["matched_scenarios"]["base"]["preferred_in_scenario"], "Retain VT")
            self.assertEqual(result["matched_scenarios"]["high"]["preferred_in_scenario"], "Fund PEP")
            self.assertEqual(result["candidate_checks"]["Configured investment universe"], "Blocked")
        # Year-one break-even rises by the full 25 bp round-trip cost: 7.80% -> 8.05%.
        result = evaluate(case)
        year_one = (result["candidate_required_pep_annual_return_before_cost"]
                    + result["trade_cost_bps_on_reallocated_capital"] / 10_000)
        self.assertAlmostEqual(year_one, 0.0805)
        # The zero-cost baseline clears 6.50% by only 0.4 bp. At 5 bp drag the
        # lowest-risk passing mix moves to 54% VT, 36% LQD, 10% IEF.
        self.assertAlmostEqual(result["baseline_return_cushion_bps"], 0.4, places=6)
        covariance = build_covariance(SLEEVES, BASE_CORRELATION)
        stressed = optimize_constrained_mix(SLEEVES, covariance, transaction_cost_bps=5)
        weights = dict(zip((sleeve["ticker"] for sleeve in SLEEVES), stressed["weights"]))
        self.assertEqual(weights, {"BIL": 0, "IEF": 0.1, "LQD": 0.36, "VT": 0.54})
        self.assertEqual(stressed["mandate_verdict"], "PASS")
        self.assertGreater(stressed["volatility"], result["baseline_volatility"])

    def test_mismatched_shared_date_blocks_decision(self):
        data = json.loads(VALUATION.read_bytes())
        data["as_of"] = "2026-10-06"
        with tempfile.TemporaryDirectory() as temp:
            snapshot = Path(temp) / "results.json"
            snapshot.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "same as-of date"):
                load_case(valuation=snapshot)
        with patch("app.load_case", side_effect=FileNotFoundError):
            page = app.render(review=VALID_REVIEW)
            self.assertIn("Decision blocked", page)
            self.assertNotIn("Committee evidence request", page)

    def test_guard_rejects_false_quote_and_wrong_shape(self):
        self.assertEqual(validate_review(json.dumps(VALID_REVIEW)), VALID_REVIEW)
        fabricated = dict(VALID_REVIEW, quote="North American volume fell exactly ten percent.")
        with self.assertRaisesRegex(ValueError, "could not be verified"):
            validate_review(json.dumps(fabricated))
        with self.assertRaisesRegex(ValueError, "five requested fields"):
            validate_review("[]")
        mismatch = dict(VALID_REVIEW, monitoring_id="gross_margin")
        with self.assertRaisesRegex(ValueError, "does not match"):
            validate_review(json.dumps(mismatch))

    def test_http_baseline_and_review_routes(self):
        with app.HTTPServer(("127.0.0.1", 0), app.CommitteeApp) as server:
            port = server.server_port
            url = f"http://127.0.0.1:{port}"
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with patch.multiple(app, PORT=port, ORIGIN=url):
                    with urlopen(url, timeout=5) as response:
                        page = response.read().decode()
                    self.assertIn("788,361", page)
                    self.assertIn("393,361", page)
                    self.assertIn("defer decision-use approval", page)
                    body = urlencode({
                        "token": app.FORM_TOKEN,
                        "action": "manual",
                        "response": json.dumps(VALID_REVIEW),
                    }).encode()
                    with self.assertRaises(HTTPError) as rejected:
                        urlopen(Request(url, data=body), timeout=5)
                    self.assertEqual(rejected.exception.code, 403)
                    with urlopen(Request(url, data=body, headers={"Origin": url}), timeout=5) as response:
                        reviewed = response.read().decode()
                        self.assertIn("defer decision-use approval", reviewed)
                        self.assertIn("Committee evidence request", reviewed)
            finally:
                server.shutdown()
                thread.join()
