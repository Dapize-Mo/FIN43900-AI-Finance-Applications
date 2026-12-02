"""Purdue GenAI evidence review. Student analyst: Oladapo Olaniyan."""

import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

ENDPOINT = "https://genai.rcac.purdue.edu/api/chat/completions"
EVIDENCE = {
    "P1_LOW": (
        "Consumer value reset fails to restore North American volume; pricing/mix and input "
        "costs compress gross margins; slower sell-through ties up inventory and receivables; "
        "debt funding persists."
    ),
    "P1_HIGH": (
        "Value offerings rebuild volume; stronger international mix and productivity improve "
        "gross profit and fixed-cost absorption; faster collections reduce working capital."
    ),
}
MONITORING = {
    "unit_volume": (
        "North American volume",
        "Compare North American unit volume and price/mix across two comparable reporting periods. "
        "Improving unit volume weakens the volume premise. Check for segment or reporting changes.",
    ),
    "gross_margin": (
        "compress gross margins",
        "Compare like-for-like gross margins across two reporting periods and reconcile changes "
        "to price/mix and input costs. Margin recovery weakens the compression premise.",
    ),
    "working_capital": (
        "inventory and receivables",
        "Compare inventory and receivables days with the prior-year comparable periods. "
        "Falling days weaken the slower-turnover premise. Check seasonality and acquisitions.",
    ),
}
PROMPT = (
    "You are reviewing a historical PepsiCo downside scenario for a simulated reserve committee. "
    "The following excerpts are Project 1 model assumptions, not observed results. Identify one "
    "causal downside mechanism in P1_LOW and propose a specific observable falsification check "
    "that could distinguish it from P1_HIGH. Do not invent financial figures or recommend trades. "
    "Return only one JSON object with five nonempty string keys: source_id (must be P1_LOW), "
    "quote (an exact contiguous excerpt of at least 20 characters), mechanism, monitoring_check, "
    "and monitoring_id (unit_volume, gross_margin, or working_capital). The quote must include "
    "the corresponding phrase: North American volume, compress gross margins, or "
    "inventory and receivables.\n"
    + json.dumps(EVIDENCE, indent=2)
)


class RejectRedirects(HTTPRedirectHandler):
    """Keep the API credential bound to the configured Purdue endpoint."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request_review():
    key = os.getenv("GENAI_API_KEY")
    model = os.getenv("GENAI_MODEL")
    if not key or not model:
        raise ValueError("Set GENAI_API_KEY and GENAI_MODEL locally to use the Purdue API.")
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": PROMPT}],
        "stream": False,
    }).encode("utf-8")
    request = Request(ENDPOINT, data=body, headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
    })
    try:
        with build_opener(RejectRedirects()).open(request, timeout=25) as response:
            payload = json.load(response)
        return payload["choices"][0]["message"]["content"]
    except HTTPError as exc:
        raise ValueError(f"Purdue GenAI returned HTTP {exc.code}.") from None
    except (URLError, TimeoutError, KeyError, TypeError, IndexError, ValueError):
        raise ValueError("Purdue GenAI response unavailable or unreadable.") from None


def validate_review(raw):
    try:
        review = json.loads(raw)
    except (TypeError, json.JSONDecodeError):
        raise ValueError("The review must be a JSON object.") from None
    fields = ("source_id", "quote", "mechanism", "monitoring_check", "monitoring_id")
    if not isinstance(review, dict) or set(review) != set(fields):
        raise ValueError("The review must contain the five requested fields.")
    if any(not isinstance(review[key], str) or not review[key].strip() for key in fields):
        raise ValueError("All review fields must be nonempty strings.")
    quote = review["quote"].strip()
    if review["source_id"] != "P1_LOW" or len(quote) < 20 or quote not in EVIDENCE["P1_LOW"]:
        raise ValueError("The quoted downside evidence could not be verified.")
    monitoring = MONITORING.get(review["monitoring_id"])
    if monitoring is None or monitoring[0] not in quote:
        raise ValueError("The proposed monitoring topic does not match the quoted premise.")
    return review
