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

December 4, 2026 fresh-copy check by Claude on my laptop, at commit `e409c0b`. Installed the requirements into a new virtual environment (Python 3.12.14, pandas 3.1.2, NumPy 2.5.5). All five tests passed, and the 2% and 9% runs matched both saved JSON files. A separate server on port 8791 served the home and three recording pages and accepted the saved Purdue response. First problem found: `main` does not contain the capstone, so the README now gives a checkout step. This was not an outside reviewer or a second machine.

December 9, 2026 clean-clone check by Claude Code (model `claude-sonnet-5-5`) on my laptop, from GitHub `main` at commit `2db0174`. It cloned into a new temporary folder, used no files from my working folders, created a fresh virtual environment, and installed the requirements (Windows 11, Python 3.13.14, pandas 3.1.2, NumPy 2.5.5). All six tests passed, including the trading-cost stress. `decision.py` output matched `baseline-output.json` byte for byte. The home page and `/recording/3` returned HTTP 200 and showed "Keep PEP on watch", "788,361" and "7.80%". First failure: none. Run time: about two minutes. The clone was left unmodified and then deleted. This is an AI check on my own machine, not a human cold run.

## Trading-cost stress · December 9, 2026

I ran this after my Project 2 feedback showed that the baseline clears the 6.50% hurdle by 0.4 bp only at zero cost. `test_trading_cost_stress` in `test_capstone.py` locks these results.

| Round-trip cost on the 2% sleeve | Low: fund less retain | Base | High | Low / base / high preference | Universe check |
| ---: | ---: | ---: | ---: | --- | --- |
| 0 bp | −$388,361 | −$133,003 | +$409,372 | Retain / Retain / Fund PEP | Blocked |
| 25 bp (memo case) | −$393,361 | −$138,003 | +$404,372 | Retain / Retain / Fund PEP | Blocked |
| 60 bp | −$400,361 | −$145,003 | +$397,372 | Retain / Retain / Fund PEP | Blocked |

Each basis point of round-trip cost on a 2% sleeve costs the $100 million reserve $200. No cost in this range changes a scenario preference or the action. Charging the full 25 bp in year one raises the PEP break-even return from 7.80% to 8.05%.

The baseline is more sensitive. Using the Project 2 optimizer's cost-drag input:

| Annual cost drag | Lowest-risk passing mix (VT / LQD / IEF / BIL) | Net return | Volatility |
| ---: | --- | ---: | ---: |
| 0 bp | 52 / 40 / 8 / 0 | 6.504% | 9.300% |
| 5 bp | 54 / 36 / 10 / 0 | 6.500% | 9.505% |
| 10 bp | 56 / 34 / 10 / 0 | 6.510% | 9.752% |
| 25 bp | 60 / 34 / 6 / 0 | 6.508% | 10.337% |

A mandate-passing mix exists at each tested drag, but with any annual cost drag above 0.4 bp the 52/40/8 baseline itself no longer clears 6.50% and the passing mix carries more equity and volatility. The watch decision on PEP does not depend on which of these baselines is used, because VT still funds the 2% sleeve and the universe block applies either way.

## AI use and disposition

