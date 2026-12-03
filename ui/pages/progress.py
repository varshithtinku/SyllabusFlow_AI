"""Real-data Learning Analytics & Achievements page for SyllabusFlow AI."""
import html
import streamlit as st
import state
from services.progress import get_overall_progress, get_topic_progress, get_study_streak


def render():
    if not state.has_plan():
        st.markdown('<div class="sf-empty"><h3>No analytics yet</h3><p>Upload your syllabus to start tracking real progress.</p></div>', unsafe_allow_html=True)
        if st.button("📄 Upload Syllabus", type="primary"):
            state.go("syllabus")
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan.get("topics", [])
    prog = get_overall_progress(s.user_id, len(topics))
    streak = get_study_streak(s.user_id)
    _, theme, _ = state.get_active_ale()
    completion_pct = int(prog["topics_done"] / max(prog["num_topics"], 1) * 100)

    st.markdown(
        f'<div class="sf-greet"><h1>📊 Learning Analytics</h1>'
        f'<p>{html.escape(plan["subject"])} · {html.escape(theme["name"])}</p></div>',
        unsafe_allow_html=True,
    )

    st.markdown(f'''<div class="sf-stats">
    <div class="sf-stat"><div class="sf-stat__label">Completion</div><div class="sf-stat__value">{completion_pct}%</div></div>
    <div class="sf-stat"><div class="sf-stat__label">Topics Done</div><div class="sf-stat__value">{prog["topics_done"]}/{prog["num_topics"]}</div></div>
    <div class="sf-stat"><div class="sf-stat__label">Average Mastery</div><div class="sf-stat__value">{prog["avg_mastery"]}%</div></div>
    <div class="sf-stat"><div class="sf-stat__label">Study Streak</div><div class="sf-stat__value">{streak}d</div></div>
    </div>''', unsafe_allow_html=True)

    # Real Achievements computed strictly from actual user activity
    achievements = []
    if prog["total_events"] >= 1:
        achievements.append(("🚀 First Launch", "Started learning in SyllabusFlow"))
    if prog["topics_done"] >= 1:
        achievements.append(("✅ Topic Finisher", f"Completed {prog['topics_done']} topic(s)"))
    if prog["avg_mastery"] >= 80:
        achievements.append(("🏆 High Mastery", f"{prog['avg_mastery']}% average mastery"))
    if streak >= 3:
        achievements.append(("🔥 Consistent Streak", f"{streak}-day active study streak"))

    if achievements:
        st.markdown('<div class="sf-section"><h2>Earned Achievements</h2></div>', unsafe_allow_html=True)
        a_cols = st.columns(len(achievements))
        for col, (a_title, a_desc) in zip(a_cols, achievements):
            with col:
                st.markdown(
                    f'<div class="sf-card"><strong>{a_title}</strong>'
                    f'<div style="color:var(--text-dim);font-size:0.84rem;margin-top:0.2rem;">{a_desc}</div></div>',
                    unsafe_allow_html=True,
                )

    st.markdown('<div class="sf-section"><h2>Weekly Study Activity</h2></div>', unsafe_allow_html=True)
    act = prog["activity_week"]
    max_act = max((v for _, v in act), default=1) or 1
    cols_html = ""
    for day, val in act:
        h = max(10, int(val / max_act * 115))
        on = " on" if val > 0 else ""
        cols_html += f'<div class="sf-act__col"><i class="{on.strip()}" style="height:{h}px"></i><span>{day} ({val})</span></div>'
    st.markdown(f'<div class="sf-card"><div class="sf-act">{cols_html}</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="sf-section"><h2>Topic Mastery Breakdown</h2></div>', unsafe_allow_html=True)
    for i, topic in enumerate(topics):
        tp = get_topic_progress(s.user_id, i)
        pct = tp["mastery"]
        st.markdown(f'''<div class="sf-mrow">
        <div class="sf-mrow__name">Topic {i + 1}: {html.escape(topic["title"][:34])}</div>
        <div class="sf-mrow__bar"><div class="sf-bar"><div class="sf-bar__fill" style="width:{pct}%"></div></div></div>
        <div class="sf-mrow__pct">{pct}%</div>
        </div>''', unsafe_allow_html=True)
