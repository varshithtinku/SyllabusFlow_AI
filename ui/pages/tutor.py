import streamlit as st
import state
import db
from services.ai import tutor_chat


def render():
    if not state.has_plan():
        st.markdown('<div class="sf-empty"><h3>No learning path yet</h3><p>Upload your syllabus first to use the AI Tutor.</p></div>', unsafe_allow_html=True)
        if st.button("📄 Upload Syllabus", type="primary"):
            state.go("syllabus")
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan.get("topics", [])
    if not topics:
        st.info("No topics found in your plan.")
        return

    idx = s.current_topic
    if idx < 0 or idx >= len(topics):
        idx = 0
    topic = topics[idx]

    st.markdown(f'<div class="sf-greet"><h1>🤖 AI Tutor</h1><p>Ask anything about <strong>{topic["title"]}</strong></p></div>', unsafe_allow_html=True)

    names = [f"Topic {i+1}: {t['title']}" for i, t in enumerate(topics)]
    sel = st.selectbox("Topic", names, index=idx, key="tutor_topic_sel")
    new_idx = names.index(sel)
    if new_idx != idx:
        state.go("tutor", new_idx)

    history = db.get_tutor_history(s.user_id, idx)

    for msg in history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Ask your tutor..."):
        db.save_tutor_message(s.user_id, idx, "user", prompt)
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = tutor_chat(history, topic["title"], plan["subject"], prompt)
            st.markdown(response)

        db.save_tutor_message(s.user_id, idx, "assistant", response)
        st.rerun()
