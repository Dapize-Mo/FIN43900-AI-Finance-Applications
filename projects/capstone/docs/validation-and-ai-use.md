# Validation and AI use · Oladapo Olaniyan

## Inputs and traceability

| Material input | Source and convention |
| --- | --- |
| PEP scenario range | [Project 1 output](../../project-1/submission/repository-package/outputs/final-working-run/results.json), October 5, 2026, USD per diluted share. The loader reads low/base/high and reports the snapshot SHA-256. The source artifact labels its assumptions as working. |
| PEP reference close | [Project 1 source register](../../project-1/submission/repository-package/source-register-v3.csv), row `market.price`, October 5 historical regular-session close, USD per share. The loader reconciles date, value, and units with the valuation snapshot. |
| Baseline weights and controls | [Project 2 optimizer](../../project-2/src/engine.py) and [mandate](../../project-2/src/mandate.py). Uses the original model sleeve assumptions and two-percentage-point grid. No historical prices or CPI observations are imported for this case. |
| Hypothetical PEP position | Capstone design assumption, 2% funded entirely from VT. PEP is outside the configured universe. Hold the displaced sleeve and remaining assets flat to isolate incremental exposure. |
| Matched market and trading inputs | Illustrative joint VT moves of −20%, 0%, and +15% paired with the low, base, and high PEP cases. Hold bills and bonds flat in each pair. A 25 bp round-trip cost applies to the 2% reallocated sleeve only. These are scenarios and an assumed fee, with no assigned probability or estimated execution cost. |
| Scenario narrative | Project 1 source register rows `scenarios.low.causal_story` and `scenarios.high.causal_story`, forecast assumptions for FY2026–FY2030. These public-company scenario summaries are hypotheses. |

## Baseline and checks

Independent worksheet formula for the scenario is `$100,000,000 × 0.02 × ($76.1212040926796 / $125.65 − 1)`. The portfolio shock is 0.788361% lower than the zero-shock comparator, a loss of $788,361.26. The model calculates baseline return of 6.504%, volatility of 9.30046%, and reserve weight of 8%.

For matched cases, subtract the retain portfolio return from the funded portfolio return. The difference simplifies to `0.02 × (PEP move − VT move − 0.0025)`. Dollar differences for low, base, and high are −$393,361, −$138,003, and +$404,372. The low-case break-even VT move is −39.67%, equal to the PEP price move less the 25 bp round-trip cost. The base case keeps the analytical and execution tests independent of the locked experiment recorded below.

The candidate return hurdle uses the annual bridge `6.504% + 0.02 × (PEP annual return − 8.00%) ≥ 6.50%`, yielding 7.80% before incremental annual costs. The candidate conserves total weight and reserve-eligible allocation and passes the standalone direct issuer cap. Day-five liquidity, look-through exposure, portfolio volatility, and net expected return still require evidence. The configured universe blocks PEP even under the favorable high case.

The automated checks exercise the known answer, configured-universe block despite passing the issuer cap, inconsistent valuation/reference dates, absent valuation, invalid AI quote/schema, and HTTP review states. Run them with the README command. The fabricated quote case is a synthetic regression input. The live provider response and analyst challenge are recorded below.

December 2, 2026 reproduction check. Copied the capstone files and the five required Project 1 and Project 2 source artifacts into an empty temporary directory. Ran the README test and baseline commands with Python 3.12.14, pandas 3.0.1, and NumPy 2.3.5 from the existing runtime. All five tests passed, and the baseline output matched the saved JSON. HTTP checks exercised the local app, while the Purdue request and response test used a mocked connection, synthetic credentials, and simulated HTTP 401. A fresh dependency install and reviewer machine run were still open on that date.

December 4, 2026 fresh-copy check by Claude on the student's laptop, at commit `e409c0b`. Installed the requirements into a new virtual environment (Python 3.12.14, pandas 3.1.2, NumPy 2.5.5). All five tests passed, and the 2% and 9% runs matched both saved JSON files. A separate server on port 8791 served the home and three recording pages and accepted the saved Purdue response. First problem found: `main` does not contain the capstone, so the README now gives a checkout step. This was not an outside reviewer or a second machine.

