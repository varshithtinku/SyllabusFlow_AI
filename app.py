"""SyllabusFlow: entrypoint. Sets up the page, enforces sign-in and routes to pages."""

import streamlit as st

st.set_page_config(page_title="SyllabusFlow", page_icon=":material/school:", layout="wide",
                   initial_sidebar_state="auto")

import db  # noqa: E402  (set_page_config must be the first Streamlit call)
import state  # noqa: E402
from config import get_secret  # noqa: E402
from ui.auth_page import render_auth_page, validate_user_id  # noqa: E402
from ui.themes import render_theme_css  # noqa: E402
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
    _, active_theme, _ = state.get_active_ale()
    st.markdown(render_theme_css(active_theme, reduced_motion=st.session_state.get("reduced_motion", False)), unsafe_allow_html=True)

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

    render_sidebar()
    render_topbar()
    query = (s.search_box or "").strip()
    if query and state.has_plan():
        search.render(query)
    else:
        PAGES[s.page].render()
    render_mobile_nav()


main()

