"""Subject-adaptive Learning Path / Roadmap page for SyllabusFlow AI."""
import html
import streamlit as st
import state
from services.progress import get_topic_progress

ROADMAP_TITLES = {
    "pipeline": ("Execution Pipeline", "Module"),
    "orbital": ("Orbital Exploration Path", "Sector"),
    "organic": ("Biological Systems Pathway", "System"),
    "lattice": ("Molecular Synthesis Lattice", "Node"),
    "theorem": ("Axiom & Theorem Progression", "Theorem"),
    "vector": ("Mechanics & Field Progression", "Experiment"),
    "schematic": ("Engineering Schematic", "Stage"),
    "chronicle": ("Historical Chronicle", "Era"),
    "expedition": ("Global Expedition Route", "Waypoint"),
    "chapters": ("Curated Chapter Arc", "Chapter"),
    "milestone": ("Learning Roadmap", "Topic"),
}


def render():
    if not state.has_plan():
        st.markdown('<div class="sf-greet"><h1>🗺️ Learning Path</h1><p>Upload a syllabus to generate your adaptive roadmap.</p></div>', unsafe_allow_html=True)
        if st.button("📄 Upload Syllabus →", type="primary"):
            state.go("syllabus")
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan["topics"]
    _, theme, _ = state.get_active_ale()
    r_title, unit_label = ROADMAP_TITLES.get(theme.get("roadmap_style", "milestone"), ("Learning Roadmap", "Topic"))

    st.markdown(
        f'<div class="sf-greet"><h1>{html.escape(r_title)}</h1>'
        f'<p>{html.escape(plan["subject"])} — {len(topics)} interconnected {unit_label.lower()}s · {html.escape(theme["name"])}</p></div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sf-roadmap-rail">', unsafe_allow_html=True)
    for i, topic in enumerate(topics):
        prog = get_topic_progress(s.user_id, i)
        is_done = prog["completed"]
        is_current = i == s.current_topic

        if is_done:
            status = "✅ Completed"
            badge_color = "#10b981"
        elif is_current:
            status = "📍 Active Mission"
            badge_color = theme["accent"]
        else:
            status = "⏳ Upcoming"
            badge_color = "#64748b"

        mastery = prog["mastery"]
        prereqs = topic.get("prerequisites") or []
        prereq_html = f'<div style="font-size:0.78rem;color:var(--text-dim);margin-top:0.35rem;">Prerequisites: {html.escape(", ".join(str(p) for p in prereqs))}</div>' if prereqs else ""

        st.markdown(
            f"""<div class="sf-card" style="margin-bottom:0.85rem;border-left:4px solid {badge_color};">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;flex-wrap:wrap;">
                <span class="sf-eyebrow">{html.escape(unit_label)} {i + 1} · {status}</span>
                <span style="font-family:var(--font-mono);font-size:0.8rem;color:var(--accent);">{mastery}% mastery</span>
            </div>
            <h3 style="margin:0.3rem 0 0.4rem;">{html.escape(topic["title"])}</h3>
            <p style="color:var(--text-dim);margin:0;font-size:0.9rem;">{html.escape(topic.get("description", "")[:220])}</p>
            {prereq_html}
            <div class="sf-bar" style="margin-top:0.65rem;height:6px;"><div class="sf-bar__fill" style="width:{mastery}%"></div></div>
            </div>""",
            unsafe_allow_html=True,
        )

        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("📖 Open Lesson", key=f"open_{i}", use_container_width=True, type="primary" if is_current else "secondary"):
                state.go("lesson", i)
        with c2:
            if st.button("✏️ Practice", key=f"prac_{i}", use_container_width=True):
                state.go("practice", i)
        with c3:
            if st.button("🤖 Ask Tutor", key=f"tut_{i}", use_container_width=True):
                state.go("tutor", i)
    st.markdown('</div>', unsafe_allow_html=True)
