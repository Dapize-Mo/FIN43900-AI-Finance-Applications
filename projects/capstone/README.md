# Meridian Reserve Committee Review

**Analyst and author** — Oladapo Olaniyan

**AI use** — OpenAI Codex (`gpt-6.2-sol`) assisted with design, implementation, baseline checks, and draft documentation. Claude (`claude-sonnet-5-5`, `claude-opus-5-5`) assisted with fixes to the app and recording pages, video scripts, captions, transcripts, the manifest, and a final audit with corrections. Purdue GenAI Studio's `gpt-oss:120b` proposed the gross-margin monitoring check documented in the validation record.

**Ownership and educational use** — The analysis and the decision are mine (Oladapo Olaniyan). This course simulation is for education and provides no investment advice.

## Run the app

Get the repository; the capstone is on the default `main` branch:

```text
git clone https://github.com/Dapize-Mo/FIN43900-AI-Finance-Applications.git
cd FIN43900-AI-Finance-Applications
```

From the repository root with Python 3.10 or later. Use a terminal: PowerShell on Windows, Terminal on Mac. On Windows, if `python` is not recognized, type `py` in its place in every command below (for example `py -m pip install …`).

```text
python -m pip install -r projects/capstone/requirements.txt
python projects/capstone/app.py
```

Open [Meridian Reserve Committee Review](http://127.0.0.1:8765/). Press Ctrl+C to stop. Retain the repository layout because the app reads the Project 1 valuation snapshot and imports the Project 2 optimizer and mandate.

Close any earlier copy of the app before starting a new one. On Windows a second copy can start on the same port without an error.

Use the literal `127.0.0.1:8765` URL. The local app checks the host and returns 404 for the `localhost` alias.

```text
python projects/capstone/decision.py
python -m unittest discover -s projects/capstone -p "test_*.py"
```

Recording views are at `/recording/1`, `/recording/2` and `/recording/3`. The server is threaded because an idle browser connection stalled the single-threaded version. All six tests pass, including the trading-cost stress.

## Evidence review

Set `GENAI_API_KEY` and `GENAI_MODEL` in the launch process environment using an authorized [Purdue GenAI Studio account and model](https://docs.rcac.purdue.edu/services/genai/api/). In the app, select **Run Purdue GenAI review** and retain the exact prompt, raw response, model ID, interaction date, and analyst disposition. The request sends only two Project 1 scenario narratives. The manual route accepts the raw model response against the same prompt and guard when the API route fails. Record why the manual route was used. Keep API keys out of Git and browser form fields.

[.env.example](.env.example) lists the variable names. Set them in the launch shell. The app reads the process environment.

The AI proposes a monitoring check grounded in the historical downside narrative. The guard requires a matching source ID, quote, and monitoring topic. The topic determines whether the app requests comparable volumes, margin reconciliation, or working-capital turnover for committee review. The analyst verifies the interpretation and proposed falsification check. Missing or unsupported evidence leaves decision-use approval deferred.

The app includes a historical isolated shock and matched VT-versus-PEP comparisons with explicit funding costs. It displays the candidate's annual return hurdle separately from the instantaneous scenario shocks.

## Review materials

- [Decision memo](docs/decision-memo.md)
- [Validation and AI-use record](docs/validation-and-ai-use.md)
- [Launch-post draft](docs/launch-post.md)
- [Submission manifest](manifest.md)