- December 2, 2026. OpenAI Codex (model `gpt-6.2-sol`, session log `rollout-2026-12-02T11-52-35`, which continued through December 4; two `codex-auto-review` passes at 11:53 AM and 12:32 PM) assisted with integrating the existing valuation and mandate, writing the Python app and tests, and drafting the documents. The snapshot figures and baseline calculation were checked by running the decision module. At that date my review of the assumptions and recommendation was still open; see December 4.
- December 3, 2026. Claude assisted with fixing the local server (threaded to handle idle browser connections), updating the recording pages and related README and manifest notes, drafting video scripts, and reviewing recordings. The saved baseline and locked 9% outputs were left unchanged. Tool: Claude Code, model `claude-sonnet-5-5`. Local speech-to-text (faster-whisper `small.en`) supported the recording review.
- December 3–4, 2026. Claude (Claude Code, `claude-sonnet-5-5`) set YouTube upload details, corrected captions using the scripts and speech-to-text, saved the transcript files, updated the manifest links and timestamps, drafted a question to the teaching assistant about the AI-off wording, audited the submitted package, and drafted these corrections. Disposition: the prediction, saved outputs and videos were left unchanged. Caption wording was not independently verified word for word against the audio.
- December 4, 2026. OpenAI Codex performed a final pre-submission review and assisted with the Brightspace submission. Codex model: `gpt-6.2-sol` (session log `rollout-2026-12-04T16-13-12`, started 4:13 PM), with two `codex-auto-review` passes over the same submission workflow at 4:16 PM.
- December 10, 2026. Final pre-submission audit by OpenAI Codex (GPT-6 family; exact variant not shown in its session), read-only: git state, a clean clone of `main` with six passing tests, every manifest/README/transcript link, number consistency, signed-out video playback and captions, and each Project 2 feedback item. It found no broken links or calculation errors. I accepted and fixed its findings: the comparison prompt is now saved in the repository, the cost wording now says the baseline absorbs at most 0.4 bp, the launch post no longer calls the cold run pending, two generic "the analyst" lines are now in my voice, the app's issuer-cap sentence is computed from the result, the tests now also lock the +$404,372 high case, the baseline return and volatility, and the 9% run's −$1,770,126 and cap failure, and the manifest lists corrections to two spoken lines. Claude (`claude-opus-5-5`) made these edits and reran the six tests, which passed.
- December 10, 2026. Before uploading my re-recorded videos (Video 1, a second take of Video 2, and Video 3), I had two AI tools review them independently: OpenAI Codex (GPT-6 family; exact variant not shown in its session) and Claude Code (`claude-sonnet-5-5`). Each transcribed the audio locally with faster-whisper `small.en` and checked every spoken number against this record and the memo. Both returned KEEP or KEEP WITH NOTE for all three and found no contradictions. I listened to the flagged spots myself: Video 1 at about 2:37 says "Claude's price trigger", and Video 3 at about 0:50 says the high case "leaves" the reserve better off. Claude Code noted that Video 1 says Codex "only" recorded my prediction answers; the complete account is in the Locked Changed-Input Record below, where Codex also suggested scenario options and asked follow-up questions. Claude Code drafted the caption files from its transcript and my script; I checked the unclear spots against the audio. Claude (`claude-opus-5-5`) uploaded the captions, set titles, descriptions and unlisted visibility in YouTube Studio, and updated the manifest and transcripts. Disposition: published all three without re-recording.
- December 9, 2026. Claude (Claude Code, models `claude-sonnet-5-5` then `claude-opus-5-5`) read my Project 2 feedback PDF, audited this package against it, changed third-person wording to my own voice, added the trading-cost test and the cost results above, added the numeric reversal threshold to the app's Video 3 view, and drafted the key-prompts and reflection sections and new video scripts. Disposition: I reviewed each change and reran the six tests myself before resubmitting.
- December 4, 2026. I reviewed the written documents and accepted the recommendation: keep PepsiCo on watch, retain the baseline, and defer system approval. The Project 1 valuation inputs are accepted for this historical comparison only.
- Purdue GenAI Studio. The app exposes the exact prompt and returned text. It requires a verifiable downside quote, source ID, and topic supported by the excerpt before it requests topic-specific committee evidence. System approval remains deferred. A synthetic adversarial case pairs a genuine volume quote with a margin monitoring topic and the guard rejects it. [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/).

### Live AI review record · December 2, 2026

I supplied the following response from the Purdue GenAI Studio API after configuring `gpt-oss:120b`. The exact request text is assembled by `PROMPT` from the two scenario narratives in [evidence.py](../evidence.py).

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

**Codex dispositions from the development checks.** ACCEPT the baseline and matched arithmetic after recomputing the funded-minus-retain difference and comparing the clean-directory JSON. MODIFY the approval wording after finding that a source-match check could change the app's recommendation while the memo still deferred. A source match now changes the evidence request and approval stays deferred. My independent endorsement was still open at that date; see December 4 above.

### Two independent systems, same task · December 9, 2026

I gave the identical prompt ([two-system-raw/prompt.md](two-system-raw/prompt.md)) to OpenAI Codex (model GPT-6.2) in a new task with no repository attached, and to Claude (model Claude Opus 5.5) in an incognito chat with no project or memory. The full replies are saved in [two-system-raw](two-system-raw/). My known answers come from `test_capstone.py`. Differences of up to about $70 come from the rounded DCF values in the prompt ($76.12 versus $76.1212 in my file).

