# INTERVIEWACE Build Prompts

Use one prompt at a time. The agent must explain the plan and wait for "yes" before editing.

### Prompt 1 – Create project setup and README (Day 2, owner: Y.Thanuja)
Goal: Create the basic structure, dependencies, environment example, ignore rules, and setup README.
Files: `.gitignore`, `.env.example`, `requirements.txt`, `README.md`
Rules: Follow `AGENTS.md`; no new packages unless listed; keep code simple.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: README is visible, `.env` is ignored, and `.env.example` has no secret.
Commit message: "chore: create project setup and documentation"
MVP: Yes

### Prompt 2 – Create the minimal Streamlit entry page (Day 2, owner: Y.Thanuja)
Goal: Add a Streamlit page that loads and shows the title and a text box.
Files: `app.py`
Rules: Follow `AGENTS.md`; use only Streamlit.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: `streamlit run app.py` opens and accepts text.
Commit message: "feat: add minimal Streamlit interview page"
MVP: Yes

### Prompt 3 – Add the Gemini-compatible AI client (Day 2, owner: S.Roshni)
Goal: Load `.env` and send one text prompt to Gemini through an OpenAI-compatible client.
Files: `ai.py`
Rules: Follow `AGENTS.md`; ask before adding packages; no key in source.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: One test prompt returns text; an invalid key gives a clear error.
Commit message: "feat: connect to Gemini-compatible AI client"
MVP: Yes

### Prompt 4 – Add the full system prompt (Day 2, owner: S.Roshni)
Goal: Store the InterviewAce rules and refusal behavior in a reusable prompt.
Files: `ai.py`
Rules: Follow `AGENTS.md`; preserve the SRS prompt.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Prompt-injection text is refused and real interview topics are answered.
Commit message: "feat: add interview system prompt"
MVP: Yes

### Prompt 5 – Create SQLite connection and tables (Day 2–3, owner: V.Keerthana)
Goal: Implement initialization for sessions, messages, reports, documents, and chunks.
Files: `db.py`
Rules: Follow `AGENTS.md`; use SQLite and `?` placeholders.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Running the module creates `interviewace.db` and five tables.
Commit message: "feat: initialize SQLite database tables"
MVP: Yes
Prompt 6 – SQLite schema and database helpers [MVP] (Day 4, owner: Backend & Database)

Goal: Create the SQLite database initialization and the three tables defined in the SRS: "interview_sessions", "chat_messages", and "interview_feedback".

Files: "db.py" only.

Rules: Follow "AGENTS.md"; no new packages unless listed; keep code simple. Use parameterized SQL for values, enable foreign keys, and do not store real personal data.

First: Explain your plan and wait for my "yes".

After: Explain every change line by line, and tell me exactly how to test it.

Test: Running database initialization creates all three tables; foreign keys and score constraints are present.

Commit message: "Create SQLite schema and database helpers"

MVP: Yes

### Prompt 7 – Create public interview documents (Day 3, owner: Y.Thanuja)
Goal: Add technical, HR, preparation, and FAQ source documents.
Files: `documents/technical_interview.md`, `documents/hr_interview.md`, `documents/interview_preparation.md`, `documents/sample_interview_faq.md`
Rules: Follow `AGENTS.md`; use only public or invented sample content.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: All four files are readable and relevant.
Commit message: "docs: add public interview RAG documents"
MVP: Yes

### Prompt 8 – Implement simple RAG search (Day 3, owner: S.Roshni)
Goal: Split documents into chunks and rank matches by keyword overlap.
Files: `backend.py`
Rules: Follow `AGENTS.md`; no embeddings or paid services.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: A polymorphism query returns a technical chunk; an HR STAR query returns an HR chunk.
Commit message: "feat: add keyword RAG document search"
MVP: Yes

### Prompt 9 – Connect RAG to AI answers (Day 3, owner: S.Roshni)
Goal: Retrieve context and send it with the question and system prompt.
Files: `backend.py`
Rules: Follow `AGENTS.md`; limit context and preserve source names.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Two document-backed questions answer correctly and show source files.
Commit message: "feat: ground AI answers with RAG context"
MVP: Yes 

### Prompt 10 – Add answer evaluation (Day 4, owner: S.Roshni)
Goal: Score an interview answer and list strengths, improvements, and practice advice.
Files: `backend.py`, `ai.py`
Rules: Follow `AGENTS.md`; keep the response format predictable.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: A sample answer produces 1–10 score plus three feedback sections.
Commit message: "feat: evaluate interview answers"
MVP: Yes

### Prompt 11 – Add the complete chat backend (Day 4, owner: S.Roshni)
Goal: Validate input, create/load sessions, save both roles, and run RAG/AI.
Files: `backend.py`
Rules: Follow `AGENTS.md`; use db.py for storage; no UI SQL.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Two messages are saved and the latest AI answer is returned.
Commit message: "feat: implement reusable interview chat backend"
MVP: Yes

### Prompt 12 – Build chat and history UI (Day 4, owner: Y.Thanuja)
Goal: Replace the scaffold with practice chat, session controls, and history.
Files: `app.py`
Rules: Follow `AGENTS.md`; call backend functions only.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Messages appear and history reloads after refresh.
Commit message: "feat: build Streamlit chat and history screens"
MVP: Yes

