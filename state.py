"""Streamlit session-state manager for SyllabusFlow AI."""
import streamlit as st
import os
from config import LOCAL_SESSION, LOCAL_USER_FILE

DEFAULT_STATE: dict = {
    "signed_in": False,
    "user_id": None,
    "page": "home",
    "plan": None,  # dict: {subject, topics: [{title, description, resources, videos, notes, quiz, flashcards}]}
    "current_topic": 0,
    "search_box": "",
    "prefill_login": "",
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
