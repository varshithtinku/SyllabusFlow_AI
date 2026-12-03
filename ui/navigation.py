"""Navigation components: sidebar, topbar, mobile nav."""
import streamlit as st
import state

PAGES = [
    ("home",     "🏠",  "Home"),
    ("learning", "🗺️", "Learning Path"),
    ("videos",   "▶️", "Videos"),
    ("practice", "✏️", "Practice"),
    ("tutor",    "🤖", "AI Tutor"),
    ("progress", "📊", "Progress"),
    ("syllabus", "📄", "Syllabus"),
]


def render_sidebar():
    """Render the full sidebar with logo, navigation, and sign-out."""
    with st.sidebar:
        st.markdown(
            '<div class="sf-brand"><div class="sf-brand__mark">S</div> SyllabusFlow</div>',
            unsafe_allow_html=True,
        )
        st.markdown('<hr class="sf-rule"/>', unsafe_allow_html=True)

        s = st.session_state
        with st.container(key="sidebar_nav"):
            for page_id, icon, label in PAGES:
                btn_type = "primary" if s.page == page_id else "secondary"
                if st.button(
                    f"{icon} {label}",
                    key=f"nav_{page_id}",
                    use_container_width=True,
                    type=btn_type,
                ):
                    state.go(page_id)

        st.markdown('<hr class="sf-rule"/>', unsafe_allow_html=True)

        if st.button("⚙️ Settings", use_container_width=True):
            state.go("settings")

        if st.button("🚪 Sign Out", use_container_width=True):
            state.sign_out()
            st.rerun()


def render_topbar():
    """Render the top search bar and user popover."""
    s = st.session_state

    with st.container(key="topbar"):
        c1, c2 = st.columns([6, 1])

        with c1:
            query = st.text_input(
                "🔍",
                placeholder="Search topics...",
                label_visibility="collapsed",
                key="search_box",
                value=s.search_box,
            )
            if query and query != s.search_box:
                s.search_box = query
                state.go("search")

        with c2:
            with st.popover(f"👤 {s.user_id or ''}"):
                st.markdown(
                    f'<p class="sf-popover__id">{s.user_id}</p>',
                    unsafe_allow_html=True,
                )
                if st.button("Sign Out", use_container_width=True):
                    state.sign_out()
                    st.rerun()


def render_mobile_nav():
    """Render a compact icon-only navigation bar for mobile viewports."""
    s = st.session_state

    with st.container(key="mobile_nav"):
        cols = st.columns(len(PAGES[:5]))
        for col, (page_id, icon, label) in zip(cols, PAGES[:5]):
            with col:
                btn_type = "primary" if s.page == page_id else "secondary"
                if st.button(
                    icon,
                    key=f"mob_{page_id}",
                    use_container_width=True,
                    type=btn_type,
                    help=label,
                ):
                    state.go(page_id)