| Item | My known answer | Codex | Claude | Disposition |
| --- | --- | --- | --- | --- |
| Low / base / high at 25 bp | −$393,361 / −$138,003 / +$404,372 | First run: +$6,700 / −$138,200 / +$5,700. New-task rerun: −$393,380 / −$138,068 / +$404,431 | −$393,380 / −$138,068 / +$404,430 | First Codex run REJECTED: it misapplied the VT move, flipped the low and high signs, and wrongly reported preferences flipping at 60 bp. Rerun and Claude ACCEPTED within rounding. |
| Does any cost from 0 to 60 bp flip a preference? | No | First run: yes. Rerun: no | No | Matches my test after the rerun. |
| Break-even PEP return, before cost / year one | 7.80% / 8.05% | First run: 6.304% / 6.554%, because it ignored that the sleeve is funded from VT. Rerun: 7.80% / 8.05% | 7.80% / 8.05% | Rerun and Claude ACCEPTED. |
| Gross-margin claim | Overstated: pricing and productivity can offset input costs, so one flat quarter does not falsify it | Overstated: compression could come later, hit operating margin, or be masked | Overstated: the prompt never shows margin drives the low case, and quarters cannot falsify a multi-year path | All agree. Claude's point that the driver itself is unproven is stronger than mine. I keep the margin-bridge request and add: confirm the low case's margin path in the DCF first. |
| Recommendation | Keep on watch | Keep on watch | Reject | See below. |
| Trigger | Supported annual return ≥ 7.80% (8.05% in year one), plus universe approval | ≥ 8.05% plus universe approval (it wrote "before trading costs", which contradicts its own year-one calculation) | PEP price ≤ $108.55 (= $117.29 ÷ 1.0805) | MODIFY Claude: it treats a one-time DCF gap as an annual return, which mixes an instantaneous repricing with an annual hurdle. My memo already says the DCF shock cannot supply the annual estimate. |

**Where they agreed:** Once Codex ran clean, all three answers matched on every number, on preferences not flipping across costs, and on the margin claim being overstated.

**Where they differed:** Codex's first run made a sign error that would have reversed two scenario preferences. I caught it only because I had known answers. When I told Codex it was wrong, its correction got the right numbers but stated a hurdle equation that actually solves to about 14.3%, so I relied on the clean rerun instead. On judgment, Claude said reject and Codex said keep on watch. Both are defensible while PEP is outside the universe. I keep "watch" because the committee's question is whether to reconsider later, and a watch status with a numeric trigger answers that. Claude's price trigger is intuitive but conflates a one-time valuation gap with an annual return.

**Effect on my decision:** None on the action. I added one evidence request: confirm in the DCF that gross-margin compression actually drives the low case before monitoring it.

### Key prompts

1. **Purdue GenAI Studio (`gpt-oss:120b`), evidence review.** Full text is `PROMPT` in `evidence.py` and shown in the app. It opens: “Identify one causal downside mechanism in P1_LOW and propose a specific observable falsification check that could distinguish it from P1_HIGH. Do not invent financial figures or recommend trades.” It then requires one JSON object with an exact quote of at least 20 characters. What it produced: the gross-margin response above. How I verified it: the guard checks the quote character for character and matches the topic, and I checked the claim against PepsiCo's 10-Q.
2. **Claude, December 9 audit.** My prompt: “so look at the stuff i submited and is it better?” after giving it my Project 2 feedback. What it produced: a gap list against each feedback item. How I verified it: I read the cited lines and reran the tests after each change.
3. **Two-system comparison.** The identical prompt I gave Codex and an incognito Claude chat is in [two-system-raw/prompt.md](two-system-raw/prompt.md); the replies and my dispositions are in the comparison section above.

### Reflection on AI use

**What AI did well.** Codex wired my Project 1 valuation and Project 2 optimizer together and its matched-scenario arithmetic matched my hand formula, `0.02 × (PEP move − VT move − 0.0025)`, to the dollar. The Purdue model returned an exact quote that passed the guard on the first saved run. Claude's fresh-copy check found that `main` did not contain the capstone, which a reviewer would have hit first.

