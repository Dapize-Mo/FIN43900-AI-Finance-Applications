# Capstone submission manifest · Oladapo Olaniyan

The written evidence links point to the `main` branch, which holds the final December 10, 2026 version; the locked prediction keeps its own earlier commit. The three videos were re-recorded and uploaded on December 10, 2026 after my Project 2 feedback. Video URLs, durations, timestamp indices and corrected transcripts are recorded below.

| Item | Repository path or status |
| --- | --- |
| 1. Repository and reviewer access | [Capstone on `main`](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/tree/main/projects/capstone). The repository is public. On December 9, 2026 a friend outside the course ran it from a clean clone of `main` using only the README (see the validation record). |
| 2. Research evolution | Course architecture exempts the capstone. Editions A and B are personal records. |
| 3. Decision memo | [Decision memo](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/docs/decision-memo.md) |
| 4. Validation and AI use | [Validation and AI-use record](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/docs/validation-and-ai-use.md), [locked run output](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/locked-9-percent-output.json) |
| 5. Runnable repository evidence | [Run instructions](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/README.md), [app](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/app.py), [baseline output](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/baseline-output.json) |
| 6. Video 1 · AI build process · ≤6:00 | [YouTube (unlisted)](https://youtu.be/aNy4-h-atMw) · 3:42 · timestamps in the index below |
| 7. Video 1 transcript | [Corrected transcript](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/docs/transcript-video-1.txt). Same text as the English captions on the [video](https://youtu.be/aNy4-h-atMw). |
| 8. Video 2 · Technical overview · ≤10:00 | [YouTube (unlisted)](https://youtu.be/sH6ddRdDzdo) · 5:11 · timestamps in the index below |
| 9. Video 2 transcript | [Corrected transcript](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/docs/transcript-video-2.txt). Same text as the English captions on the [video](https://youtu.be/sH6ddRdDzdo). |
| 10. Video 3 · Committee presentation · ≤8:00 | [YouTube (unlisted)](https://youtu.be/v2SkYq3pZf0) · 3:14 · timestamps in the index below. Opens on the running app. |
| 11. Video 3 transcript | [Corrected transcript](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/docs/transcript-video-3.txt). Same text as the English captions on the [video](https://youtu.be/v2SkYq3pZf0). |
| 12. Deployed output · optional | App runs locally via the README. |
| 13. Launch-post draft | [Launch-post draft](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/docs/launch-post.md) |
| 14. Load-bearing AI | [evidence.py](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/evidence.py) · `request_review()` and `validate_review()`. [Live response and challenge](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/docs/validation-and-ai-use.md#live-ai-review-record--december-2-2026). |

Attach the final Markdown documents and manifest in the Brightspace assignment. Verify all links with reviewer access, retain the submission receipt, and keep the personal Edition A/B comparison with the working records.

## Video evidence index

| Video | Title and duration | Evidence timestamps |
| --- | --- | --- |
| 1 | How I Built It with AI · 3:42 | 0:03 opening disclosures · 0:32 question and reused projects · 0:54 exact AI prompt · 1:14 saved Purdue response · 1:36 challenge, margin bridge and 10-Q check · 2:14 two-system comparison (Codex and Claude) · 2:52 locked 9% prediction and result · 3:13 reflection on AI use and decision |
| 2 | Technical overview · 5:11 | 0:04 opening disclosures · 0:22 README run instructions · 0:34 live test run, six tests pass · 1:12 input sources and date check · 1:36 valuation fingerprint · 1:51 baseline and isolated downside · 2:21 matched calculation and low/high cases · 3:00 trading-cost stress · 3:46 return hurdle · 4:09 issuer cap vs configured universe · 4:29 input and AI-guard tests · 4:45 locked 9% run and system limitation |
| 3 | Committee presentation · 3:14 | 0:03 live app and opening disclosures · 0:22 committee ask · 0:41 matched low and high cases · 1:06 live comparison and mandate evidence · 1:36 0.4 bp cushion and cost risk · 2:10 numeric reversal trigger (7.8% / 8.05%) · 2:42 independent reproduction and system recommendation · 3:03 close |

## Corrections to spoken statements

The videos are kept as recorded; the transcripts match what I said. Three spoken lines are less precise than the written record, which governs:

- **Video 1, about 2:52.** I say Codex was "only recording my answers" for the locked prediction. The complete account is in the [Locked Changed-Input Record](https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications/blob/main/projects/capstone/docs/validation-and-ai-use.md#locked-changed-input-record): Codex also suggested scenario options and asked follow-up questions, then transcribed my answers verbatim.
- **Video 1, about 3:25, and Video 3, about 1:45.** I say the baseline clears the hurdle "only at zero trading cost." Precisely, the 6.504% baseline absorbs at most 0.4 bp of annual cost drag before it falls below 6.50%; the 5 bp stress result is unchanged.
- **Video 3, about 2:34.** I say "8 dollars" and correct it on camera to 8%.

## Frozen-file checklist

| Frozen item | State |
| --- | --- |
| My prediction | Frozen before the run at commit `faf0ea0cfc3091eb9aa252e36a94125ebfb86f74`. Made with disclosed Codex help. |
| 2% and 9% outputs (`baseline-output.json`, `locked-9-percent-output.json`) | Unchanged since the December 2 experiment; reproduced December 4. |
| Videos 1–3 | Re-recorded and published, unlisted, December 10, 2026, with English captions uploaded from the transcript files. The December 4 versions were deleted. |
| Transcripts 1–3 | Same text as the captions uploaded December 10. |
| README, decision memo, validation record, launch post, manifest | Final version is on `main` as of the Brightspace resubmission. |
