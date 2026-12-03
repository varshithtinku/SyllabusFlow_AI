"""Lesson page for SyllabusFlow AI: video player + AI notes."""
import streamlit as st
import state
import db
import study


def render():
    if not state.has_plan():
        st.info("Upload a syllabus first.")
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan["topics"]
    idx = s.current_topic
    if idx >= len(topics):
        idx = 0
    topic = topics[idx]

    # Log lesson open
    db.log_event(s.user_id, idx, "lesson_open")

    # Header
    st.markdown(
        f'<div class="sf-lesson-head">'
        f'<span class="sf-eyebrow">{plan["subject"]} · Topic {idx + 1} of {len(topics)}</span>'
        f'<h1>{topic["title"]}</h1></div>',
        unsafe_allow_html=True,
    )

    tab_vid, tab_notes = st.tabs(["▶️ Video", "📝 Notes"])

    with tab_vid:
        videos = topic.get("videos", [])
        if videos:
            v = videos[0]
            st.video(v["url"])
            db.log_event(s.user_id, idx, "video_watch")
            st.caption(
                f"**{v['title']}** · {v['channel']} · {v.get('duration_label', '')}"
            )
        else:
            st.markdown(
                '<div class="sf-player-empty"><h3>No videos yet</h3>'
                "<p>Generate a roadmap to fetch videos.</p></div>",
                unsafe_allow_html=True,
            )

    with tab_notes:
        db.log_event(s.user_id, idx, "notes_open")
        with st.spinner("Loading notes..."):
            notes = study.get_notes(
                topic["title"], topic.get("description", ""), plan["subject"]
            )
        st.markdown(notes)

    # Navigation
    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    with c1:
        if idx > 0:
            if st.button("← Previous", use_container_width=True):
                state.go("lesson", idx - 1)
    with c2:
        if st.button("✏️ Practice this topic", use_container_width=True, type="primary"):
            state.go("practice", idx)
    with c3:
        if idx < len(topics) - 1:
            if st.button("Next →", use_container_width=True):
                state.go("lesson", idx + 1)
