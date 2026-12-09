> **Superseded December 9, 2026.** This is the outline for the first recordings. The December 10 re-recordings follow updated scripts that add the trading-cost stress, the two-system comparison and the numeric reversal threshold. The current videos and transcripts are linked in `manifest.md`.

# Capstone recording outline · Oladapo Olaniyan

Open each recording on camera with the AI disclosure and educational ownership statements. Update them with your actual AI use and the conclusions you independently verified. Include captions or a transcript. Record timings and final YouTube URLs in the manifest.

## Video 1 · How I built it with AI · up to 6 minutes

- Show where Codex helped join the two course projects and where you chose the scope and funding convention.
- Show the exact monitoring prompt, a real response, what you challenged, and how you revised or rejected it.
- Describe your own AI-off prediction and point to the commit that preceded the changed-input run.

## Video 2 · Technical overview · up to 10 minutes

- Trace the dated PEP output and price record through the input gate, the Project 2 baseline, and the 2% VT-funded scenario.
- Reproduce the isolated downside and compare the matched low and high cases. Explain the VT moves, transaction cost, and 7.80% annual return threshold.
- Show the mismatched-date failure and the issuer cap versus configured-universe distinction.
- Show the AI response guard, locked run evidence, and cold-start command.

## Video 3 · Committee presentation · up to 8 minutes

- Start on the running app and deliver the opening disclosures over the live view.
- Show where retaining VT wins and where funding PEP wins in scenario dollars. Explain why the eligible universe and missing mandate evidence still block a trade.
- Present the trade decision and system adoption decision, what would reverse each, and what the prototype can establish.

## Before recording

