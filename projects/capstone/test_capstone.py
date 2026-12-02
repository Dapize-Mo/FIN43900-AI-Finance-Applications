"""Capstone validation cases. Student analyst: Oladapo Olaniyan."""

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
from decision import VALUATION, evaluate, load_case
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
