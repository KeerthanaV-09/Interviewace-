# INTERVIEWACE Demo and Quiz Guide

Use invented sample content only. The Streamlit Cloud deployment and its
single-owner privacy setting have not been verified. Rehearse locally until
owner-only access is confirmed; do not describe the app as live or publicly
deployed before then.

## Before the demo

- Start the app using the local setup in [README.md](../README.md).
- Confirm Gemini responses work without showing or sharing the API key.
- Use only the sample question and answer below. Do not enter real candidate
  details.

## Five-minute walkthrough

| Time | Demo step |
| --- | --- |
| 0:00–0:30 | Introduce InterviewAce as a mock-interview practice app. Show the Technical/HR mode selector. |
| 0:30–1:30 | Start a **Technical** session. Ask: “Explain polymorphism in object-oriented programming.” Show the answer and any study-guide sources returned. |
| 1:30–2:15 | Ask one follow-up, then use **Saved sessions** to return to the first session and show its messages reload. |
| 2:15–3:30 | In **Evaluate an interview answer**, enter the sample question and answer below; select **Evaluate answer** and show the score and feedback returned. |
| 3:30–4:15 | Select **Save report**. Show the report ID only after the app confirms the save. |
| 4:15–5:00 | Summarize the chat, history, evaluation, and report flow. Do not promise a particular score or AI response. |

Sample evaluation input:

- Question: “What is polymorphism?”
- Answer: “It lets one interface represent different underlying forms. For
  example, subclasses can provide their own implementation of a shared
  method.”

## Per-member code explanation checklist

Each member should explain their area in their own words, trace one user action
to the function that handles it, and answer the check question without showing
secrets.

### Y.Thanuja — Streamlit interface

Files: `app.py`

- [ ] Trace a new chat message from the Streamlit chat input through the
  backend call to the displayed answer.
- [ ] Explain how the saved-session selector loads messages and how evaluation
  and report controls update the screen.
- [ ] Check question: Which state values keep the active session and messages
  visible across Streamlit reruns?

### S.Roshni — AI client and backend

Files: `ai.py`, `backend.py`

- [ ] Explain how document search and context formatting feed an interview
  question to Gemini.
- [ ] Describe how system instructions constrain the assistant and how
  Gemini service errors are surfaced to the UI.
- [ ] Check question: How does the backend validate a requested report and
  avoid claiming it was saved before the database confirms success?

### V.Keerthana — Database and API

Files: `db.py`, `api.py`

- [ ] Show how session messages and reports are saved with parameterized SQL.
- [ ] Explain the `/health`, `/chat`, `/reports`, and session-history API
  routes, including when a session bearer token is required.
- [ ] Check question: Why does the API store a session-token hash instead of
  the original token?

## Screenshot placeholders

- **Chat and history:** Add a current screenshot showing the chat and saved
  session selector.
- **Evaluation and report:** Add a current screenshot showing the returned
  score, feedback, and saved report ID.

These are placeholders, not captured screenshots. Replace them only with
current screenshots that contain no real personal data, API keys, or other
secrets.
