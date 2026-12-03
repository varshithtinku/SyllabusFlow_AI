"""Learning path / roadmap page for SyllabusFlow AI."""
import streamlit as st
import state
from services.progress import get_topic_progress


def render():
    if not state.has_plan():
        _empty()
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan["topics"]

    st.markdown(
        f'<div class="sf-greet"><h1>🗺️ Learning Path</h1>'
        f'<p>{plan["subject"]} — {len(topics)} topics</p></div>',
        unsafe_allow_html=True,
    )

    for i, topic in enumerate(topics):
        prog = get_topic_progress(s.user_id, i)
        is_done = prog["completed"]
        is_current = i == s.current_topic

        if is_done:
            node_key = f"node_done_{i}"
        elif is_current:
            node_key = f"node_current_{i}"
        else:
            node_key = f"node_{i}"

        with st.container(key=node_key):
            if is_done:
                status = "✅ Completed"
            elif is_current:
                status = "📍 Current"
            else:
                status = "⏳ Upcoming"

            mastery_label = f"{prog['mastery']}% mastery" if prog["mastery"] > 0 else ""

            st.markdown(
                f"""<div class="sf-node">
                <div class="sf-node__marker"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="6"/></svg></div>
                <div class="sf-node__status">{status}</div>
                <div class="sf-node__mastery">{mastery_label}</div>
                <div class="sf-node__title">Topic {i + 1}: {topic["title"]}</div>
                <p style="color:var(--text-dim);margin:0 0 .7rem;font-size:.9rem">{topic.get("description", "")[:200]}</p>
                </div>""",
                unsafe_allow_html=True,
            )

            c1, c2 = st.columns(2)
            with c1:
                btn_type = "primary" if is_current else "secondary"
                if st.button(
                    "Open Lesson",
                    key=f"open_{i}",
                    use_container_width=True,
                    type=btn_type,
                ):
                    state.go("lesson", i)
            with c2:
                if st.button("Practice", key=f"prac_{i}", use_container_width=True):
                    state.go("practice", i)


def _empty():
    st.markdown(
        '<div class="sf-empty"><h3>No learning path yet</h3>'
        "<p>Upload your syllabus to generate a roadmap.</p></div>",
        unsafe_allow_html=True,
    )
    if st.button("📄 Upload Syllabus", type="primary"):
        state.go("syllabus")
