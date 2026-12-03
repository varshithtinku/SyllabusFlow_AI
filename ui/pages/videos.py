"""Adaptive Video Learning page for SyllabusFlow AI."""
import html
import streamlit as st
import state
import db


def render():
    if not state.has_plan():
        st.markdown(
            '<div class="sf-empty"><h3>No videos yet</h3>'
            "<p>Upload a syllabus first.</p></div>",
            unsafe_allow_html=True,
        )
        if st.button("📄 Upload Syllabus", type="primary"):
            state.go("syllabus")
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan["topics"]
    _, theme, _ = state.get_active_ale()

    st.markdown(
        f'<div class="sf-greet"><h1>▶️ Video Learning Studio</h1>'
        f'<p>{html.escape(plan["subject"])} · {html.escape(theme["name"])}</p></div>',
        unsafe_allow_html=True,
    )

    # Active inline player if user clicked a video
    active_vid = s.get("active_video")
    if active_vid:
        st.markdown('<div class="sf-card" style="margin-bottom:1rem;">', unsafe_allow_html=True)
        st.video(active_vid["url"])
        st.caption(f"**{active_vid['title']}** · {active_vid['channel']} · {active_vid.get('duration_label', '')}")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("📖 Open Topic Notes & Lesson", type="primary"):
                state.go("lesson", active_vid["topic_idx"])
        with c2:
            if st.button("Close Player"):
                s.active_video = None
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    topic_names = [f"Topic {i + 1}: {t['title']}" for i, t in enumerate(topics)]
    sel = st.selectbox("Filter by topic", ["All topics"] + topic_names)

    if sel == "All topics":
        for i, topic in enumerate(topics):
            _render_topic_videos(topic, i, s.user_id)
    else:
        idx = topic_names.index(sel)
        _render_topic_videos(topics[idx], idx, s.user_id)


def _render_topic_videos(topic: dict, idx: int, user_id: str):
    videos = topic.get("videos", [])
    if not videos:
        return

    st.markdown(
        f'<div class="sf-section"><h2>Topic {idx + 1}: {html.escape(topic["title"])}</h2></div>',
        unsafe_allow_html=True,
    )

    cols = st.columns(min(len(videos), 4))
    for col, v in zip(cols, videos):
        with col:
            thumb = v.get("thumbnail", "")
            thumb_html = (
                f'<div class="sf-thumb"><img src="{html.escape(thumb)}" alt=""/>'
                f'<div class="sf-thumb__time">{html.escape(v.get("duration_label", ""))}</div></div>'
                if thumb else ""
            )
            st.markdown(
                f'<div class="sf-card" style="padding:0.7rem;margin-bottom:0.5rem;">'
                f'{thumb_html}'
                f'<div style="font-weight:600;font-size:0.88rem;margin-top:0.5rem;">{html.escape(v["title"][:60])}</div>'
                f'<div style="color:var(--text-dim);font-size:0.78rem;margin-top:0.2rem;">{html.escape(v["channel"])}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
            if st.button("▶ Play Here", key=f"watch_{idx}_{v['video_id']}", use_container_width=True):
                db.log_event(user_id, idx, "video_watch")
                st.session_state.active_video = {**v, "topic_idx": idx}
                st.rerun()
