"""Constants and secret retrieval."""
import os
from dotenv import load_dotenv
load_dotenv()


def get_secret(key: str) -> str:
    """Return secret from streamlit secrets (deployment) or .env (local)."""
    try:
        import streamlit as st
        val = st.secrets.get(key, "")
        if val:
            return val
    except Exception:
        pass
    return os.getenv(key, "")


LOCAL_SESSION = os.getenv("ENABLE_LOCAL_SESSION", "") == "1"
APP_BASE_URL = get_secret("APP_BASE_URL") or "http://localhost:8501"
DB_PATH = os.path.join(os.path.dirname(__file__), "syllabusflow.db")
LOCAL_USER_FILE = os.path.join(os.path.dirname(__file__), ".local_user")
MAX_SYLLABUS_CHARS = 12_000
MAX_WRONG_ATTEMPTS = 5
LOCKOUT_MINUTES = 10