### Prompt 13 – Implement report tool and agent call (Day 5, owner: S.Roshni)
Goal: Add `generate_report` and let AI choose it when report saving is requested.
Files: `backend.py`, `ai.py`
Rules: Follow `AGENTS.md`; validate score and session; confirm success only after save.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Tool creates a report and returns an ID; AI confirms success.
Commit message: "feat: add generate report AI tool"
MVP: Yes

### Prompt 14 – Add report database functions (Day 5, owner: V.Keerthana)
Goal: Insert and retrieve reports using parameterized SQL.
Files: `db.py`
Rules: Follow `AGENTS.md`; validate required fields before insert.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: A report is saved and returned with ID and score.
Commit message: "feat: store and retrieve performance reports"
MVP: Yes

### Prompt 15 – Add health and chat endpoints (Day 5, owner: V.Keerthana)
Goal: Create `GET /health` and `POST /chat` using backend functions.
Files: `api.py`
Rules: Follow `AGENTS.md`; no duplicate RAG or database logic.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: `/docs` loads; health returns 200; empty chat returns 400.
Commit message: "feat: add FastAPI health and chat endpoints"
MVP: Yes

### Prompt 16 – Add report and history endpoints (Day 5, owner: V.Keerthana)
Goal: Create `POST /reports` and `GET /sessions/{session_id}` using backend functions.
Files: `api.py`
Rules: Follow `AGENTS.md`; use SRS status codes.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Report creation and history retrieval work through `/docs`.
Commit message: "feat: add FastAPI report and history endpoints"
MVP: Yes

### Prompt 17 – Add service error handling (Day 5, owner: S.Roshni)
Goal: Handle missing or invalid keys, 429, and timeouts with friendly messages.
Files: `ai.py`, `backend.py`, `app.py`
Rules: Follow `AGENTS.md`; do not expose keys or stack traces.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Simulated errors show setup or retry guidance without crashing.
Commit message: "fix: handle Gemini service errors safely"
MVP: Yes

### Prompt 18 – Add report and evaluation UI (Day 5, owner: Y.Thanuja)
Goal: Add answer fields and a saved report view.
Files: `app.py`
Rules: Follow `AGENTS.md`; call existing backend functions.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Score and feedback appear and report generation shows an ID.
Commit message: "feat: polish evaluation and report UI"
MVP: Yes

### Prompt 19 – Run five AI evaluation checks (Day 5, owner: Y.Thanuja)
Goal: Test two RAG answers, off-topic refusal, prompt injection, and tool use.
Files: `docs/SRS.md`, `README.md` only if results require corrections
Rules: Follow `AGENTS.md`; no unrelated implementation edits.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: All five core checks pass or failures are fixed before freeze.
Commit message: "test: complete five core AI evaluation questions"
MVP: Yes

### Prompt 20 – Prepare Streamlit Cloud deployment (Day 5, owner: Y.Thanuja)
Goal: Verify clean setup and document deployment and secrets.
Files: `README.md`, `.gitignore`, `requirements.txt`
Rules: Follow `AGENTS.md`; no secret in Git.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Clean clone installs and starts locally; deployment steps are clear.
Commit message: "docs: prepare Streamlit Community Cloud deployment"
MVP: Yes

### Prompt 21 – Deploy and freeze MVP (Day 5, owner: Y.Thanuja)
Goal: Deploy to Streamlit Community Cloud and verify core features.
Files: Deployment configuration and `README.md`
Rules: Follow `AGENTS.md`; no new MVP behavior after deploy; key stays in secrets.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Public URL loads and chat/report/history work.
Commit message: "chore: deploy and freeze MVP"
MVP: Yes

### Prompt 22 – Run final security and SQL review (Day 6, owner: V.Keerthana)
Goal: Review secrets, SQL, prompt injection, and unsafe output handling.
Files: Every application file; no feature changes unless a security issue is confirmed
Rules: Follow `AGENTS.md`; make only targeted fixes.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: No key is tracked, SQL values are parameterized, and unsafe prompts are refused.
Commit message: "review: complete security and SQL checks"
MVP: No

### Prompt 23 – Add screenshots and demo notes (Day 6, owner: Y.Thanuja)
Goal: Add screenshots or placeholders and a short demo flow.
Files: `README.md`, `docs/DEMO.md`
Rules: Follow `AGENTS.md`; use no personal data.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: README shows setup and current UI.
Commit message: "docs: add screenshots and demo instructions"
MVP: No

### Prompt 24 – Create final demo and quiz guide (Day 6, owner: All members)
Goal: Prepare a five-minute demo and a per-member code explanation checklist.
Files: `docs/DEMO.md`
Rules: Follow `AGENTS.md`; keep claims tied to the live app.
First: Explain your plan and wait for my "yes".
After: Explain every change line by line, and tell me exactly how to test it.
Test: Each member explains one code area and the team completes the demo.
Commit message: "docs: add final demo and quiz guide"
MVP: No
