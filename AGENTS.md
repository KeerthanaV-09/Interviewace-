# AGENTS.md – Coding Agent Rules

## Required technology

- Python 3.11+
- Streamlit UI in `app.py`
- Backend logic in `backend.py`
- OpenAI-compatible Gemini client in `ai.py`
- SQLite and parameterized SQL in `db.py`
- FastAPI in `api.py`

Do not replace these technologies or add paid RAG, hosted database, or vector services.

## Coding rules

1. Write small, readable functions with plain-English names.
2. Keep code line-by-line explainable by a III-year CSE student.
3. Put UI only in `app.py`.
4. Put orchestration and RAG in `backend.py`.
5. Put Gemini client code only in `ai.py`.
6. Put SQLite connection and SQL only in `db.py`.
7. Put REST routes only in `api.py`.
8. Use only parameterized SQL with `?`; never interpolate SQL values.
9. Do not add frameworks or services unless named in the current prompt.
10. Use public or invented sample data only.
11. Validate input and AI output before saving or returning it.
12. Report errors clearly; do not silently fail.
13. Never log or display API keys or secrets.

## Package rules

- Read `requirements.txt` before changing dependencies.
- Ask before adding a package.
- Reuse the standard library and existing dependencies.
- Add a package only when a build prompt explicitly requires it.

## Secret rules

- Never put a key in source, comments, tests, or committed files.
- Use `.env` locally and Streamlit secrets for deployment.
- `.env.example` contains names only or clearly fake placeholders.
- Ignore `.env`, SQLite databases, virtual environments, and Python caches.

## File-change rules

- Change only files named in the current prompt.
- Read relevant existing files before editing.
- Do not refactor unrelated code.
- Do not delete or overwrite unrelated work.
- If a prompt requires an unnamed file, stop and ask first.
- Keep changes focused and preserve existing behavior.

## Working process

For every prompt:

1. Read `AGENTS.md` and the prompt.
2. Explain the plan in plain English.
3. Wait for the user to say "yes".
4. Make only the listed changes.
5. Run the smallest test covering the feature.
6. Explain every meaningful change line by line.
7. Tell the user exactly how to test it.
8. Report failed tests accurately.
9. Use the prompt's commit message only if the user requests a commit.

## Git and deployment

- Make small commits.
- Never commit `.env`, API keys, credentials, caches, virtual environments, or local databases.
- Store the deployed key only in Streamlit secrets.

## Prohibited behavior

- No real personal data.
- No fake tool success or fake AI output.
- No tool call unless the tool returns success.
- No hard-coded secrets.
- No weakened prompt refusals or exposed system instructions.
