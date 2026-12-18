# INTERVIEWACE Demo and Quiz Guide

Use invented sample content only. The Streamlit Cloud deployment and its
single-owner privacy setting have not been verified. Rehearse locally until
owner-only access is confirmed; do not describe the app as live or publicly
deployed before then.

## Before the demo

- Start the app using the local setup in [README.md](../README.md).
- Confirm Gemini responses work without showing or sharing the API key.
- Use only the sample questions and answers below. Do not enter real candidate
  details.
- Refresh the app before recording to start with a clean visible screen.
- If Gemini is unavailable, state that the app may show a demo fallback or a
  service error; do not present fallback text as AI-generated feedback.
- Voice recording uses browser speech recognition. If **Speak Answer** is
  selected, allow microphone access when prompted. Supported browsers send the
  transcript to the answer text field. Unsupported browsers or denied
  microphone access must use the text field fallback.

## Five-minute walkthrough

| Time | Demo step |
| --- | --- |
| 0:00–0:30 | Introduce InterviewAce as a mock-interview practice app. Show the job-role, interview-round, answer-method, and question-count controls. |
| 0:30–1:15 | Choose a sample role such as **Software Engineer**, select a technical round and **Type Answer**, then start the interview. Show the generated or demo question list. |
| 1:15–2:00 | Demonstrate navigation through at least one sample answer using **Previous Question** or **Next Question**. Explain that the text answer is saved automatically in the current interview state. |
| 2:00–2:30 | Select **End Interview** and show the results dashboard, overall score, and per-question feedback. If Gemini is unavailable, identify demo placeholders clearly. |
| 2:30–3:30 | In the sidebar, start or select a **Technical** chat session. Ask the sample polymorphism question and show the answer and any returned study-guide sources. |
| 3:30–4:15 | Use **Saved sessions** to switch sessions and show that chat history reloads. If no earlier session exists, start a session and send a second message before switching. |
| 4:15–5:00 | In **Evaluate an interview answer**, enter the sample question and answer below, select **Evaluate answer**, then **Save report** after a session exists. Show the report ID only after the success message appears. |

Sample practice answer:

- Question: “Explain polymorphism in object-oriented programming.”
- Answer: “Polymorphism lets one interface represent different underlying
  forms. In a shared inheritance hierarchy, subclasses can implement the
  same method differently.”

Sample chat question:

- “Explain polymorphism in object-oriented programming.”

Sample evaluation input:

- Question: “What is polymorphism?”
- Answer: “It lets one interface represent different underlying forms. For
  example, subclasses can provide their own implementation of a shared
  method.”

## Demo backup plan

- If question generation is unavailable, wait for the visible demo-warning
  message and explain that the app uses curated demo questions instead of
  claiming that Gemini generated them.
- If chat generation is unavailable, show the visible error or demo fallback
  and explain that no answer or source should be described as successful AI
  output until the app returns one.
- If no saved session exists, create one from the sidebar before asking a chat
  question or saving a report.
- If browser speech recognition is unavailable or microphone access is denied,
  use the text field instead and state that this browser is using the fallback.
- Do not promise a specific score, AI response, deployment status, or voice
  feature. The app is the source of truth.

## Per-member code explanation checklist

Each member should explain their area in their own words, trace one user action
to the function that handles it, and answer the check question without showing
secrets.

### Y.Thanuja — Streamlit interface

Files: `app.py`

- [ ] Explain the practice-by-job-role form and how one interview answer is
  stored under each question index.
- [ ] Trace **End Interview** through `evaluate_interview_answers()` and the
  results dashboard.
- [ ] Trace a new chat message from the Streamlit chat input through the
  backend call to the displayed answer.
- [ ] Explain how the saved-session selector loads messages and how evaluation
  and report controls update the screen.
- [ ] Check question: Which Streamlit session-state values keep the active
  interview, active chat session, and messages
  visible across Streamlit reruns?

### S.Roshni — AI client and backend

Files: `ai.py`, `backend.py`

- [ ] Explain how `generate_job_questions_with_source()` selects Gemini
  questions or clearly labeled demo questions.
- [ ] Explain how document search and context formatting feed an interview
  question to Gemini.
- [ ] Describe how system instructions constrain answers and how
  Gemini service errors are surfaced to the UI.
- [ ] Explain why `evaluate_interview_answers()` separates AI and demo
  evaluation sources.
- [ ] Check question: How does the app avoid claiming a report was saved
  before the database returns a valid report ID?

### V.Keerthana — Database and API

Files: `db.py`, `api.py`

- [ ] Show how session messages and reports are saved with parameterized SQL.
- [ ] Explain the `/health`, `/chat`, `/reports`, and session-history API
  routes, including when a session bearer token is required.
- [ ] Check question: Why does the API store a session-token hash instead of
  the original token?

## Team quiz

Answer these questions after the demo:

1. What happens before the app asks Gemini to answer a chat question?
2. Why can an interview use demo questions or demo feedback even when the UI
   looks fully active?
3. What information is kept in Streamlit session state during a job interview?
4. How does the app switch between saved chat sessions?
5. Which SQL values must be passed as parameters instead of inserted directly
   into SQL text?
6. What status does the `/reports` API return when a report is created?
7. Why should API keys and the local SQLite database not be committed?
8. How does the UI distinguish a Gemini evaluation from a demo placeholder?
9. Why does the report control require an active session?
10. When should a speaker demonstrate the text-field fallback instead of
    browser voice recording?

## Screenshot placeholders

- **Practice interview:** Add a current screenshot showing role, round, answer
  method, question navigation, or the results dashboard.
- **Chat and history:** Add a current screenshot showing the chat and saved
  session selector.
- **Evaluation and report:** Add a current screenshot showing the returned
  score, feedback, and saved report ID.

These are placeholders, not captured screenshots. Replace them only with
current screenshots that contain no real personal data, API keys, or other
secrets.