Open the [local app](http://127.0.0.1:8765/), [validation record](docs/validation-and-ai-use.md), [locked raw output](locked-9-percent-output.json), and [memo](docs/decision-memo.md). Start the app from the README if needed. Keep the PowerShell window with the Purdue key entry off camera. Record with your face visible. Use these as drafts and verify the statements of ownership before reading them. The timings are rehearsal targets. Index the actual recordings afterward.

## Video 1 script · Building and checking the system with AI

Target 3–4 minutes. Limit 6 minutes.

**Opening · face on camera**

“I’m Oladapo Olaniyan. I used OpenAI Codex to help connect and test my two earlier projects. I used Purdue GenAI Studio’s GPT-OSS 120B model to propose a monitoring check. I’m responsible for the analysis and decision. This is a course simulation for education, not investment advice.”

**Show the app and the two project sources**

“The question was what a PepsiCo downside valuation means for a foundation reserve. I reused my Project 1 cash-flow valuation and the Project 2 Meridian reserve optimizer. I sent the value per share through the historical-price check so the app could turn a company shock into a portfolio dollar impact. I compared keeping the global equity fund VT with shifting a small slice of it to PepsiCo.”

**Show the saved prompt and the real response**

“I asked Purdue GenAI for one downside mechanism, an exact quote from the scenario, and a way to test the mechanism. It chose margin compression. The app could verify the quote and match it to the margin monitoring topic. The model went further and said a flat or rising quarterly margin would falsify the compression story. I challenged that step. Higher prices or productivity might offset input-cost pressure. I’d ask for comparable-period margins and a bridge explaining pricing, mix, costs and productivity before deciding what changed.”

**Show the prediction commit, then the result**

“For the locked experiment, I chose to increase the hypothetical position from two to nine percent, funded from VT. Here are my original expectations in the commit created before the run. I expected the cap check to pass and the low-case loss to be smaller. After running, I saw that both expectations were wrong. Nine exceeds the eight-percent cap, and the low-case dollar loss got larger because more of the portfolio was exposed to the same relative price shock. The favorable case also produced a larger modeled gain. My initial instinct was to invest if valuation improved. The larger loss and cap failure are why the resulting recommendation is to keep PepsiCo on watch.”

## Video 2 script · Technical overview

Target 4–6 minutes. Limit 10 minutes.

**Opening · face on camera**

“I’m Oladapo Olaniyan. OpenAI Codex assisted with implementation and tests. Purdue GenAI Studio’s GPT-OSS 120B model proposed a monitoring check. I’m responsible for the analysis and decision. This is for education, not investment advice.”

**Show README, the baseline, and source paths**

“A reviewer can run the Python web app from the README. The loader takes the October 5, 2026 Project 1 valuation output and reconciles its dollar price and date with the source register. It displays a fingerprint of the valuation snapshot. The Project 2 optimizer supplies the portfolio weights. The baseline is 52 percent VT, 40 percent LQD and 8 percent IEF.”

**Show the matched table**

“For each row, the same VT return applies to both alternatives. The only difference is that the funded portfolio reallocates two percentage points from VT to PEP and pays an assumed 25 basis points on the amount reallocated. In the low case the matched difference is about negative 393 thousand dollars. In the high case it is positive 404 thousand dollars. Those VT moves are illustrative. The 7.80 percent figure is the annual expected return the proposed sleeve needs to clear the hurdle before incremental annual costs. The price shock is an instantaneous scenario and cannot supply that return estimate.”

**Show tests, guard and the highest-risk changed-input result**

“The cross-component test provides a mismatched reference date and confirms that the portfolio decision is blocked. The AI guard requires a valid source, matching quote and matching topic. A quote about volume cannot justify selecting gross margin. Even a response that passes those checks still needs review of its reasoning. The locked nine-percent run failed the issuer cap. It also preserves the configured-universe blocker and the unverified liquidity and look-through checks. The five automated tests and the saved JSON give a reviewer independent ways to reproduce the baseline and inspect the failure conditions.”

## Video 3 script · Committee recommendation

Target 3–4 minutes. Limit 8 minutes. **Begin with the live app already visible and your face on camera.**

“I’m Oladapo Olaniyan. OpenAI Codex assisted with implementation and validation. Purdue GenAI Studio’s GPT-OSS 120B model proposed a gross-margin monitoring check. I’m responsible for the analysis and recommendation. This is a course simulation for education, not investment advice.”

**Point to the allocation and the matched cases**

Say that the three Project 1 values are dated historical scenarios. State your own acceptance or any qualification after independently reviewing the assumptions.

“I recommend retaining the modeled Meridian baseline and keeping PepsiCo on watch. If we funded a two-percent stake from VT, the low matched case would leave the reserve about 393 thousand dollars worse off than retaining VT. The high case would leave it about 404 thousand dollars better off. These scenarios establish the size of a possible trade-off under the stated assumptions. They do not estimate the probability of either outcome.”

**Point to candidate mandate evidence**

“The configured universe has no direct PepsiCo sleeve. A two-percent direct position clears the standalone issuer limit, but we still need look-through concentration, annual return, liquidity and volatility evidence. At nine percent the direct issuer limit also fails, and the low-case relative loss grows to about 1.77 million dollars. I’d reconsider the investment if valuation improves enough to justify another review and the committee clears the eligibility, mandate and downside requirements.”

**Show AI evidence and close with system recommendation**

“I recommend deferring approval of this system for decision use. The app can reproduce historical scenario exposure and identify missing evidence. Before approving it for an allocation decision, I’d ask for current reconciled valuation inputs, a supported estimate of the funded candidate’s risk and return, and a gross-margin bridge to evaluate the AI’s proposed monitoring claim. My request today is to keep the baseline and use this app to guide that evidence review.”

## After recording

Upload each video to YouTube as Unlisted or Public and enable transcripts. Review captions for PEP, VT, LQD, IEF, the issuer cap and the dollar figures. Save or link the corrected transcripts. Fill the manifest with each title, duration, URL and actual evidence timestamps. Verify the video links and repository access in a reviewer view before attaching the [memo](docs/decision-memo.md), [validation record](docs/validation-and-ai-use.md), [launch-post draft](docs/launch-post.md), and [manifest](manifest.md) in Brightspace.
