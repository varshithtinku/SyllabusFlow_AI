"""AI Tutor UI component (standalone widget, re-usable)."""
import streamlit as st
import db
from services.ai import tutor_chat


def render_tutor_widget(user_id: str, topic_idx: int, topic_title: str, subject: str):
    """Render an embedded chat widget for the AI tutor.

    This can be called from any page that wants to embed a chat interface.
    """
    history = db.get_tutor_history(user_id, topic_idx)

    # Display existing messages
    for msg in history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    if prompt := st.chat_input("Ask your tutor...", key=f"tutor_input_{topic_idx}"):
        db.save_tutor_message(user_id, topic_idx, "user", prompt)

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = tutor_chat(history, topic_title, subject, prompt)
            st.markdown(response)

        db.save_tutor_message(user_id, topic_idx, "assistant", response)
        st.rerun()
