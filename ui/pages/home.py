"""Adaptive Homepage for SyllabusFlow AI."""
import html
import streamlit as st
import state
from services.progress import get_overall_progress, get_study_streak
from ui.themes import SCENE_LABELS
from ui.three_viewer import render_three_viewer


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
                3D: {html.escape(SCENE_LABELS.get(scene_id, scene_id))}
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

    if not state.has_plan():
        col_intro, col_3d = st.columns([1.05, 1.25], gap="large")
        with col_intro:
            st.markdown(
                f'<div class="sf-greet"><h1>Welcome, {html.escape(str(s.user_id))}</h1>'
                "<p>Upload any syllabus and SyllabusFlow will reshape its entire interface, "
                "visual identity, and interactive 3D lab around your subject.</p></div>",
                unsafe_allow_html=True,
            )
            st.markdown(
                """<div class="sf-card" style="margin-bottom:1rem;">
                <span class="sf-eyebrow">Adaptive Learning Environments (ALE)</span>
                <h2 style="margin:0.35rem 0 0.5rem;">Every subject gets its own universe</h2>
                <p style="color:var(--text-dim);margin:0;font-size:0.93rem;">
                Programming opens an IDE &amp; algorithm graph. Astronomy launches a 3D Lunar &amp; Solar Observatory.
                Biology reveals a 3D DNA &amp; cellular lab. Rotate, zoom, and click 3D models to study.</p>
                </div>""",
                unsafe_allow_html=True,
            )
            if st.button("📄 Upload Syllabus →", type="primary", use_container_width=True):
                state.go("syllabus")

            preview_scenes = ["moon", "solar_system", "code_graph", "dna_cell", "molecule", "math_surface", "physics_wave", "gear_engine", "earth_globe"]
            chosen = st.selectbox(
                "Preview 3D Environment",
                preview_scenes,
                index=preview_scenes.index(scene_id) if scene_id in preview_scenes else 0,
                format_func=lambda k: SCENE_LABELS.get(k, k),
                key="home_preview_scene",
            )
            if chosen != scene_id:
                s.scene_override = chosen
                st.rerun()

        with col_3d:
            clicked = render_three_viewer(
                scene_id=scene_id,
                subject="Preview",
                topics=[],
                accent=theme["accent"],
                accent2=theme["accent2"],
                simplified=bool(s.get("simplified_3d", False)),
                height=440,
                key="home_3d_preview",
            )
            if clicked:
                st.info(f"**{clicked.get('title', '3D Region')}**: {clicked.get('summary', '')}")
        return

    plan = state.get_plan()
    topics = plan.get("topics", [])
    prog = get_overall_progress(s.user_id, len(topics))
    streak = get_study_streak(s.user_id)
    done_pct = int(prog["topics_done"] / max(len(topics), 1) * 100)

    # Top Hero: Personalized Welcome + Interactive 3D Subject Universe
    col_left, col_right = st.columns([1.05, 1.25], gap="large")
    with col_left:
        st.markdown(
            f'<div class="sf-greet"><h1>Welcome back, {html.escape(str(s.user_id))}</h1>'
            f'<p>Active Universe: <strong>{html.escape(plan["subject"])}</strong> · {html.escape(ale.get("category", ""))}</p></div>',
            unsafe_allow_html=True,
        )

        # Stats grid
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

        # Daily Mission / Continue Learning
        current = s.current_topic if 0 <= s.current_topic < len(topics) else 0
        topic = topics[current]
        st.markdown(
            f"""<div class="sf-card" style="margin-top:1rem;">
            <span class="sf-eyebrow">Daily Mission · Topic {current + 1} of {len(topics)}</span>
            <h2 style="margin:0.3rem 0 0.45rem;">{html.escape(topic["title"])}</h2>
            <p style="color:var(--text-dim);margin:0;font-size:0.9rem;">{html.escape(topic.get("description", "")[:200])}</p>
            </div>""",
            unsafe_allow_html=True,
        )
        b1, b2 = st.columns(2)
        with b1:
            if st.button("Continue Lesson →", type="primary", use_container_width=True):
                state.go("lesson", current)
        with b2:
            if st.button("Ask AI Tutor", type="secondary", use_container_width=True):
                state.go("tutor", current)

    with col_right:
        # Subject-specific 3D switcher
        avail = theme.get("available_scenes") or list(SCENE_LABELS.keys())
        if scene_id not in avail:
            avail = [scene_id] + avail
        chosen_scene = st.selectbox(
            "3D Interactive Model",
            avail,
            index=avail.index(scene_id),
            format_func=lambda k: SCENE_LABELS.get(k, k),
            key="home_active_scene",
        )
        if chosen_scene != scene_id:
            s.scene_override = chosen_scene
            st.rerun()

        clicked = render_three_viewer(
            scene_id=scene_id,
            subject=plan["subject"],
            topics=topics,
            accent=theme["accent"],
            accent2=theme["accent2"],
            simplified=bool(s.get("simplified_3d", False)),
            height=430,
            key=f"home_3d_{theme['id']}_{scene_id}",
        )
        if clicked:
            s.selected_3d_region = clicked

        sel = s.get("selected_3d_region")
        if sel:
            st.markdown(
                f"""<div class="sf-card" style="margin-top:0.65rem;">
                <span class="sf-eyebrow">Selected 3D Region</span>
                <h3 style="margin:0.2rem 0 0.35rem;">{html.escape(str(sel.get("title", "")))}</h3>
                <p style="color:var(--text-dim);margin:0;font-size:0.88rem;">{html.escape(str(sel.get("summary", "")))}</p>
                </div>""",
                unsafe_allow_html=True,
            )
            t_idx = sel.get("topicIndex")
            if isinstance(t_idx, int) and 0 <= t_idx < len(topics):
                if st.button(f"Open Lesson: {topics[t_idx]['title']} →", key="open_from_3d", type="primary"):
                    state.go("lesson", t_idx)

    # Quick Access Modules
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
