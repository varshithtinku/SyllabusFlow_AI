"""Video gallery page for SyllabusFlow AI."""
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
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan["topics"]

    st.markdown(
        '<div class="sf-greet"><h1>▶️ Video Lessons</h1></div>',
        unsafe_allow_html=True,
    )

    topic_names = [f"Topic {i + 1}: {t['title']}" for i, t in enumerate(topics)]
    sel = st.selectbox("Select topic", ["All topics"] + topic_names)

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
        f'<div class="sf-section"><h2>{topic["title"]}</h2></div>',
        unsafe_allow_html=True,
    )

    with st.container(key=f"row_{idx}"):
        cols = st.columns(min(len(videos), 4))
        for col, v in zip(cols, videos):
            with col:
                with st.container(key=f"vcard_{idx}_{v['video_id']}"):
                    thumb = v.get("thumbnail", "")
                    if thumb:
                        st.markdown(
                            f'<div class="sf-thumb"><img src="{thumb}" alt=""/>'
                            f'<div class="sf-thumb__time">{v.get("duration_label", "")}</div></div>',
                            unsafe_allow_html=True,
                        )
                    st.markdown(
                        f'<div class="sf-card__body">'
                        f'<p class="sf-card__title">{v["title"][:60]}</p>'
                        f'<p class="sf-card__sub">{v["channel"]}</p></div>',
                        unsafe_allow_html=True,
                    )
                    if st.button(
                        "▶ Watch",
                        key=f"watch_{idx}_{v['video_id']}",
                        use_container_width=True,
                    ):
                        db.log_event(user_id, idx, "video_watch")
                        st.link_button("Open on YouTube", v["url"])
