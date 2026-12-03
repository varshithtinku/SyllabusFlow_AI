"""Home page for SyllabusFlow AI."""
import streamlit as st
import state
import db
from services.progress import get_overall_progress


def render():
    s = st.session_state

    if not state.has_plan():
        # Welcome screen – no plan yet
        st.markdown(
            f'<div class="sf-greet"><h1>Welcome, {s.user_id}! 👋</h1>'
            "<p>Get started by uploading your syllabus.</p></div>",
            unsafe_allow_html=True,
        )

        with st.container(key="hero"):
            st.markdown(
                """<div class="sf-hero__content">
                <span class="sf-eyebrow">AI-Powered Learning</span>
                <h1 class="sf-hero__title">Turn your syllabus into a learning journey</h1>
                <p class="sf-hero__subject">Upload your syllabus and get an ordered learning path,
                video lessons, notes, quizzes and an AI tutor.</p>
                </div>""",
                unsafe_allow_html=True,
            )
            if st.button("📄 Upload Syllabus →", type="primary"):
                state.go("syllabus")
        return

    plan = state.get_plan()
    topics = plan.get("topics", [])
    prog = get_overall_progress(s.user_id, len(topics))

    # Greeting
    st.markdown(
        f'<div class="sf-greet"><h1>Welcome back, {s.user_id}! 👋</h1>'
        f'<p>Keep up the great work on <strong>{plan["subject"]}</strong>.</p></div>',
        unsafe_allow_html=True,
    )

    # Stats row
    done_pct = int(prog["topics_done"] / max(len(topics), 1) * 100)
    st.markdown(
        f"""<div class="sf-stats">
        <div class="sf-stat"><div class="sf-stat__label">Topics Done</div><div class="sf-stat__value">{prog["topics_done"]}/{len(topics)}</div></div>
        <div class="sf-stat"><div class="sf-stat__label">Avg Mastery</div><div class="sf-stat__value">{prog["avg_mastery"]}%</div></div>
        <div class="sf-stat"><div class="sf-stat__label">Progress</div><div class="sf-stat__value">{done_pct}%</div></div>
        <div class="sf-stat"><div class="sf-stat__label">Total Activity</div><div class="sf-stat__value">{prog["total_events"]}</div></div>
        </div>""",
        unsafe_allow_html=True,
    )

    # Progress bar
    st.markdown(
        f'<div class="sf-bar"><div class="sf-bar__fill" style="width:{done_pct}%"></div></div>'
        f'<span class="sf-bar__label">{done_pct}% complete</span>',
        unsafe_allow_html=True,
    )

    # Quick actions
    st.markdown('<div class="sf-section"><h2>Quick Actions</h2></div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("🗺️ Learning Path", use_container_width=True):
            state.go("learning")
    with c2:
        if st.button("▶️ Videos", use_container_width=True):
            state.go("videos")
    with c3:
        if st.button("✏️ Practice", use_container_width=True):
            state.go("practice")
    with c4:
        if st.button("🤖 AI Tutor", use_container_width=True):
            state.go("tutor")

    # Continue where left off
    current = s.current_topic
    if 0 <= current < len(topics):
        topic = topics[current]
        st.markdown('<div class="sf-section"><h2>Continue Learning</h2></div>', unsafe_allow_html=True)
        with st.container(key="continue_hero"):
            st.markdown(
                f"""<div class="sf-hero__content">
                <span class="sf-eyebrow">Topic {current + 1} of {len(topics)}</span>
                <h1 class="sf-hero__title">{topic["title"]}</h1>
                <p class="sf-hero__subject">{topic.get("description", "")[:200]}</p>
                </div>""",
                unsafe_allow_html=True,
            )
            if st.button("Continue →", type="primary"):
                state.go("lesson", current)
