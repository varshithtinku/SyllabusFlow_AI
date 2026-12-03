"""Lesson page for SyllabusFlow AI: video player, AI notes, export & completion."""
import html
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
    idx = s.current_topic if 0 <= s.current_topic < len(topics) else 0
    topic = topics[idx]
    _, theme, _ = state.get_active_ale()

    db.log_event(s.user_id, idx, "lesson_open")

    st.markdown(
        f'<div class="sf-lesson-head">'
        f'<span class="sf-eyebrow">{html.escape(theme["name"])} · {html.escape(plan["subject"])} · Topic {idx + 1} of {len(topics)}</span>'
        f'<h1>{html.escape(topic["title"])}</h1>'
        f'<p style="color:var(--text-dim);margin-top:0.25rem;">{html.escape(topic.get("description", ""))}</p></div>',
        unsafe_allow_html=True,
    )

    tab_notes, tab_vid = st.tabs(["📝 AI Study Notes", "▶️ Video Lesson"])

    with tab_notes:
        db.log_event(s.user_id, idx, "notes_open")
        with st.spinner("Loading structured notes..."):
            notes = study.get_notes(topic["title"], topic.get("description", ""), plan["subject"])
        st.markdown('<div class="sf-card">', unsafe_allow_html=True)
        st.markdown(notes)
        st.markdown('</div>', unsafe_allow_html=True)
        st.download_button(
            "⬇️ Export Notes (.md)",
            data=notes,
            file_name=f"{topic['title'].lower().replace(' ', '_')}_notes.md",
            mime="text/markdown",
        )

    with tab_vid:
        videos = topic.get("videos", [])
        if videos:
            v = videos[0]
            st.video(v["url"])
            db.log_event(s.user_id, idx, "video_watch")
            st.caption(f"**{v['title']}** · {v['channel']} · {v.get('duration_label', '')}")
            if len(videos) > 1:
                with st.expander("More recommended videos for this topic"):
                    for extra in videos[1:]:
                        st.markdown(f"- [{extra['title']}]({extra['url']}) ({extra['channel']})")
        else:
            st.info("No videos cached for this topic yet. Visit the Videos page or regenerate the roadmap.")

    st.markdown("---")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if idx > 0 and st.button("← Previous", use_container_width=True):
            state.go("lesson", idx - 1)
    with c2:
        if st.button("✅ Mark Complete", use_container_width=True):
            db.log_event(s.user_id, idx, "topic_complete")
            st.success("Topic marked as complete!")
    with c3:
        if st.button("✏️ Practice Topic", use_container_width=True, type="primary"):
            state.go("practice", idx)
    with c4:
        if idx < len(topics) - 1 and st.button("Next →", use_container_width=True):
            state.go("lesson", idx + 1)
