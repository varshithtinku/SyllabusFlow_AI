import streamlit as st
import state
from services.progress import get_overall_progress, get_topic_progress


def render():
    if not state.has_plan():
        st.markdown('<div class="sf-empty"><h3>No progress yet</h3><p>Upload your syllabus to start tracking your progress.</p></div>', unsafe_allow_html=True)
        if st.button("📄 Upload Syllabus", type="primary"):
            state.go("syllabus")
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan.get("topics", [])
    prog = get_overall_progress(s.user_id, len(topics))

    st.markdown('<div class="sf-greet"><h1>📊 Progress</h1></div>', unsafe_allow_html=True)

    st.markdown(f'''<div class="sf-stats">
    <div class="sf-stat"><div class="sf-stat__label">Topics Completed</div><div class="sf-stat__value">{prog["topics_done"]}/{prog["num_topics"]}</div></div>
    <div class="sf-stat"><div class="sf-stat__label">Average Mastery</div><div class="sf-stat__value">{prog["avg_mastery"]}%</div></div>
    <div class="sf-stat"><div class="sf-stat__label">Total Activities</div><div class="sf-stat__value">{prog["total_events"]}</div></div>
    </div>''', unsafe_allow_html=True)

    st.markdown('<div class="sf-section"><h2>Activity This Week</h2></div>', unsafe_allow_html=True)
    act = prog["activity_week"]
    max_act = max((v for _, v in act), default=1) or 1
    cols_html = ""
    for day, val in act:
        h = max(8, int(val / max_act * 110))
        on = " on" if val > 0 else ""
        cols_html += f'<div class="sf-act__col"><i class="{on.strip()}" style="height:{h}px"></i><span>{day}</span></div>'
    st.markdown(f'<div class="sf-act">{cols_html}</div>', unsafe_allow_html=True)

    st.markdown('<div class="sf-section"><h2>Topic Mastery</h2></div>', unsafe_allow_html=True)
    for i, topic in enumerate(topics):
        tp = get_topic_progress(s.user_id, i)
        pct = tp["mastery"]
        st.markdown(f'''<div class="sf-mrow">
        <div class="sf-mrow__name">Topic {i+1}: {topic["title"][:30]}</div>
        <div class="sf-mrow__bar"><div class="sf-bar"><div class="sf-bar__fill" style="width:{pct}%"></div></div></div>
        <div class="sf-mrow__pct">{pct}%</div>
        </div>''', unsafe_allow_html=True)
