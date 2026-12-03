"""Distinctive Subject-Adaptive AI Tutor page for SyllabusFlow AI."""
import html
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

    idx = s.current_topic if 0 <= s.current_topic < len(topics) else 0
    topic = topics[idx]
    _, theme, _ = state.get_active_ale()

    # Distinctive Animated AI Tutor Header
    st.markdown(
        f"""<div class="sf-tutor-head">
            <div class="sf-tutor-orb"></div>
            <div>
                <span class="sf-eyebrow">{html.escape(theme["name"])} · AI MENTOR</span>
                <h2 style="margin:0.15rem 0 0.1rem;">{html.escape(theme.get("tutor_name", "Flow AI"))}</h2>
                <div style="font-size:0.86rem;color:var(--text-dim);">{html.escape(theme.get("tutor_role", "Subject Specialist"))} · Active Topic: <strong>{html.escape(topic["title"])}</strong></div>
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

    names = [f"Topic {i + 1}: {t['title']}" for i, t in enumerate(topics)]
    sel = st.selectbox("Topic Context", names, index=idx, key="tutor_topic_sel")
    new_idx = names.index(sel)
    if new_idx != idx:
        state.go("tutor", new_idx)

    # Subject-specific suggested questions
    prompts = theme.get("tutor_prompts") or []
    if prompts:
        st.caption("Quick prompts:")
        p_cols = st.columns(len(prompts))
        for i, p_text in enumerate(prompts):
            with p_cols[i]:
                if st.button(p_text, key=f"tutor_q_{idx}_{i}", use_container_width=True):
                    s.pending_tutor_prompt = p_text

    history = db.get_tutor_history(s.user_id, idx)
    for msg in history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    typed = st.chat_input(f"Ask {theme.get('tutor_name', 'your tutor')} about {topic['title']}...")
    prompt = typed or s.pop("pending_tutor_prompt", None)

    if prompt:
        db.save_tutor_message(s.user_id, idx, "user", prompt)
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner(f"{theme.get('tutor_name', 'Tutor')} is analyzing..."):
                response = tutor_chat(history, topic["title"], plan["subject"], prompt)
            st.markdown(response)
        db.save_tutor_message(s.user_id, idx, "assistant", response)
        st.rerun()
