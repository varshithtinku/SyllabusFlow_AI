"""SyllabusFlow: entrypoint. Sets up the page, enforces sign-in, renders 3D ALE background and routes to pages."""

import streamlit as st

st.set_page_config(page_title="SyllabusFlow", page_icon=":material/school:", layout="wide",
                   initial_sidebar_state="auto")

import db  # noqa: E402  (set_page_config must be the first Streamlit call)
import state  # noqa: E402
from config import get_secret  # noqa: E402
from ui.auth_page import render_auth_page, validate_user_id  # noqa: E402
from ui.themes import render_theme_css  # noqa: E402
from ui.three_viewer import render_three_viewer  # noqa: E402
from ui.navigation import render_mobile_nav, render_sidebar, render_topbar  # noqa: E402
from ui.pages import home, learning, lesson, practice, progress, search, settings, syllabus, tutor, videos  # noqa: E402

PAGES = {
    "home": home, "learning": learning, "videos": videos, "practice": practice, "tutor": tutor,
    "progress": progress, "syllabus": syllabus, "settings": settings, "lesson": lesson,
}


def load_styles() -> None:
    with open("style.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def main() -> None:
    load_styles()
    db.init_db()
    db.migrate_legacy_json("history.json")
    state.init_state()

    _, active_theme, active_scene = state.get_active_ale()
    st.markdown(
        render_theme_css(active_theme, reduced_motion=st.session_state.get("reduced_motion", False)),
        unsafe_allow_html=True,
    )

    if not get_secret("GEMINI_API_KEY"):
        st.error("Missing GEMINI_API_KEY. Add it to Streamlit secrets (deployment) or your .env file (local).")
        st.stop()

    s = st.session_state
    if not s.signed_in:
        remembered = validate_user_id(state.read_local_user())
        if remembered and db.user_exists(remembered):
            state.sign_in(remembered)
            st.rerun()
        linked = validate_user_id(st.query_params.get("user", ""))
        if linked:
            s.prefill_login = linked
        render_auth_page()
        st.stop()

    # Global full-screen interactive 3D background (auto-changes per subject & active topic)
    plan = state.get_plan() or {}
    topics = plan.get("topics") or []
    clicked_3d = render_three_viewer(
        scene_id=active_scene,
        subject=plan.get("subject", "Adaptive Preview"),
        topics=topics,
        accent=active_theme["accent"],
        accent2=active_theme["accent2"],
        simplified=bool(s.get("simplified_3d", False)),
        height=0,
        key="global_3d_bg",
    )
    if clicked_3d:
        s.selected_3d_region = clicked_3d

    render_sidebar()
    render_topbar()

    if s.get("explore_3d", False):
        c1, c2 = st.columns([1.4, 3])
        with c1:
            if st.button("← Back to Dashboard", type="primary", use_container_width=True):
                s.explore_3d = False
                st.rerun()
        sel = s.get("selected_3d_region")
        if sel:
            st.markdown(
                f'<div class="sf-card" style="max-width:420px;margin-top:0.5rem;">'
                f'<span class="sf-eyebrow">3D Inspection</span>'
                f'<h3 style="margin:0.2rem 0;">{sel.get("title", "")}</h3>'
                f'<p style="color:var(--text-dim);margin:0;font-size:0.88rem;">{sel.get("summary", "")}</p>'
                f'</div>',
                unsafe_allow_html=True,
            )
            t_idx = sel.get("topicIndex")
            if isinstance(t_idx, int) and 0 <= t_idx < len(topics):
                if st.button(f"Open Lesson: {topics[t_idx]['title']} →", key="explore_open_lesson"):
                    s.explore_3d = False
                    state.go("lesson", t_idx)
        render_mobile_nav()
        return

    query = (s.search_box or "").strip()
    if query and state.has_plan():
        search.render(query)
    else:
        PAGES[s.page].render()
    render_mobile_nav()


main()
