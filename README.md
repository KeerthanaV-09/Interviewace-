# INTERVIEWACE

INTERVIEWACE is an AI-powered mock interview platform for college students, job seekers, and fresh graduates.

## Requirements

- Python 3.11 or newer
- A Gemini API key for AI responses

## Run locally

1. Clone the repository and open its folder in PowerShell.
2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install the project dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Gemini API key:

   ```text
   GEMINI_API_KEY=your-gemini-api-key
   ```

   Replace the placeholder with your own key. Do not commit `.env`. The app
   uses `gemini-4-hydrogen` by default; set `GEMINI_MODEL` in `.env` only if you
   need a different supported model.

5. Start the Streamlit app:

   ```powershell
   streamlit run app.py
   ```

The optional FastAPI service can be started with:

```powershell
python -m uvicorn api:app --reload
```

Its interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## Current UI

The Streamlit app includes an interview chat, a saved-session selector, answer
evaluation, and report saving. The placeholders below describe the current
screens; they are not captured screenshots.

| Screen | Screenshot placeholder |
| --- | --- |
| Chat and saved sessions | `[Screenshot placeholder: chat with session history]` |
| Evaluation and report | `[Screenshot placeholder: score, feedback, and report ID]` |

See the [demo flow](docs/DEMO.md) for a short walkthrough using invented sample
content.

## Deploy to Streamlit Community Cloud

1. Push the application source, `requirements.txt`, and interview documents to a
   GitHub repository. Do not push `.env`, API keys, or a local SQLite database.
2. In Streamlit Community Cloud, create an app and select the repository,
   branch, and `app.py` as the main file.
3. Keep the app private and grant access only to its single owner. The app uses
   one shared SQLite database for saved sessions, so do not make it public or
   invite other viewers.
4. Open the app's settings and add the key under **Secrets** using TOML syntax:

   ```toml
   GEMINI_API_KEY = "your-gemini-api-key"
   ```

5. Save the settings and deploy or reboot the app. Streamlit Cloud provides
   this value through `st.secrets`; do not put it in source code or a committed
   configuration file.

## Verify secret and local-data ignores

From the repository root, run:

```powershell
git check-ignore -v .env .streamlit/secrets.toml interviewace.db .venv/
```

Git should report an ignore rule for each path. `requirements.txt` contains the
runtime dependencies used for both local installation and cloud deployment.

## Project documents

- [Software Requirements Specification](docs/SRS.md)
- [Build prompts](docs/BUILD_PROMPTS.md)
- [Demo flow](docs/DEMO.md)
