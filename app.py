import json

import streamlit as st
import streamlit.components.v1 as components

from backend import (
    INTERVIEW_ROUNDS,
    JOB_QUESTION_COUNTS,
    JOB_ROLES,
    ChatServiceError,
    evaluate_interview_answers,
    generate_job_questions_with_source,
    list_chat_sessions,
    load_chat_session,
    send_chat_message,
    start_chat_session,
)


st.set_page_config(page_title="INTERVIEWACE")
st.markdown(
    """
    <style>
    :root {
        --olive: #4B4D39;
        --olive-soft: rgba(75, 77, 57, 0.88);
        --cream: #EDE6D4;
        --cream-soft: rgba(237, 230, 212, 0.92);
        --gold: #C5A66A;
        --gold-soft: rgba(197, 166, 106, 0.28);
    }

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background:
            radial-gradient(circle at 85% 4%, var(--gold-soft), transparent 25rem),
            linear-gradient(140deg, var(--olive), #555742);
        color: var(--cream);
    }

    [data-testid="stHeader"],
    [data-testid="stBottom"] {
        background-color: var(--olive);
    }

    [data-testid="stBottom"] > div {
        background-color: var(--olive);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, var(--olive), #414331);
        border-right: 1px solid var(--gold);
    }

    [data-testid="stSidebar"] * {
        color: var(--cream);
    }

    [data-testid="stSidebar"] [data-baseweb="select"] *,
    [data-testid="stSidebar"] [data-testid="stButton"] *,
    [data-testid="stSidebar"] [data-testid="stBaseButton-primary"] * {
        color: var(--olive);
    }

    [data-testid="stSidebar"] button,
    [data-testid="stSidebar"] button * {
        color: var(--olive);
    }

    h1, h2, h3, h4, h5, h6,
    p, li, label, [data-testid="stCaptionContainer"] {
        color: var(--cream);
    }

    .ia-hero {
        position: relative;
        overflow: hidden;
        padding: clamp(1.5rem, 4vw, 3rem);
        margin: 0.5rem 0 1.5rem;
        color: var(--olive);
        background: linear-gradient(120deg, var(--cream), #E5DCC6);
        border: 1px solid var(--gold);
        border-radius: 22px;
        box-shadow: 0 18px 40px rgba(30, 31, 22, 0.2);
    }

    .ia-hero::after {
        content: "✦";
        position: absolute;
        right: 7%;
        top: 10%;
        color: var(--gold);
        font-size: clamp(4rem, 9vw, 8rem);
        opacity: 0.45;
    }

    .ia-eyebrow {
        color: var(--olive);
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }

    .ia-hero h1 {
        max-width: 720px;
        margin: 0.65rem 0;
        color: var(--olive);
        font-size: clamp(2rem, 5vw, 3.6rem);
        line-height: 1.05;
    }

    .ia-hero p {
        max-width: 640px;
        margin-bottom: 0;
        color: var(--olive);
        font-size: 1.05rem;
        line-height: 1.6;
    }

    .ia-feature-grid,
    .ia-role-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 0.85rem;
        margin: 1rem 0 1.5rem;
    }

    .ia-feature-card,
    .ia-role-card {
        padding: 1rem 1.1rem;
        color: var(--olive);
        background: var(--cream);
        border: 1px solid var(--gold);
        border-radius: 16px;
        box-shadow: 0 10px 24px rgba(30, 31, 22, 0.15);
        transition: transform 160ms ease, box-shadow 160ms ease;
    }

    .ia-feature-card:hover,
    .ia-role-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 14px 28px rgba(30, 31, 22, 0.22);
    }

    .ia-feature-card strong,
    .ia-role-card strong {
        display: block;
        margin-bottom: 0.25rem;
        color: var(--olive);
    }

    .ia-feature-card span,
    .ia-role-card span {
        color: var(--olive);
        font-size: 0.9rem;
        line-height: 1.45;
    }

    .ia-section-kicker {
        margin: 0.3rem 0 0.2rem;
        color: var(--cream);
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        text-transform: uppercase;
    }

    [data-testid="stForm"],
    [data-testid="stMetric"],
    [data-testid="stChatMessage"],
    [data-testid="stAlert"],
    [data-testid="stVerticalBlockBorderWrapper"],
    [data-testid="stExpander"] {
        background-color: var(--cream);
        color: var(--olive);
        border: 1px solid var(--gold);
        border-radius: 16px;
        box-shadow: 0 10px 24px rgba(30, 31, 22, 0.12);
    }

    [data-testid="stForm"],
    [data-testid="stChatMessage"],
    [data-testid="stVerticalBlockBorderWrapper"] {
        padding: 1rem;
    }

    [data-testid="stForm"] *,
    [data-testid="stMetric"] *,
    [data-testid="stChatMessage"] *,
    [data-testid="stAlert"] *,
    [data-testid="stVerticalBlockBorderWrapper"] *,
    [data-testid="stExpander"] * {
        color: var(--olive);
    }

    [data-testid="stTextArea"] textarea,
    [data-testid="stChatInput"] textarea,
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-baseweb="select"] > div {
        background-color: var(--cream);
        color: var(--olive);
        border: 1px solid var(--gold);
        border-radius: 10px;
    }

    [data-testid="stSelectbox"] [role="group"] {
        background-color: var(--cream);
        color: var(--olive);
        border: 1px solid var(--gold);
        border-radius: 10px;
    }

    [data-testid="stSelectbox"] input[role="combobox"] {
        background: transparent;
        color: var(--olive);
    }

    [data-testid="stSelectbox"] [role="group"]:focus-within {
        border-color: var(--gold);
        box-shadow: 0 0 0 3px var(--gold-soft);
    }

    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"] {
        background-color: var(--cream);
        color: var(--olive);
    }

    [data-baseweb="menu"] *,
    [role="listbox"] * {
        color: var(--olive);
    }

    [role="option"][aria-selected="true"],
    [role="option"][data-focused="true"] {
        background-color: var(--gold-soft);
        color: var(--olive);
    }

    [data-testid="stTextArea"] textarea:focus,
    [data-testid="stChatInput"] textarea:focus,
    [data-testid="stTextInput"] input:focus,
    [data-testid="stNumberInput"] input:focus,
    [data-baseweb="select"] > div:focus-within {
        border-color: var(--gold);
        box-shadow: 0 0 0 3px var(--gold-soft);
    }

    [data-testid="stButton"] button,
    [data-testid="stFormSubmitButton"] button,
    [data-testid="stChatInput"] button,
    [data-testid="stBaseButton-primary"] {
        background-color: var(--gold);
        color: var(--olive);
        border: 1px solid var(--gold);
        border-radius: 10px;
        font-weight: 700;
        transition: transform 150ms ease, background-color 150ms ease,
            box-shadow 150ms ease;
    }

    [data-testid="stButton"] button:hover,
    [data-testid="stFormSubmitButton"] button:hover,
    [data-testid="stChatInput"] button:hover,
    [data-testid="stBaseButton-primary"]:hover {
        background-color: #D4BA87;
        color: var(--olive);
        border-color: var(--gold);
        box-shadow: 0 6px 16px var(--gold-soft);
        transform: translateY(-1px);
    }

    [data-testid="stMarkdownContainer"] a {
        color: var(--cream);
        text-decoration-color: var(--gold);
        text-decoration-thickness: 2px;
    }

    [data-testid="stProgressBar"] > div > div {
        background-color: var(--gold);
    }

    hr {
        border-color: var(--gold);
    }

    @media (max-width: 768px) {
        [data-testid="stMain"] .block-container {
            padding: 1rem 0.8rem;
        }

        [data-testid="stForm"],
        [data-testid="stChatMessage"],
        [data-testid="stVerticalBlockBorderWrapper"] {
            padding: 0.75rem;
        }

        .ia-hero {
            padding: 1.35rem;
            border-radius: 18px;
        }

        .ia-hero::after {
            right: 5%;
            top: 8%;
            font-size: 4rem;
        }

        [data-testid="stButton"] button,
        [data-testid="stFormSubmitButton"] button {
            min-height: 2.75rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <section class="ia-hero">
      <div class="ia-eyebrow">InterviewAce · Practice studio</div>
      <h1>Prepare with clarity.<br>Perform with confidence.</h1>
      <p>Build interview confidence with focused practice, voice or text answers,
      and clear feedback after each mock interview.</p>
    </section>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="ia-feature-grid">
      <div class="ia-feature-card">
        <strong>Role-focused practice</strong>
        <span>Choose a job role and interview round to get started.</span>
      </div>
      <div class="ia-feature-card">
        <strong>Speak or type</strong>
        <span>Answer in text or use browser speech recognition.</span>
      </div>
      <div class="ia-feature-card">
        <strong>Useful feedback</strong>
        <span>Review scores, strengths, and practice suggestions.</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)
role_cards = "".join(
    f'<div class="ia-role-card"><strong>{job_role}</strong>'
    "<span>Practice questions tailored to this role.</span></div>"
    for job_role in JOB_ROLES
)
st.markdown(
    f"""
    <div class="ia-section-kicker">Explore your next opportunity</div>
    <div class="ia-role-grid">{role_cards}</div>
    """,
    unsafe_allow_html=True,
)

if "generated_job_questions" not in st.session_state:
    st.session_state.generated_job_questions = []
if "generated_job_role" not in st.session_state:
    st.session_state.generated_job_role = None
if "job_question_generation" not in st.session_state:
    st.session_state.job_question_generation = 0
if "job_answer_evaluations" not in st.session_state:
    st.session_state.job_answer_evaluations = {}
if "job_interview_answers" not in st.session_state:
    st.session_state.job_interview_answers = {}
if "job_interview_status" not in st.session_state:
    st.session_state.job_interview_status = "idle"
if "job_current_question" not in st.session_state:
    st.session_state.job_current_question = 0
if "generated_job_question_source" not in st.session_state:
    st.session_state.generated_job_question_source = None
if "generated_job_question_error" not in st.session_state:
    st.session_state.generated_job_question_error = None

st.markdown(
    '<div class="ia-section-kicker">Your interview workspace</div>',
    unsafe_allow_html=True,
)
st.subheader("Set up your practice interview")
with st.form("job_role_selection_form"):
    selected_job_role = st.selectbox(
        "Choose a job role",
        JOB_ROLES,
        key="selected_job_role",
    )
    selected_interview_round = st.selectbox(
        "Interview Round",
        INTERVIEW_ROUNDS,
        key="selected_interview_round",
    )
    selected_answer_method = st.selectbox(
        "Answer Method",
        ("Type Answer", "Speak Answer"),
        key="selected_answer_method",
    )
    selected_question_count = st.selectbox(
        "Number of Questions",
        JOB_QUESTION_COUNTS,
        format_func=lambda count: f"{count} Questions",
        key="selected_question_count",
    )
    start_interview_clicked = st.form_submit_button(
        "Start Interview",
        type="primary",
        use_container_width=True,
    )

if start_interview_clicked:
    try:
        with st.spinner(
            f"Generating {selected_question_count} "
            f"{selected_interview_round.lower()} questions for "
            f"{selected_job_role}..."
        ):
            question_result = generate_job_questions_with_source(
                selected_job_role,
                question_count=selected_question_count,
                interview_round=selected_interview_round,
            )
    except (RuntimeError, ValueError) as error:
        st.error(f"Could not generate interview questions: {error}")
    else:
        st.session_state.generated_job_questions = question_result["questions"]
        st.session_state.generated_job_question_source = question_result["source"]
        st.session_state.generated_job_question_error = question_result["gemini_error"]
        st.session_state.generated_job_role = selected_job_role
        st.session_state.generated_interview_round = selected_interview_round
        st.session_state.generated_answer_method = selected_answer_method
        st.session_state.job_question_generation += 1
        st.session_state.job_answer_evaluations = {}
        st.session_state.job_interview_answers = {}
        st.session_state.job_current_question = 0
        st.session_state.job_interview_status = "active"

if st.session_state.generated_job_questions:
    st.markdown(
        f'<div class="ia-section-kicker">{st.session_state.generated_job_role}'
        f' · {st.session_state.generated_interview_round}</div>',
        unsafe_allow_html=True,
    )
    st.subheader("Your mock interview")
    st.caption(
        f"{len(st.session_state.generated_job_questions)} questions · "
        f"{st.session_state.generated_answer_method}"
    )
    if st.session_state.generated_job_question_source == "demo":
        st.warning(
            "The AI provider could not generate questions: "
            f"{st.session_state.generated_job_question_error} "
            "This interview uses curated demo questions, not AI-generated questions."
        )
    if st.session_state.generated_answer_method == "Speak Answer":
        st.info(
            "Speak your answer, or type/edit it in the text field below."
        )
    generation = st.session_state.job_question_generation
    questions = st.session_state.generated_job_questions

    if st.session_state.job_interview_status == "complete":
        results = st.session_state.job_answer_evaluations
        st.subheader("Results Dashboard")
        summary_columns = st.columns(3)
        summary_columns[0].metric(
            "Overall score",
            f"{results['overall_score']}/10",
        )
        summary_columns[1].metric("Questions", len(questions))
        summary_columns[2].metric(
            "AI-evaluated",
            sum(
                evaluation["source"] == "ai"
                for evaluation in results["evaluations"]
            ),
        )
        if results["gemini_error"]:
            st.warning(
                "The AI provider was unavailable: "
                f"{results['gemini_error']} Demo placeholders are clearly labeled "
                "below and are not AI feedback."
            )

        st.markdown("#### Question score overview")
        question_scores = [
            evaluation["score"] for evaluation in results["evaluations"]
        ]
        question_labels = [
            f"Q{question_number}"
            for question_number in range(1, len(question_scores) + 1)
        ]
        st.bar_chart(
            {"Question": question_labels, "Score": question_scores},
            x="Question",
            y="Score",
            color="#C5A66A",
            height=200,
        )

        for question_index, (question, evaluation) in enumerate(
            zip(questions, results["evaluations"]),
            start=1,
        ):
            with st.container(border=True):
                st.markdown(f"#### Question {question_index}: {question}")
                if evaluation["source"] == "ai":
                    st.caption("AI-evaluated by the configured provider")
                elif evaluation["source"] == "demo":
                    st.caption("Demo placeholder — not AI-evaluated")
                else:
                    st.caption("Not answered")
                st.metric(
                    f"Question {question_index} score",
                    f"{evaluation['score']}/10",
                )
                st.markdown(f"**Strengths:** {evaluation['strengths']}")
                st.markdown(
                    f"**Areas for improvement:** {evaluation['improvements']}"
                )
                feedback_label = (
                    "AI feedback"
                    if evaluation["source"] == "ai"
                    else "Feedback"
                )
                st.markdown(
                    f"**{feedback_label}:** {evaluation['practice_advice']}"
                )

        if st.button("Restart Interview", type="primary"):
            st.session_state.job_question_generation += 1
            st.session_state.job_interview_answers = {}
            st.session_state.job_answer_evaluations = {}
            st.session_state.job_current_question = 0
            st.session_state.job_interview_status = "active"
            st.rerun()
    else:
        question_index = st.session_state.job_current_question
        question = questions[question_index]
        with st.container(border=True):
            st.markdown(
                f"### Question {question_index + 1} of {len(questions)}"
            )
            st.progress((question_index + 1) / len(questions))
            st.write(question)
        answer_key = f"job_answer_{generation}_{question_index}"
        if answer_key not in st.session_state:
            st.session_state[answer_key] = (
                st.session_state.job_interview_answers.get(question_index, "")
            )

        if st.session_state.generated_answer_method == "Speak Answer":
            voice_component = """
                <style>
                  body {
                    margin: 0;
                    background: #4B4D39;
                    color: #EDE6D4;
                    font-family: system-ui, sans-serif;
                  }
                  .voice-panel {
                    box-sizing: border-box;
                    width: 100%;
                    padding: 0.75rem 1rem;
                    color: #4B4D39;
                    background: #EDE6D4;
                    border: 1px solid #C5A66A;
                    border-radius: 14px;
                    box-shadow: 0 8px 20px rgba(30, 31, 22, 0.2);
                  }
                  .voice-heading {
                    display: flex;
                    align-items: center;
                    justify-content: space-between;
                    gap: 0.75rem;
                  }
                  .voice-title {
                    display: flex;
                    align-items: center;
                    gap: 0.55rem;
                    color: #4B4D39;
                    font-weight: 700;
                  }
                  .voice-mic {
                    width: 1.4rem;
                    height: 1.4rem;
                    fill: none;
                    stroke: #C5A66A;
                    stroke-linecap: round;
                    stroke-linejoin: round;
                    stroke-width: 1.8;
                  }
                  .voice-wave {
                    display: flex;
                    height: 1.5rem;
                    align-items: center;
                    gap: 3px;
                  }
                  .voice-wave i {
                    width: 3px;
                    height: 7px;
                    background: #C5A66A;
                    border-radius: 3px;
                    animation: voice-wave 750ms ease-in-out infinite;
                    animation-play-state: paused;
                  }
                  .voice-wave i:nth-child(2n) {
                    animation-delay: 120ms;
                  }
                  .voice-wave i:nth-child(3n) {
                    animation-delay: 240ms;
                  }
                  .voice-panel.is-listening .voice-wave i {
                    animation-play-state: running;
                  }
                  @keyframes voice-wave {
                    0%, 100% { transform: scaleY(0.45); }
                    50% { transform: scaleY(1.7); }
                  }
                  .voice-controls {
                    display: flex;
                    align-items: center;
                    flex-wrap: wrap;
                    gap: 0.6rem;
                    margin: 0.55rem 0;
                  }
                  .voice-controls button {
                    min-height: 2.35rem;
                    padding: 0.45rem 0.9rem;
                    border: 1px solid #C5A66A;
                    border-radius: 0.65rem;
                    font: inherit;
                    font-weight: 700;
                    cursor: pointer;
                  }
                  .voice-start {
                    background: #C5A66A;
                    color: #4B4D39;
                  }
                  .voice-stop {
                    background: #EDE6D4;
                    color: #4B4D39;
                  }
                  .voice-controls button:disabled {
                    opacity: 0.6;
                    cursor: not-allowed;
                  }
                  .voice-status {
                    display: block;
                    color: #4B4D39;
                    font-size: 0.85rem;
                    overflow-wrap: anywhere;
                  }
                  @media (max-width: 480px) {
                    .voice-panel { padding: 0.65rem; }
                    .voice-controls button { flex: 1 1 auto; }
                  }
                </style>
                <div class="voice-panel" id="voicePanel">
                  <div class="voice-heading">
                    <span class="voice-title">
                      <svg class="voice-mic" viewBox="0 0 24 24"
                           aria-hidden="true">
                        <path d="M12 14a3 3 0 0 0 3-3V5a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3Z"/>
                        <path d="M19 11a7 7 0 0 1-14 0M12 18v4m-4 0h8"/>
                      </svg>
                      Voice response
                    </span>
                    <span class="voice-wave" aria-hidden="true">
                      <i></i><i></i><i></i><i></i><i></i>
                    </span>
                  </div>
                  <div class="voice-controls">
                    <button id="startVoice" class="voice-start" type="button">
                      Start speaking
                    </button>
                    <button id="stopVoice" class="voice-stop" type="button">
                      Stop Recording
                    </button>
                  </div>
                  <span id="voiceStatus" class="voice-status"></span>
                </div>
                <script>
                  const SpeechRecognition =
                    window.SpeechRecognition || window.webkitSpeechRecognition;
                  const startButton = document.getElementById("startVoice");
                  const stopButton = document.getElementById("stopVoice");
                  const status = document.getElementById("voiceStatus");
                  const voicePanel = document.getElementById("voicePanel");
                  let listening = false;
                  let stopRequested = false;
                  let recognition;
                  let restartTimer = null;
                  let answerTranscript = __INITIAL_TRANSCRIPT__;
                  let currentSessionTranscript = "";

                  if (!SpeechRecognition) {
                    startButton.disabled = true;
                    stopButton.disabled = true;
                    status.textContent =
                      "Speech recognition is not supported by this browser.";
                  } else {
                    recognition = new SpeechRecognition();
                    recognition.continuous = true;
                    recognition.interimResults = true;
                    recognition.lang = "en-US";
                    recognition.maxAlternatives = 1;

                    function updateButtons() {
                      startButton.disabled = listening;
                      stopButton.disabled = !listening;
                      voicePanel.classList.toggle("is-listening", listening);
                    }

                    function appendWithoutOverlap(existingText, newText) {
                      const existingWords = existingText.trim().split(/\\s+/)
                        .filter(Boolean);
                      const newWords = newText.trim().split(/\\s+/)
                        .filter(Boolean);
                      let overlap = 0;
                      const maximumOverlap = Math.min(
                        existingWords.length,
                        newWords.length
                      );
                      for (let size = maximumOverlap; size > 0; size--) {
                        const existingTail = existingWords
                          .slice(-size).join(" ").toLowerCase();
                        const newHead = newWords
                          .slice(0, size).join(" ").toLowerCase();
                        if (existingTail === newHead) {
                          overlap = size;
                          break;
                        }
                      }
                      const uniqueWords = newWords.slice(overlap);
                      const addition = uniqueWords.join(" ");
                      return existingWords.join(" ") +
                        (existingWords.length && addition ? " " : "") +
                        addition;
                    }

                    function showTranscript() {
                      status.textContent = listening
                        ? "Listening... Speech appears in the answer box."
                        : "Press Start speaking to begin.";
                    }

                    function updateAnswerField(notifyStreamlit) {
                      const completeText = appendWithoutOverlap(
                        answerTranscript,
                        currentSessionTranscript
                      ).trim();
                      try {
                        const parentDocument = window.parent.document;
                        const answerContainer = Array.from(
                          parentDocument.querySelectorAll(
                            '[data-testid="stTextArea"]'
                          )
                        ).find((container) =>
                          container.innerText.includes(
                            "Your answer (spoken text appears here)"
                          )
                        );
                        const answerField = answerContainer
                          ? answerContainer.querySelector("textarea")
                          : null;
                        if (!answerField) {
                          status.textContent =
                            "Could not find the answer box. Try typing your answer.";
                          return false;
                        }

                        const valueSetter = Object.getOwnPropertyDescriptor(
                          window.parent.HTMLTextAreaElement.prototype,
                          "value"
                        ).set;
                        valueSetter.call(answerField, completeText);
                        if (notifyStreamlit) {
                          answerField.dispatchEvent(
                            new window.parent.Event("input", {bubbles: true})
                          );
                          answerField.dispatchEvent(
                            new window.parent.Event("change", {bubbles: true})
                          );
                        }
                        answerTranscript = completeText;
                        currentSessionTranscript = "";
                        return true;
                      } catch (error) {
                        status.textContent =
                          "Could not update the answer box: " + error.message;
                        return false;
                      }
                    }

                    function startRecognitionFromClick() {
                      if (listening) {
                        return;
                      }
                      listening = true;
                      stopRequested = false;
                      updateButtons();
                      try {
                        recognition.start();
                        status.textContent =
                          "Listening... Speech appears in the answer box.";
                      } catch (error) {
                        listening = false;
                        updateButtons();
                        status.textContent =
                          "Could not start microphone: " + error.message;
                      }
                    }

                    startButton.addEventListener(
                      "click",
                      startRecognitionFromClick
                    );

                    recognition.addEventListener("result", (event) => {
                      for (let index = 0; index < event.results.length; index++) {
                        const result = event.results[index];
                        const transcript =
                          result[0].transcript.trim();
                        if (result.isFinal && transcript) {
                          currentSessionTranscript =
                            appendWithoutOverlap(
                              currentSessionTranscript,
                              transcript
                            );
                        }
                      }
                      showTranscript();
                      if (currentSessionTranscript) {
                        updateAnswerField(false);
                      }
                    });

                    recognition.addEventListener("error", (event) => {
                      status.textContent =
                        "Could not capture speech: " + event.error +
                        ". Please allow microphone access or type the answer.";
                      if (event.error === "not-allowed" ||
                          event.error === "service-not-allowed") {
                        listening = false;
                        stopRequested = true;
                        updateButtons();
                      } else if (listening && event.error !== "aborted") {
                        clearTimeout(restartTimer);
                        restartTimer = setTimeout(() => {
                          if (listening) {
                            try {
                              recognition.start();
                            } catch (error) {
                              status.textContent =
                                "Could not restart speech recognition.";
                            }
                          }
                        }, 500);
                      }
                    });

                    recognition.addEventListener("nomatch", () => {
                      status.textContent =
                        "No clear speech detected. Keep speaking or type your answer.";
                    });

                    recognition.addEventListener("end", () => {
                      if (currentSessionTranscript) {
                        answerTranscript = appendWithoutOverlap(
                          answerTranscript,
                          currentSessionTranscript
                        );
                        currentSessionTranscript = "";
                      }
                      if (stopRequested) {
                        listening = false;
                        updateButtons();
                        updateAnswerField(true);
                      } else if (listening) {
                        clearTimeout(restartTimer);
                        restartTimer = setTimeout(() => {
                          if (listening) {
                            try {
                              recognition.start();
                            } catch (error) {
                              status.textContent =
                                "Could not restart speech recognition.";
                            }
                          }
                        }, 300);
                      }
                    });

                    stopButton.addEventListener("click", () => {
                      if (!listening) {
                        return;
                      }
                      stopRequested = true;
                      if (restartTimer) {
                        clearTimeout(restartTimer);
                      }
                      status.textContent = "Stopping and saving transcript...";
                      try {
                        recognition.stop();
                      } catch (error) {
                        listening = false;
                        updateButtons();
                        updateAnswerField(true);
                      }
                    });

                    updateButtons();
                  }
                </script>
                """.replace(
                    "__INITIAL_TRANSCRIPT__",
                    json.dumps(str(st.session_state[answer_key]))
                    .replace("<", "\\u003c")
                    .replace(">", "\\u003e")
                    .replace("&", "\\u0026"),
                )
            components.html(
                voice_component,
                height=125,
            )

        answer = st.text_area(
            "Your answer (spoken text appears here)",
            key=answer_key,
        )
        st.session_state.job_interview_answers[question_index] = answer
        st.caption("Your answer is saved automatically for this interview session.")

        previous_column, next_column = st.columns(2)
        with previous_column:
            if st.button("Previous Question", disabled=question_index == 0):
                st.session_state.job_current_question -= 1
                st.rerun()
        with next_column:
            if st.button(
                "Next Question",
                disabled=question_index == len(questions) - 1,
            ):
                st.session_state.job_current_question += 1
                st.rerun()

        if st.button("End Interview"):
            answers = [
                st.session_state.job_interview_answers.get(index, "")
                for index in range(len(questions))
            ]
            try:
                results = evaluate_interview_answers(questions, answers)
            except (RuntimeError, ValueError) as error:
                st.error(f"Could not evaluate this interview: {error}")
            else:
                st.session_state.job_answer_evaluations = results
                st.session_state.job_interview_status = "complete"
                st.rerun()

st.divider()
st.markdown(
    '<div class="ia-section-kicker">Keep learning between interviews</div>',
    unsafe_allow_html=True,
)
st.subheader("InterviewAce study assistant")

sessions = list_chat_sessions()
session_ids = [session["id"] for session in sessions]
session_details = {session["id"]: session for session in sessions}

if "active_session_id" not in st.session_state:
    requested_session_id = st.query_params.get("session_id")
    try:
        requested_session_id = int(requested_session_id)
    except (TypeError, ValueError):
        requested_session_id = None

    if requested_session_id not in session_ids:
        requested_session_id = session_ids[0] if session_ids else None
    st.session_state.active_session_id = requested_session_id

if st.session_state.active_session_id not in session_ids:
    st.session_state.active_session_id = session_ids[0] if session_ids else None

if "loaded_session_id" not in st.session_state:
    st.session_state.loaded_session_id = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "sources_by_message_id" not in st.session_state:
    st.session_state.sources_by_message_id = {}
if st.session_state.loaded_session_id != st.session_state.active_session_id:
    if st.session_state.active_session_id is None:
        st.session_state.messages = []
    else:
        loaded_session = load_chat_session(st.session_state.active_session_id)
        st.session_state.messages = loaded_session["messages"]
    st.session_state.loaded_session_id = st.session_state.active_session_id

active_session = session_details.get(st.session_state.active_session_id)
default_mode_index = 0
if active_session and active_session["mode"] == "HR":
    default_mode_index = 1

st.sidebar.markdown("## Study workspace")
st.sidebar.caption("Ask questions and revisit saved study chats.")
mode = st.sidebar.selectbox(
    "Mode for a new session",
    options=["Technical", "HR"],
    index=default_mode_index,
)

if st.sidebar.button("Start new session"):
    new_session_id = start_chat_session(mode)
    st.session_state.active_session_id = new_session_id
    st.session_state.loaded_session_id = new_session_id
    st.session_state.messages = []
    st.session_state.sources_by_message_id = {}
    st.session_state.session_picker = new_session_id
    st.query_params["session_id"] = str(new_session_id)
    st.rerun()

if session_ids:
    st.sidebar.markdown("### Study chat history")
    if st.session_state.get("session_picker") not in session_ids:
        st.session_state.session_picker = st.session_state.active_session_id

    selected_session_id = st.sidebar.selectbox(
        "Saved sessions",
        options=session_ids,
        format_func=lambda session_id: (
            f"Session {session_id} · "
            f"{session_details[session_id]['mode']} · "
            f"{session_details[session_id]['created_at'][:16]}"
        ),
        key="session_picker",
    )

    if selected_session_id != st.session_state.active_session_id:
        loaded_session = load_chat_session(selected_session_id)
        st.session_state.active_session_id = selected_session_id
        st.session_state.loaded_session_id = selected_session_id
        st.session_state.messages = loaded_session["messages"]
        st.session_state.sources_by_message_id = {}
        st.query_params["session_id"] = str(selected_session_id)
        st.rerun()
else:
    st.sidebar.info("No saved sessions yet. Send a question to begin.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        message_sources = st.session_state.sources_by_message_id.get(
            message["id"], []
        )
        if message_sources:
            st.caption("Sources: " + ", ".join(message_sources))

question = st.chat_input("Ask an interview question")

if question:
    with st.chat_message("user"):
        st.markdown(question)

    try:
        with st.spinner("Preparing your interview answer..."):
            result = send_chat_message(
                question,
                session_id=st.session_state.active_session_id,
                mode=mode,
            )
    except ChatServiceError as error:
        failed_session = load_chat_session(error.session_id)
        st.session_state.active_session_id = error.session_id
        st.session_state.loaded_session_id = error.session_id
        st.session_state.messages = failed_session["messages"]
        st.query_params["session_id"] = str(error.session_id)
        st.error(str(error))
    except (RuntimeError, ValueError) as error:
        st.error(str(error))
    else:
        st.session_state.active_session_id = result["session_id"]
        st.session_state.loaded_session_id = result["session_id"]
        st.session_state.messages = result["messages"]
        latest_message = st.session_state.messages[-1]
        st.session_state.sources_by_message_id[latest_message["id"]] = result["sources"]
        st.query_params["session_id"] = str(result["session_id"])

        with st.chat_message("assistant"):
            st.markdown(result["answer"])
            if result["sources"]:
                st.caption("Sources: " + ", ".join(result["sources"]))