## AI use and disposition

- December 2, 2026. OpenAI Codex assisted with integrating the existing valuation and mandate, writing the Python app and tests, and drafting the documents. The snapshot figures and baseline calculation were checked by running the decision module. At that date Oladapo’s review of the assumptions and recommendation was still open; see December 4.
- December 3, 2026. Claude assisted with fixing the local server (threaded to handle idle browser connections), updating the recording pages and related README and manifest notes, drafting video scripts, and reviewing recordings. The saved baseline and locked 9% outputs were left unchanged. Tool: Claude Code, model `claude-sonnet-5-5`. Local speech-to-text (faster-whisper `small.en`) supported the recording review.
- December 3–4, 2026. Claude (Claude Code, `claude-sonnet-5-5`) set YouTube upload details, corrected captions using the scripts and speech-to-text, saved the transcript files, updated the manifest links and timestamps, drafted a question to the teaching assistant about the AI-off wording, audited the submitted package, and drafted these corrections. Disposition: the prediction, saved outputs and videos were left unchanged. Caption wording was not independently verified word for word against the audio.
- December 4, 2026. OpenAI Codex performed a final pre-submission review and assisted with the Brightspace submission. Codex model: not recorded.
- December 4, 2026. Oladapo reviewed the written documents and accepted the recommendation: keep PepsiCo on watch, retain the baseline, and defer system approval. The Project 1 valuation inputs are accepted for this historical comparison only.
- Purdue GenAI Studio. The app exposes the exact prompt and returned text. It requires a verifiable downside quote, source ID, and topic supported by the excerpt before it requests topic-specific committee evidence. System approval remains deferred. A synthetic adversarial case pairs a genuine volume quote with a margin monitoring topic and the guard rejects it. [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/).

### Live AI review record · December 2, 2026

Oladapo supplied the following response from the Purdue GenAI Studio API after configuring `gpt-oss:120b`. The exact request text is assembled by `PROMPT` from the two scenario narratives in [evidence.py](../evidence.py).

```json
{
  "source_id": "P1_LOW",
  "quote": "pricing/mix and input costs compress gross margins",
  "mechanism": "Higher input costs combined with an unfavorable pricing/mix shift squeeze gross margins, lowering overall profitability.",
  "monitoring_check": "Quarterly gross margin percentage tracking: if margins remain flat or improve, it falsifies the assumed compression in the low scenario.",
  "monitoring_id": "gross_margin"
}
```

**Challenge and disposition.** Keep gross margin as the monitoring topic. Revise the AI's claim that a flat or improving quarterly margin falsifies the mechanism. Pricing or productivity could offset input-cost pressure, and an unmatched quarter could mix seasonality or different reporting scope into the result. The committee should request comparable-period gross margins and reconcile the movement to disclosed pricing, product mix, input costs, and productivity. Flat or improving margin weakens the modeled compression premise. If the reconciliation is unavailable, mark the causal mechanism unresolved and defer reliance on it for decision use. This challenge concerns how to interpret future evidence.

**MODIFY · independent check.** PepsiCo's Form 10-Q for the 12 weeks ended June 13, 2026 shows consolidated gross margins of about 54.22% (13,111 ÷ 24,181) versus 54.66% (12,422 ÷ 22,726) in the comparable quarter. Separately, the PBNA operating-profit discussion attributes improvement to several effects, including net pricing and productivity, alongside higher commodity costs. The segment operating-profit discussion illustrates offsetting drivers. It provides no consolidated gross-margin attribution. The result is a request for a margin bridge, with allocation approval deferred. [PepsiCo Form 10-Q, checked December 2, 2026](https://www.sec.gov/Archives/edgar/data/77476/000007747626000035/pep-20260613.htm).

