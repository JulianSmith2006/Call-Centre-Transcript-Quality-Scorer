# AI-51 — Call Centre Transcript Quality Scorer

A Streamlit mini-project that reads customer call transcripts from CSV, calculates agent-level operational metrics with pandas, and uses the Groq API to produce a three-point summary, a five-item quality checklist, and one coaching tip per selected call.

## Features

- CSV upload, preview, and required-column validation.
- Pandas calculations for call count, average duration, and resolution rate per agent.
- Groq-generated summary: issue, action, outcome.
- Checklist: greeting, verification, empathy, resolution, closing.
- Evidence rule: a checklist item can remain `Yes` only if its quoted evidence is an exact substring of the PII-masked transcript. Python validates the quote.
- One constructive coaching tip per call.
- Basic masking of common email, phone/number, card-like number, and street-address patterns before sending transcript text to Groq.
- API key loaded from local `.env` or Streamlit secrets; never hardcode it.

## Dataset

`data/call_transcripts.csv` contains 40 synthetic sample calls. Required columns:

`call_id, agent_id, call_date, duration_sec, transcript, resolved`

All records are fictional and intended for demonstration. Do not upload real personal or confidential call data.

## Requirements

- Python 3.10 or newer
- Groq API key
- Internet connection for the Groq API

## Run locally (Windows / VS Code)

1. Install Python from https://www.python.org/downloads/windows/ and tick **Add Python to PATH** during installation.
2. Open this project folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

5. Activate it:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt terminal and run:

   ```cmd
   .venv\Scripts\activate.bat
   ```

6. Install packages:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Copy `.env.example` to `.env`. Put your own key after `GROQ_API_KEY=`. Do not share the key or commit `.env`.
8. Start the app:

   ```bash
   streamlit run app.py
   ```

9. In the browser, upload `data/call_transcripts.csv`, select a call, and click **Analyse selected call**.

## Groq model

The app defaults to `llama-3.3-70b-versatile`. You can set `GROQ_MODEL` in `.env` or enter a model name in the sidebar. If the model is unavailable for your Groq account, select a currently available model from your Groq console and update the value.

## Streamlit Community Cloud deployment

1. Push the project to a GitHub repository. Ensure `.env` is not committed.
2. In Streamlit Community Cloud, create an app from that repository and set the main file path to `app.py`.
3. Open the app's **Secrets** settings and add:

   ```toml
   GROQ_API_KEY = "your_real_key"
   GROQ_MODEL = "llama-3.3-70b-versatile"
   ```

4. Deploy and test using the sample CSV.

## AI workflow

1. User uploads a CSV.
2. Pandas validates the schema and computes agent-level metrics.
3. User selects one call.
4. The app masks common PII patterns in that transcript and sends only that selected transcript plus the required prompt instructions to Groq.
5. Groq returns JSON containing three summary points, five checklist results with evidence quotes, and one coaching tip.
6. Python checks each evidence quote with an exact string match. A `Yes` without an exact quote becomes `No`.
7. Streamlit displays the call-level result.

## Responsible AI and limitations

- Use synthetic or appropriately authorised, anonymised data only.
- Basic regex masking is not a guarantee that all personal data is removed. Review transcripts before upload and do not use real confidential information for this training project.
- Scores are intended to support coaching only, not disciplinary decisions.
- AI summaries and tips can be wrong; a human reviewer should verify them.
- `test-log.md` is a test template. Run the tests and record actual results before submission.

## Submission checklist

- [ ] `app.py` and `requirements.txt`
- [ ] Sample CSV in `data/`
- [ ] All prompts in `prompts/`
- [ ] `.env.example` with no secret
- [ ] `.env` excluded from Git
- [ ] At least 10 tests recorded honestly in `test-log.md`
- [ ] One prompt change and re-test documented
- [ ] GitHub repository and live deployment link added here
