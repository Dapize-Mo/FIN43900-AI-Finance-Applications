"""Local FIN 43900 committee review app. Student analyst: Oladapo Olaniyan."""

import hmac
import json
import secrets
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

from decision import evaluate, load_case
from evidence import MONITORING, PROMPT, request_review, validate_review

PORT = 8765
ORIGIN = f"http://127.0.0.1:{PORT}"
FORM_TOKEN = secrets.token_hex(32)


def show_decision():
    try:
        case = load_case()
        result = evaluate(case)
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        return f"<p>Decision blocked. Shared valuation or portfolio input failed. {escape(str(exc))}</p>", False
    values = case["values"]
    rows = "".join(
        f"<tr><th>{ticker}</th><td>{result['baseline_weights'].get(ticker, 0):.0%}</td>"
        f"<td>{weight:.0%}</td></tr>"
        for ticker, weight in result["candidate_weights"].items()
    )
    scenarios = "".join(
        f"<tr><th>{name.title()}</th><td>{item['vt_move']:.1%}</td>"
        f"<td>{item['pep_move']:.1%}</td><td>{item['retain_return']:.2%}</td>"
        f"<td>{item['fund_return']:.2%}</td><td>{item['incremental_dollars']:+,.0f}</td>"
        f"<td>{item['preferred_in_scenario']}</td></tr>"
        for name, item in result["matched_scenarios"].items()
    )
    checks = "".join(f"<li>{check} — {status}</li>" for check, status in result["candidate_checks"].items())
    return f"""
      <p class="eyebrow">Historical case · {escape(case['as_of'])}</p>
      <h2>{escape(result['action'])}</h2>
      <p>The configured universe has no direct PEP sleeve. The proposed 2% position
      is funded from VT for scenario analysis. The direct issuer cap check passes.</p>
      <dl><div><dt>PEP price shock</dt><dd>{result['pep_downside_shock']:.2%}</dd></div>
      <div><dt>Reserve impact</dt><dd>{result['reserve_impact']:.3%}</dd></div>
      <div><dt>Reserve dollar impact</dt><dd>{result['reserve_impact_dollars']:,.0f} USD</dd></div></dl>
      <table><thead><tr><th>Sleeve</th><th>Baseline</th><th>Hypothetical</th></tr></thead>
      <tbody>{rows}</tbody></table>
      <p>Baseline mandate checks {escape(result['baseline_mandate'])}. Model expected return
      {result['baseline_expected_return']:.3%}, annualized volatility {result['baseline_volatility']:.3%},
      and reserve buffer {result['baseline_reserve_weight']:.0%}. The hypothetical shock holds VT
      and the other sleeves flat and excludes fees, indirect exposure, and correlated moves.</p>
      <h3>Matched VT funding comparison</h3>
      <p>VT shocks are illustrative. Each row applies the same VT shock to both portfolios,
      holds bonds and bills flat, and charges the PEP alternative
      {result['trade_cost_bps_on_reallocated_capital']} basis points on reallocated capital.
      PEP shocks come from the DCF cases.</p>
      <div class="table-scroll"><table><thead><tr><th>Case</th><th>VT move</th><th>PEP move</th>
      <th>Retain return</th><th>Fund return</th><th>Fund less retain (USD)</th><th>Scenario preference</th>
      </tr></thead><tbody>{scenarios}</tbody></table></div>
      <p>In the low PEP case, the alternatives tie at a VT price move of
      {result['matched_scenarios']['low']['break_even_vt_move']:+.2%}. A lower VT return
      favors PEP in that scenario. The universe and mandate gates still apply.</p>
      <p>The baseline clears the annual hurdle by {result['baseline_return_cushion_bps']:.1f} basis points.
      The proposed sleeve needs an annual expected return of at least
      {result['candidate_required_pep_annual_return_before_cost']:.2%} before incremental annual costs.</p>
      <h3>Candidate mandate evidence</h3><ul>{checks}</ul>
      <p>Historical close <a href="{escape(case['price_source'], quote=True)}">${case['reference_close']:.2f}</a>.
      Low, base, and high DCF values per diluted share are ${values['low']:.2f},
      ${values['base']:.2f}, and ${values['high']:.2f}. Project 1 artifact status
      <strong>{escape(case['valuation_status'])}</strong>.</p>
      <details><summary>Valuation snapshot fingerprint</summary>
      <code>{case['valuation_sha256']}</code></details>
    """, True


