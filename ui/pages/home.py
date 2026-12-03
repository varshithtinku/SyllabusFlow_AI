"""Adaptive Homepage for SyllabusFlow AI (floating cleanly over full-screen 3D background)."""
import html
import streamlit as st
import state
from services.progress import get_overall_progress, get_study_streak
from ui.themes import SCENE_LABELS


def render():
    s = st.session_state
    ale, theme, scene_id = state.get_active_ale()

    # ALE Environment Banner
    st.markdown(
        f"""<div class="sf-ale-banner">
            <div>
                <span class="sf-ale-pill">{html.escape(theme["badge"])}</span>
                <span style="margin-left:0.65rem;font-weight:600;color:var(--text)">{html.escape(theme["name"])}</span>
                <span style="margin-left:0.5rem;font-size:0.85rem;color:var(--text-dim)">{html.escape(theme["tagline"])}</span>
            </div>
            <div style="font-size:0.78rem;color:var(--text-dim);font-family:var(--font-mono)">
                3D Background: {html.escape(SCENE_LABELS.get(scene_id, scene_id))}
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

    if not state.has_plan():
        st.markdown(
            f'<div class="sf-greet"><h1>Welcome, {html.escape(str(s.user_id))}</h1>'
            "<p>Upload any syllabus and SyllabusFlow will reshape its entire interface, "
            "visual identity, and full-screen 3D universe around every topic.</p></div>",
            unsafe_allow_html=True,
        )

        st.markdown(
            """<div class="sf-card" style="margin-bottom:1rem;">
            <span class="sf-eyebrow">Adaptive Learning Environments (ALE)</span>
            <h2 style="margin:0.35rem 0 0.5rem;">Every subject gets its own 3D universe</h2>
            <p style="color:var(--text-dim);margin:0;font-size:0.95rem;">
            The 3D scene behind this interface automatically adapts to your subject and current topic.
            Drag anywhere on the background to rotate, scroll/pinch to zoom, or click 3D markers to inspect.</p>
            </div>""",
            unsafe_allow_html=True,
        )

        c1, c2, c3 = st.columns([1.4, 1.4, 1.2])
        with c1:
            if st.button("📄 Upload Syllabus →", type="primary", use_container_width=True):
                state.go("syllabus")
        with c2:
            if st.button("🌌 Explore 3D Background", type="secondary", use_container_width=True):
                s.explore_3d = True
                st.rerun()
        with c3:
            preview_scenes = ["moon", "solar_system", "code_graph", "dna_cell", "molecule", "math_surface", "physics_wave", "gear_engine", "earth_globe"]
            chosen = st.selectbox(
                "3D Background",
                preview_scenes,
                index=preview_scenes.index(scene_id) if scene_id in preview_scenes else 0,
                format_func=lambda k: SCENE_LABELS.get(k, k),
                label_visibility="collapsed",
                key="home_preview_scene",
            )
            if chosen != scene_id:
                s.scene_override = chosen
                st.rerun()
        return

    plan = state.get_plan()
    topics = plan.get("topics", [])
    prog = get_overall_progress(s.user_id, len(topics))
    streak = get_study_streak(s.user_id)
    done_pct = int(prog["topics_done"] / max(len(topics), 1) * 100)

    st.markdown(
        f'<div class="sf-greet"><h1>Welcome back, {html.escape(str(s.user_id))}</h1>'
        f'<p>Active Universe: <strong>{html.escape(plan["subject"])}</strong> · {html.escape(ale.get("category", ""))}</p></div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""<div class="sf-stats">
        <div class="sf-stat"><div class="sf-stat__label">Topics Done</div><div class="sf-stat__value">{prog["topics_done"]}/{len(topics)}</div></div>
        <div class="sf-stat"><div class="sf-stat__label">Avg Mastery</div><div class="sf-stat__value">{prog["avg_mastery"]}%</div></div>
        <div class="sf-stat"><div class="sf-stat__label">Study Streak</div><div class="sf-stat__value">{streak}d</div></div>
        <div class="sf-stat"><div class="sf-stat__label">Total Activity</div><div class="sf-stat__value">{prog["total_events"]}</div></div>
        </div>""",
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="sf-bar" style="margin-top:0.8rem;"><div class="sf-bar__fill" style="width:{done_pct}%"></div></div>'
        f'<span class="sf-bar__label">{done_pct}% syllabus mastery</span>',
        unsafe_allow_html=True,
    )

    current = s.current_topic if 0 <= s.current_topic < len(topics) else 0
    topic = topics[current]

    c_mission, c_3d_info = st.columns([1.4, 1], gap="medium")
    with c_mission:
        st.markdown(
            f"""<div class="sf-card" style="margin-top:0.75rem;">
            <span class="sf-eyebrow">Daily Mission · Topic {current + 1} of {len(topics)}</span>
            <h2 style="margin:0.3rem 0 0.45rem;">{html.escape(topic["title"])}</h2>
            <p style="color:var(--text-dim);margin:0;font-size:0.9rem;">{html.escape(topic.get("description", "")[:200])}</p>
            </div>""",
            unsafe_allow_html=True,
        )
        b1, b2, b3 = st.columns(3)
        with b1:
            if st.button("Continue Lesson →", type="primary", use_container_width=True):
                state.go("lesson", current)
        with b2:
            if st.button("🤖 AI Tutor", type="secondary", use_container_width=True):
                state.go("tutor", current)
        with b3:
            if st.button("🌌 Explore 3D", type="secondary", use_container_width=True):
                s.explore_3d = True
                st.rerun()

    with c_3d_info:
        sel = s.get("selected_3d_region")
        if sel:
            st.markdown(
                f"""<div class="sf-card" style="margin-top:0.75rem;">
                <span class="sf-eyebrow">Selected 3D Region</span>
                <h3 style="margin:0.25rem 0 0.35rem;">{html.escape(str(sel.get("title", "")))}</h3>
                <p style="color:var(--text-dim);margin:0;font-size:0.88rem;">{html.escape(str(sel.get("summary", "")))}</p>
                </div>""",
                unsafe_allow_html=True,
            )
            t_idx = sel.get("topicIndex")
            if isinstance(t_idx, int) and 0 <= t_idx < len(topics):
                if st.button(f"Open Lesson: {topics[t_idx]['title']} →", key="open_from_3d", type="primary", use_container_width=True):
                    state.go("lesson", t_idx)
        else:
            st.markdown(
                f"""<div class="sf-card" style="margin-top:0.75rem;">
                <span class="sf-eyebrow">Live 3D Environment</span>
                <h3 style="margin:0.25rem 0 0.35rem;">{html.escape(SCENE_LABELS.get(scene_id, scene_id))}</h3>
                <p style="color:var(--text-dim);margin:0;font-size:0.88rem;">Auto-synced to Topic {current + 1}. Drag on the background to rotate, scroll to zoom, or click any 3D marker.</p>
                </div>""",
                unsafe_allow_html=True,
            )

    st.markdown('<div class="sf-section"><h2>Learning Modules</h2></div>', unsafe_allow_html=True)
    q1, q2, q3, q4 = st.columns(4)
    with q1:
        if st.button("🗺️ Learning Path", use_container_width=True):
            state.go("learning")
    with q2:
        if st.button("▶️ Video Lessons", use_container_width=True):
            state.go("videos")
    with q3:
        if st.button("✏️ Practice & Quiz", use_container_width=True):
            state.go("practice")
    with q4:
        if st.button("📊 Analytics", use_container_width=True):
            state.go("progress")
