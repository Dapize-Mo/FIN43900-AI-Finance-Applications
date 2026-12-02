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

For matched cases, subtract the retain portfolio return from the funded portfolio return. The difference simplifies to `0.02 × (PEP move − VT move − 0.0025)`. Dollar differences for low, base, and high are −$393,361, −$138,003, and +$404,372. The low-case break-even VT move is −39.67%, equal to the PEP price move less the 25 bp round-trip cost. The base case keeps the analytical and execution tests independent of the pending student-authored experiment.

The candidate return hurdle uses the annual bridge `6.504% + 0.02 × (PEP annual return − 8.00%) ≥ 6.50%`, yielding 7.80% before incremental annual costs. The candidate conserves total weight and reserve-eligible allocation and passes the standalone direct issuer cap. Day-five liquidity, look-through exposure, portfolio volatility, and net expected return still require evidence. The configured universe blocks PEP even under the favorable high case.

The automated checks exercise the known answer, configured-universe block despite passing the issuer cap, inconsistent valuation/reference dates, absent valuation, invalid AI quote/schema, and HTTP review states. Run them with the README command. The fabricated quote case is a synthetic regression input. A real provider response and analyst challenge are still required.

December 2, 2026 reproduction check. Copied the capstone files and the five required Project 1 and Project 2 source artifacts into an empty temporary directory. Ran the README test and baseline commands with Python 3.12.14, pandas 3.0.1, and NumPy 2.3.5 from the existing runtime. All five tests passed, and the baseline output matched the saved JSON. HTTP checks exercised the local app, while the Purdue request and response test used a mocked connection, synthetic credentials, and simulated HTTP 401. A fresh dependency install and reviewer machine run remain pending.

## AI use and disposition

- December 2, 2026. OpenAI Codex assisted with integrating the existing valuation and mandate, writing the Python app and tests, and drafting the documents. The snapshot figures and baseline calculation were checked by running the decision module. Oladapo’s independent assumption and recommendation review remains open.
- Purdue GenAI Studio. The app exposes the exact prompt and returned text. It requires a verifiable downside quote, source ID, and topic supported by the excerpt before it requests topic-specific committee evidence or moves the system from defer to revise and re-evaluate. The researcher must independently verify the free-text interpretation and proposed check. A synthetic adversarial case pairs a genuine volume quote with a margin monitoring topic and the guard rejects it. [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/).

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

## Locked Changed-Input Record · pending before the experiment

Oladapo selects one material input and writes the prediction independently with AI off. Record the old and new values and units, the expected direction and magnitude where justified, and the predicted committee decision effect. Commit the prediction to GitHub before executing the changed-input case. Then record the immutable prediction commit, run command, actual result, actual decision effect, and explanation of any divergence. No changed-input run has been performed for this record.

If using the scenario weight as the locked input, the runner accepts `python projects/capstone/decision.py --weight-percent <locked-value>`. Its default is the 2% baseline. The known-answer and failure tests above exercise the baseline and input contract independently of the locked experiment.

### Student prediction · awaiting GitHub commit

Selected input: hypothetical PepsiCo allocation funded from VT, from 2% to 9%. All other scenario inputs are held fixed.

Oladapo Olaniyan's answers, recorded verbatim:

- Downside and upside: “we would lose alot of money. if the value goes upa nd we alocate alot we hae alot of unrealized gains. i would say invest”
- Recommendation qualifier: “it does in my own option and i would ask them to make my rec conditional”
- Issuer-cap prediction: “it does pass in my prediction”
- Low-case loss relative to the 2% baseline: “i expect it to be smaller based on how a small amount is at the start”
- Condition on investing: “better valuation”

The prediction has yet to be locked on GitHub.
