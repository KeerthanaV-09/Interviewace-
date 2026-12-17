import streamlit as st

from backend import (
    ChatServiceError,
    evaluate_answer,
    generate_report,
    list_chat_sessions,
    load_chat_session,
    send_chat_message,
    start_chat_session,
)


st.set_page_config(page_title="INTERVIEWACE")
st.title("INTERVIEWACE")
st.write("Practice technical and HR interview questions using our study guides.")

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
if "answer_evaluation" not in st.session_state:
    st.session_state.answer_evaluation = None
if "saved_report" not in st.session_state:
    st.session_state.saved_report = None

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

st.divider()
st.subheader("Evaluate an interview answer")
evaluation_question = st.text_area(
    "Interview question",
    key="evaluation_question",
)
candidate_answer = st.text_area(
    "Your answer",
    key="candidate_answer",
)

if st.button("Evaluate answer", key="evaluate_answer_button"):
    st.session_state.answer_evaluation = None
    st.session_state.saved_report = None
    try:
        evaluation = evaluate_answer(evaluation_question, candidate_answer)
    except (RuntimeError, ValueError) as error:
        st.error(str(error))
    else:
        st.session_state.answer_evaluation = {
            "session_id": st.session_state.active_session_id,
            **evaluation,
        }

current_evaluation = st.session_state.answer_evaluation
if (
    current_evaluation
    and current_evaluation["session_id"] == st.session_state.active_session_id
):
    st.metric("Score", f"{current_evaluation['score']}/10")
    st.markdown(f"**Strengths:** {current_evaluation['strengths']}")
    st.markdown(f"**Improvements:** {current_evaluation['improvements']}")
    st.markdown(f"**Practice advice:** {current_evaluation['practice_advice']}")

    if st.session_state.active_session_id is None:
        st.info("Start or select a session before saving this report.")
    elif st.button("Save report", key="save_report_button"):
        try:
            report_id = generate_report(
                st.session_state.active_session_id,
                current_evaluation["score"],
                current_evaluation["strengths"],
                current_evaluation["improvements"],
                current_evaluation["practice_advice"],
            )
            if type(report_id) is not int or report_id < 1:
                raise RuntimeError("Backend returned an invalid report ID.")
        except (RuntimeError, ValueError) as error:
            st.error(str(error))
        else:
            st.session_state.saved_report = {
                "id": report_id,
                "session_id": st.session_state.active_session_id,
            }

saved_report = st.session_state.saved_report
if saved_report and saved_report["session_id"] == st.session_state.active_session_id:
    st.success(f"Report saved. Report ID: {saved_report['id']}")
