"""Streamlit session-state manager for SyllabusFlow AI."""
import streamlit as st
import os
from config import LOCAL_SESSION, LOCAL_USER_FILE

DEFAULT_STATE: dict = {
    "signed_in": False,
    "user_id": None,
    "page": "home",
    "plan": None,  # dict: {subject, ale, topics: [{title, description, resources, videos, notes, quiz, flashcards}]}
    "current_topic": 0,
    "search_box": "",
    "prefill_login": "",
    "theme_override": None,
    "scene_override": None,
    "reduced_motion": False,
    "simplified_3d": False,
    "selected_3d_region": None,
    "explore_3d": False,
}


def init_state():
    """Initialise all session-state keys with defaults if not already set."""
    for k, v in DEFAULT_STATE.items():
        if k not in st.session_state:
            st.session_state[k] = v


def sign_in(user_id: str):
    """Mark the session as authenticated."""
    st.session_state.signed_in = True
    st.session_state.user_id = user_id
    if LOCAL_SESSION:
        with open(LOCAL_USER_FILE, "w") as f:
            f.write(user_id)


def sign_out():
    """Clear all session state and remove any local user file."""
    for k, v in DEFAULT_STATE.items():
        st.session_state[k] = v
    if LOCAL_SESSION and os.path.exists(LOCAL_USER_FILE):
        os.remove(LOCAL_USER_FILE)


def read_local_user() -> str:
    """Return the locally persisted user_id (empty string if none)."""
    if LOCAL_SESSION and os.path.exists(LOCAL_USER_FILE):
        return open(LOCAL_USER_FILE).read().strip()
    return ""


def has_plan() -> bool:
    """Return True if a learning plan is loaded in session."""
    return bool(st.session_state.get("plan"))


def get_plan() -> dict | None:
    """Return the current learning plan dict or None."""
    return st.session_state.get("plan")


def set_plan(plan: dict | None):
    """Set the current learning plan in session."""
    st.session_state.plan = plan


def get_active_ale() -> tuple[dict, dict, str]:
    """Return (ale_meta, theme_dict, active_scene_id) for the current session."""
    from services.ale import ensure_plan_ale, classify_topic_scene
    from ui.themes import get_theme

    plan = ensure_plan_ale(get_plan())
    ale = (plan or {}).get("ale") or {
        "theme_id": "general",
        "category": "Adaptive Learning",
        "subcategory": "General",
        "scene_id": "math_surface",
        "confidence": "default",
    }
    override = st.session_state.get("theme_override")
    theme_id = override if override else ale.get("theme_id", "general")
    theme = get_theme(theme_id)

    scene_override = st.session_state.get("scene_override")
    if scene_override:
        scene_id = scene_override
    elif override:
        scene_id = theme.get("default_scene", "math_surface")
    else:
        base_scene = ale.get("scene_id") or theme.get("default_scene", "math_surface")
        topics = (plan or {}).get("topics") or []
        idx = st.session_state.get("current_topic", 0)
        active_topic = topics[idx] if 0 <= idx < len(topics) else None
        scene_id = classify_topic_scene(active_topic, (plan or {}).get("subject", ""), base_scene)

    return ale, theme, scene_id


def go(page: str, topic: int | None = None):
    """Navigate to a page and optionally set the current topic, then rerun."""
    st.session_state.page = page
    if topic is not None:
        st.session_state.current_topic = topic
    st.rerun()


def persist_plan(user_id: str):
    """Save current in-session plan to the database."""
    import db
    if has_plan():
        db.save_plan(user_id, get_plan())


def load_persisted_plan(user_id: str):
    """Load a plan from the database into session state."""
    import db
    plan = db.load_plan(user_id)
    if plan:
        st.session_state.plan = plan