def render(review=None, message="", raw=""):
    decision_html, decision_available = show_decision()
    if not decision_available:
        review_html = "<p>System recommendation — defer until the shared financial inputs pass validation.</p>"
    elif review:
        _, follow_up = MONITORING[review["monitoring_id"]]
        review_html = f"""
          <p><strong>Candidate monitoring check</strong> {escape(review['monitoring_check'])}</p>
          <p>{escape(review['mechanism'])}</p>
          <blockquote>{escape(review['quote'])}</blockquote>
          <p><strong>Committee evidence request</strong> {escape(follow_up)}</p>
          <p>System recommendation — defer decision-use approval pending analyst review and candidate evidence.
          Verify that the proposed check actually tests the cited mechanism.</p>
        """
    else:
        review_html = "<p>System recommendation — defer decision-use approval pending grounded AI evidence.</p>"

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Meridian Reserve Committee Review</title>
<style>
body{{margin:0;background:#f4f6f4;color:#162922;font:16px/1.55 system-ui,sans-serif}}
main{{max-width:58rem;margin:auto;padding:2rem 1rem 4rem}}
header,section{{background:white;border:1px solid #dbe4df;border-radius:12px;padding:1.5rem;margin-bottom:1rem}}
h1,h2,p{{margin-top:0}} h1{{line-height:1.15}}
.eyebrow,dt{{color:#3c6756;font-weight:600}} dl{{display:flex;gap:1rem;flex-wrap:wrap}}
dl div{{background:#eff5f1;border-radius:8px;padding:.6rem 1rem}} dd{{margin:0;font-size:1.25rem;font-weight:700}}
table{{border-collapse:collapse;width:100%;margin-bottom:1rem}} td,th{{text-align:left;padding:.35rem;border-bottom:1px solid #dbe4df}}
.table-scroll{{overflow-x:auto}}
textarea{{display:block;box-sizing:border-box;width:100%;min-height:7rem;margin:.5rem 0;font:inherit}}
button{{background:#145640;color:white;border:0;border-radius:5px;padding:.6rem .85rem;font:inherit;cursor:pointer}}
pre,code{{white-space:pre-wrap;overflow-wrap:anywhere}} a{{color:#145640}}
</style></head><body><main>
<header><h1>Meridian Reserve Committee Review</h1><p>Oladapo Olaniyan · FIN 43900</p>
<p>Codex assisted with implementation and baseline verification. Purdue GenAI Studio is the
configured evidence-review provider. Course simulation for education. Investment decisions in the
final submission require the student analyst’s review and ownership.</p></header>
<section>{decision_html}</section>
<section><h2>AI evidence review</h2>{review_html}
<p role="status">{escape(message)}</p>
<form method="post">
<input type="hidden" name="token" value="{FORM_TOKEN}">
<button name="action" value="api">Run Purdue GenAI review</button>
<details><summary>Exact prompt and manual response</summary>
<pre>{escape(PROMPT)}</pre>
<label for="response">Model response JSON</label>
<textarea name="response" id="response">{escape(raw)}</textarea>
<button name="action" value="manual">Validate pasted response</button>
</details>
</form></section></main></body></html>"""


class CommitteeApp(BaseHTTPRequestHandler):
    def send_page(self, body, status=200):
        encoded = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(encoded)

    def do_GET(self):
        if self.path != "/" or self.headers.get("Host") != f"127.0.0.1:{PORT}":
            self.send_page("Not found", 404)
            return
        self.send_page(render())

    def do_POST(self):
        if self.path != "/" or self.headers.get("Origin") != ORIGIN:
            self.send_page("Request rejected", 403)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 16_384:
                raise ValueError
            form = parse_qs(self.rfile.read(length).decode("utf-8"), max_num_fields=4)
        except ValueError:
            self.send_page("Invalid form", 400)
            return
        if not hmac.compare_digest(form.get("token", [""])[0].encode(), FORM_TOKEN.encode()):
            self.send_page("Request rejected", 403)
            return
        raw = form.get("response", [""])[0]
        action = form.get("action", [""])[0]
        if action not in {"api", "manual"}:
            self.send_page("Invalid action", 400)
            return
        try:
            if action == "api":
                raw = request_review()
            review = validate_review(raw)
        except ValueError as exc:
            self.send_page(render(message=str(exc), raw=raw if isinstance(raw, str) else ""))
            return
        self.send_page(render(review=review, message="Source, excerpt, and monitoring topic matched.", raw=raw))


if __name__ == "__main__":
    print(f"Meridian committee review: {ORIGIN}", flush=True)
    with HTTPServer(("127.0.0.1", PORT), CommitteeApp) as server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