**Codex dispositions from the development checks.** ACCEPT the baseline and matched arithmetic after recomputing the funded-minus-retain difference and comparing the clean-directory JSON. MODIFY the approval wording after finding that a source-match check could change the app's recommendation while the memo still deferred. A source match now changes the evidence request and approval stays deferred. Oladapo's independent endorsement was still open at that date; see December 4 above.

## Failure budget and cold review

**GO WITH NAMED LIMITATION** for demonstrating and reviewing the dated historical scenario. **Defer system approval** for allocation decisions.

| Failure | Consequence | Check and disposition |
| --- | --- | --- |
| Historical DCF assumptions or date are unsuitable | Share-value error flows directly into portfolio downside | Match price and date and preserve the original snapshot fingerprint. The reused Project 1 values remain working assumptions. Student acceptance for this narrowly defined historical use and a current valuation for decision use are separate pending checks. |
| Illustrative VT moves or fees misrepresent joint repricing | Relative preference can reverse | Show the exact paired moves, costs, and break-even VT move. Restrict the claim to these scenarios. |
| AI overstates what an observed margin can falsify | Committee may underestimate cost pressure | Match the quote and topic, inspect comparable-period drivers, and defer reliance when a bridge is unavailable. |

The single October 5 closing price is carried forward from the Project 1 ledger as a cited historical observation; the capstone adds no vendor feed or price history. See the source register for provenance. Broader redistribution rights remain unverified.

**Human README-only cold run pending.** Ask a reviewer to log operating system and Python version, start and finish time, commands, first failure and resolution, and where the visible result appeared. Keep the existing automated clean-directory evidence as a separate record.

## Locked Changed-Input Record

Oladapo supplied the prediction statements below. Codex suggested scenario options and asked follow-up questions, then transcribed Oladapo's answers verbatim. The prediction was [committed to GitHub and verified before the run](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/faf0ea0cfc3091eb9aa252e36a94125ebfb86f74/projects/capstone/docs/validation-and-ai-use.md).

The locked input is the scenario weight. The runner accepts `python projects/capstone/decision.py --weight-percent <locked-value>`. Its default is the 2% baseline. The known-answer and failure tests above exercise the baseline and input contract independently of the locked experiment.

### Student prediction · frozen before the run

Selected input: hypothetical PepsiCo allocation funded from VT, from 2% to 9%. All other scenario inputs are held fixed.

Oladapo Olaniyan's answers, recorded verbatim:

- Downside and upside: “we would lose alot of money. if the value goes upa nd we alocate alot we hae alot of unrealized gains. i would say invest”
- Recommendation qualifier: “it does in my own option and i would ask them to make my rec conditional”
- Issuer-cap prediction: “it does pass in my prediction”
- Low-case loss relative to the 2% baseline: “i expect it to be smaller based on how a small amount is at the start”
- Condition on investing: “better valuation”

### Actual result · December 2, 2026

Run from the repository root: `python projects/capstone/decision.py --weight-percent 9`. The run used the same valuation snapshot and scenario assumptions as the 2% comparison. [Raw 9% output](../locked-9-percent-output.json) and [2% output](../baseline-output.json).

| Measure | 2% candidate | 9% candidate |
| --- | ---: | ---: |
| Matched low case, fund PEP less retain VT | −$393,361 | −$1,770,126 |
| Matched high case, fund PEP less retain VT | +$404,372 | +$1,819,674 |
| Direct issuer cap | Pass | Fail |

**Comparison with the prediction.** The matched low-case loss was larger, rather than smaller as predicted. The high-case scenario gain grew as anticipated. Both dollar differences scale with the funded position because the PEP and VT shocks and the cost per dollar are fixed. The direct issuer check failed because the 9% proposed weight exceeds the 8% cap by 1 percentage point.

**Decision effect.** Retain the modeled reserve baseline and keep PEP on watch. The 9% proposal adds an issuer-cap breach to the existing eligibility blocker. Better valuation could prompt another review of the investment case, but it would leave both mandate requirements in force.