**Where AI struggled.** The Purdue model overstated what a flat quarterly margin can falsify, so I rewrote the check as a comparable-period margin bridge. Codex's first approval wording let a source match change the app's recommendation while my memo still deferred, so I changed it. The AI-drafted documents described me in the third person, which my Project 2 grader flagged and I corrected here. Codex's first independent run of my comparison prompt flipped the sign on two scenarios and understated the break-even by 1.5 points. None of the tools flagged that my baseline's 0.4 bp cushion only holds at zero cost; I learned that from feedback and confirmed it with the cost test.

**What I learned.** AI output was fastest to accept where I had a known answer to check it against, and least reliable on interpretation: what evidence would actually disprove a claim, and what a committee can act on.

## Failure budget and cold review

**GO WITH NAMED LIMITATION** for demonstrating and reviewing the dated historical scenario. **Defer system approval** for allocation decisions.

| Failure | Consequence | Check and disposition |
| --- | --- | --- |
| Historical DCF assumptions or date are unsuitable | Share-value error flows directly into portfolio downside | Match price and date and preserve the original snapshot fingerprint. The reused Project 1 values remain working assumptions. My acceptance for this narrowly defined historical use and a current valuation for decision use are separate pending checks. |
| Illustrative VT moves or fees misrepresent joint repricing | Relative preference can reverse | Show the exact paired moves, costs, and break-even VT move. Restrict the claim to these scenarios. |
| AI overstates what an observed margin can falsify | Committee may underestimate cost pressure | Match the quote and topic, inspect comparable-period drivers, and defer reliance when a bridge is unavailable. |

The single October 5 closing price is carried forward from the Project 1 ledger as a cited historical observation; the capstone adds no vendor feed or price history. See the source register for provenance. Broader redistribution rights remain unverified.

**Human README-only cold run · December 9, 2026.** Jayla Parks, a friend outside the course with no finance or coding background, ran the project on her own Windows computer from the GitHub `main` README, without help from me. I asked her to type every command herself and to say if she looked anything up.

| Item | Her result |
| --- | --- |
| Machine | Windows, Python 3.13.1 as she reported (she also ran `winget install --id Python.Python.3.12 -e`); she installed git before starting |
| Time | 10:03 to 10:47 PM, about 44 minutes including setup |
| Commands | `git clone …`, `cd FIN43900-AI-Finance-Applications`, `winget install --id Python.Python.3.12 -e`, `py --version`, `py -m pip install -r projects/capstone/requirements.txt`, `py projects/capstone/app.py`, `py -m unittest discover -s projects/capstone -p "test_*.py"` |
| First failure | The README did not say which terminal to use; she found by trial and error that Windows PowerShell worked. |
| Second failure | With Python and git installed, the README's `python …` commands did not run; she found that her machine needed `py` instead. |
| Tests | `Ran 6 tests in 1.067s … OK` |
| Visible result | Home page: "Keep PEP on watch. Retain the modeled baseline.", −39.42% PEP shock, −788,361 USD reserve impact, 52/40/8 baseline; matched table −393,361 / −138,003 / +404,372 and the 7.80% hurdle line. [Screenshots](cold-run/) (browser bookmarks cropped out). |

**Disposition.** The model and numbers reproduced exactly on a second person's machine. Both failures were in the README, not the code, so I added a line naming the terminal and the Windows `py` launcher. Her 44 minutes, against my 15-minute estimate, mostly went to setup and those two gaps.

## Locked Changed-Input Record

I supplied the prediction statements below. Codex suggested scenario options and asked follow-up questions, then transcribed my answers verbatim. The prediction was [committed to GitHub and verified before the run](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/faf0ea0cfc3091eb9aa252e36a94125ebfb86f74/projects/capstone/docs/validation-and-ai-use.md).

The locked input is the scenario weight. The runner accepts `python projects/capstone/decision.py --weight-percent <locked-value>`. Its default is the 2% baseline. The known-answer and failure tests above exercise the baseline and input contract independently of the locked experiment.

### My prediction · frozen before the run

Selected input: hypothetical PepsiCo allocation funded from VT, from 2% to 9%. All other scenario inputs are held fixed.

My answers, recorded verbatim:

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
