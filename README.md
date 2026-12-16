# INTERVIEWACE

INTERVIEWACE is an AI-powered mock interview platform for college students, job seekers, and fresh graduates.

## Requirements

- Python 3.11 or newer
- A Gemini API key

## Setup

1. Clone the repository.
2. Create a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Create `.env` from `.env.example` and enter a Gemini API key:

   ```text
   GEMINI_API_KEY=your-key-here
   ```

## Run

The Streamlit application will run with:

```powershell
streamlit run app.py
```

FastAPI will run with:

```powershell
python -m uvicorn api:app --reload
```

## Test setup

- Confirm the README is visible in the repository.
- Confirm `.env` is listed by Git as ignored:

  ```powershell
  git check-ignore .env
  ```

- Confirm `.env.example` contains a placeholder and no real key.

## Project documents

- [Software Requirements Specification](docs/SRS.md)
- [Build prompts](docs/BUILD_PROMPTS.md)
