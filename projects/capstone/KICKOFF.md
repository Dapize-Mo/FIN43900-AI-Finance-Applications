# FIN 43900 Capstone Kickoff

**Student analyst** — Oladapo Olaniyan  
**Working date** — December 2, 2026  
**Assignment** — Integrated Financial Analysis System, 400 points, due December 10 at 11:59 p.m. as displayed in Brightspace.

## Proposed committee decision

Should the Meridian Foundation Reserve authorize a separately defined PepsiCo (PEP) allocation, keep it on watch, or rule it out under the current mandate? The committee must also decide whether to approve, revise, defer, or reject the system for decision use. The PEP allocation is a proposed case extension. First verify whether single-name exposure is permitted and what allocation, funding source, horizon, and risk limits the committee would accept.

Use the [Project 2 portfolio app](../project-2/README.md) as the base and connect the [Project 1 PepsiCo valuation](../project-1/README.md). Pass the dated downside equity value per diluted share and same-date reference price into a PEP-specific stress scenario. The price decline from the reference price to the downside value, multiplied by the proposed funded position weight, gives the direct impact on portfolio value before accounting for the displaced holding. Compare the funded scenario against the existing portfolio and rerun relevant mandate checks. Verify the data dates and the price convention before using either input. Keep a missing or stale valuation visible and block an allocation recommendation until the issue is resolved.

## Build and validate

1. Trace the Project 1 output to its source inputs and identify the Project 2 scenario and mandate interfaces. Agree on the committee question and mandate boundary before implementing the allocation.
2. Wire the valuation downside into one visible allocation decision and record the Edition A and B comparison for the student's own use. Record the inputs, units, as-of dates, source paths, and calculation. Add a known-answer calculation and a cross-component test where attractive valuation conflicts with the mandate, or a missing valuation blocks sizing.
3. Use Purdue GenAI Studio to extract and interpret scenario-relevant operating risks from supplied evidence. Use the extracted evidence in the committee review gate. Require exact supporting excerpts and valid source IDs, surface unsupported claims for review, and document one actual correction or rejection. If the API fails, preserve the exact prompt, pasted response, and validation under the brief's manual protocol.
4. Select a material input change once the baseline and test path are established. Oladapo writes the AI-off prediction and expected decision effect and commits it to GitHub before the changed-input run. Record exact inputs, actual outputs and decision effect, and explain any divergence after the run.
5. Cold-run the app from the README and verify that the decision, source trail, failure state, and submission links are visible to the reviewer.

## Submission checklist

- Runnable Python web app, README, dependency instructions, and reproducible visible output in GitHub. Identify the generative-AI file and function in the manifest.
- Markdown decision memo, validation and AI-use record including the locked test, and approximately 800-word launch-post draft. Attach the required Markdown files in Brightspace. Keep Editions A and B for comparison.
- Three face-on-camera YouTube videos with transcripts or captions and accessible links. AI build process up to 6 minutes, technical overview up to 10 minutes, and committee presentation up to 8 minutes with a live opening demo.
- Open the README, memo, each video, and launch-post draft with the AI-use and ownership/educational statements. Record exact tools and material uses as they occur.
- Verify the manifest against the final evidence and use stable GitHub links for repository items and YouTube links for videos.

## Course sources

- [Brightspace assignment and analytic rubric](https://purdue.brightspace.com/d2l/lms/dropbox/user/folder_submit_files.d2l?ou=1636012&db=1581850), checked December 2, 2026.
- [Official capstone brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/ba2bc0d7a946889a39fd5af02a8beca31020bfc4/projects/capstone-integrated-financial-analysis-system.md), checked December 2, 2026.
