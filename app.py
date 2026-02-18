import streamlit as st
import os
import json
import re
from json import JSONDecodeError
from typing import Any, Optional, Dict
from urllib.parse import quote
from PyPDF2 import PdfReader
import google.generativeai as genai
from googleapiclient.discovery import build
from dotenv import load_dotenv

# 1. SETUP & KEYS
load_dotenv()
try:
    # On Streamlit Cloud, use secrets; locally, this will raise and we fall back to .env
    GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY")  # type: ignore[attr-defined]
    YOUTUBE_API_KEY = st.secrets.get("YOUTUBE_API_KEY")  # type: ignore[attr-defined]
except Exception:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

if not GEMINI_API_KEY:
    st.error("Missing GEMINI_API_KEY. Add it to Streamlit Secrets (deployment) or .env (local).")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="SyllabusFlow AI", layout="wide")
with open("style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# 2. HELPER FUNCTIONS
def get_pdf_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text += page_text
    return text


def normalize_user_id(raw: str) -> str:
    s = (raw or "").strip()
    if not s:
        return ""
    if "@" in s:
        return s.lower()
    digits = re.sub(r"\D+", "", s)
    return digits or s.lower()


def is_valid_email(s: str) -> bool:
    s = (s or "").strip()
    if not s:
        return False
    return bool(re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", s))


def is_valid_phone(s: str) -> bool:
    digits = re.sub(r"\D+", "", (s or ""))
    # Accept typical international lengths, avoids random names
    return 7 <= len(digits) <= 15


def validate_user_input(raw: str) -> str:
    raw = (raw or "").strip()
    if not raw:
        return ""
    if is_valid_email(raw) or is_valid_phone(raw):
        return normalize_user_id(raw)
    return ""


def safe_read_json(path: str) -> dict:
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, JSONDecodeError):
        return {}


def atomic_write_json(path: str, data: dict) -> None:
    tmp_path = f"{path}.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp_path, path)

SESSION_FILE = "session.json"
ENABLE_LOCAL_SESSION = os.getenv("ENABLE_LOCAL_SESSION", "1").strip() == "1"


def get_lang_code(label: str) -> str:
    return {"English": "en", "Hindi": "hi", "Telugu": "te"}.get(label, "en")


def get_youtube_top_video(topic: str, lang_label: str) -> Optional[Dict[str, Any]]:
    api_key = YOUTUBE_API_KEY
    if not api_key:
        return None

    q = f"{topic} {lang_label} tutorial"
    try:
        youtube = build("youtube", "v3", developerKey=api_key)
        resp = (
            youtube.search()
            .list(
                part="snippet",
                q=q,
                type="video",
                maxResults=1,
                safeSearch="moderate",
                relevanceLanguage=get_lang_code(lang_label),
            )
            .execute()
        )
        items = resp.get("items") or []
        if not items:
            return None
        item = items[0]
        video_id = (item.get("id") or {}).get("videoId")
        title = ((item.get("snippet") or {}).get("title")) or "Suggested video"
        if not video_id:
            return None
        return {"url": f"https://www.youtube.com/watch?v={video_id}", "title": title}
    except Exception:
        return None

def save_plan(user_id: str, plan_name: str, plan: dict) -> None:
    history_file = "history.json"
    data = safe_read_json(history_file)

    user_id = normalize_user_id(user_id)
    if not user_id:
        return

    if user_id not in data:
        for existing_key in list(data.keys()):
            if normalize_user_id(existing_key) == user_id and isinstance(data.get(existing_key), dict):
                data[user_id] = data.pop(existing_key)
                break

    if user_id not in data or not isinstance(data.get(user_id), dict):
        data[user_id] = {}

    data[user_id][plan_name] = plan
    atomic_write_json(history_file, data)

def load_history(user_id: str) -> dict:
    data = safe_read_json("history.json")
    user_id = normalize_user_id(user_id)
    user_data = data.get(user_id, {})
    if not user_data:
        for existing_key, existing_val in data.items():
            if normalize_user_id(existing_key) == user_id and isinstance(existing_val, dict):
                user_data = existing_val
                break
    return user_data if isinstance(user_data, dict) else {}


def coerce_plan_obj(value) -> dict:
    if isinstance(value, dict):
        topics = value.get("topics")
        if isinstance(topics, list):
            return value
        if isinstance(value.get("topics"), str):
            return {"topics": [value["topics"]]}
        return {"topics": []}
    if isinstance(value, list):
        return {"topics": value}
    return {"topics": []}


def get_query_user() -> str:
    try:
        qp = st.query_params.get("user")
        if isinstance(qp, list):
            qp = qp[0] if qp else ""
        return normalize_user_id(qp or "")
    except Exception:
        qp = st.experimental_get_query_params().get("user", [""])
        return normalize_user_id(qp[0] if qp else "")


def set_query_user(user_id: str) -> None:
    user_id = normalize_user_id(user_id)
    try:
        if user_id:
            st.query_params["user"] = user_id
        else:
            st.query_params.pop("user", None)
    except Exception:
        if user_id:
            st.experimental_set_query_params(user=user_id)
        else:
            st.experimental_set_query_params()

def load_local_session() -> dict:
    if not ENABLE_LOCAL_SESSION:
        return {}
    return safe_read_json(SESSION_FILE)


def save_local_session(session: dict) -> None:
    if not ENABLE_LOCAL_SESSION:
        return
    atomic_write_json(SESSION_FILE, session or {})


def set_local_signed_in_user(user_id: str) -> None:
    session = load_local_session()
    session["user_id"] = normalize_user_id(user_id)
    save_local_session(session)


def clear_local_session() -> None:
    if not ENABLE_LOCAL_SESSION:
        return
    save_local_session({})


def set_local_last_plan(plan_name: str) -> None:
    session = load_local_session()
    session["last_plan_name"] = plan_name or ""
    save_local_session(session)


def set_local_last_topic(topic_key: str) -> None:
    session = load_local_session()
    session["last_topic_key"] = topic_key or ""
    save_local_session(session)


def restore_last_state_for_user(user_id: str) -> None:
    """Restore last plan + progress for this user if available."""
    session = load_local_session()
    last_plan = session.get("last_plan_name") or ""
    if not last_plan:
        return
    user_past_data = load_history(user_id)
    if not user_past_data or last_plan not in user_past_data:
        return
    plan_obj = coerce_plan_obj(user_past_data[last_plan])
    st.session_state.current_plan_name = last_plan
    st.session_state.current_topics = plan_obj.get("topics", [])
    st.session_state.topic_notes = plan_obj.get("notes", {}) or {}
    st.session_state.youtube_suggestions = plan_obj.get("youtube", {}) or {}
    st.session_state.topic_done = plan_obj.get("done", {}) or {}
    st.session_state.last_topic_key = session.get("last_topic_key", "") or ""


def persist_current_plan() -> None:
    if not st.session_state.get("current_plan_name"):
        return
    save_plan(
        st.session_state.user_id,
        st.session_state.current_plan_name,
        {
            "topics": st.session_state.current_topics or [],
            "lang": st.session_state.get("lang_input", "English"),
            "days": int(st.session_state.get("days_input", 5)),
            "notes": st.session_state.topic_notes or {},
            "youtube": st.session_state.youtube_suggestions or {},
            "done": st.session_state.topic_done or {},
        },
    )
    set_local_signed_in_user(st.session_state.user_id)
    set_local_last_plan(st.session_state.current_plan_name)


def on_done_change(topic_key: str, checkbox_key: str) -> None:
    done_map = dict(st.session_state.topic_done or {})
    done_map[topic_key] = bool(st.session_state.get(checkbox_key, False))
    st.session_state.topic_done = done_map
    set_local_last_topic(topic_key)
    st.session_state.last_topic_key = topic_key
    persist_current_plan()


# 3. SESSION INITIALIZATION
if 'signed_in' not in st.session_state:
    st.session_state.signed_in = False
if 'user_id' not in st.session_state:
    st.session_state.user_id = ""
if 'current_topics' not in st.session_state:
    st.session_state.current_topics = []
if 'current_plan_name' not in st.session_state:
    st.session_state.current_plan_name = ""
if 'topic_notes' not in st.session_state:
    st.session_state.topic_notes = {}
if 'youtube_suggestions' not in st.session_state:
    st.session_state.youtube_suggestions = {}
if 'topic_done' not in st.session_state:
    st.session_state.topic_done = {}
if 'last_topic_key' not in st.session_state:
    st.session_state.last_topic_key = ""
if 'prefill_login' not in st.session_state:
    st.session_state.prefill_login = ""

if not st.session_state.signed_in:
    # "Stay signed-in" should only apply to the same device (local session file).
    # A shared link (query param) should only prefill login and still require user action.
    local = load_local_session()
    local_user = validate_user_input(local.get("user_id", ""))
    if local_user:
        st.session_state.signed_in = True
        st.session_state.user_id = local_user
        set_query_user(local_user)
        restore_last_state_for_user(local_user)
    else:
        qp_user = get_query_user()
        qp_user_valid = validate_user_input(qp_user)
        if qp_user_valid:
            st.session_state.prefill_login = qp_user_valid

# 4. SIGN-IN PAGE
if not st.session_state.signed_in:
    st.markdown("<div class='glass-card' style='text-align:center;'>", unsafe_allow_html=True)
    st.title("💎 SyllabusFlow AI")
    if "login_user_input" not in st.session_state and st.session_state.prefill_login:
        st.session_state.login_user_input = st.session_state.prefill_login

    user_input = st.text_input("Enter Email or Mobile Number", key="login_user_input")
    if st.session_state.prefill_login:
        st.caption("Link detected — please confirm your login to continue.")
    if st.button("Start My Roadmap"):
        user_id = validate_user_input(user_input)
        if user_id:
            st.session_state.signed_in = True
            st.session_state.user_id = user_id
            set_query_user(user_id)
            set_local_signed_in_user(user_id)
            restore_last_state_for_user(user_id)
            st.rerun()
        else:
            st.error("Please enter a valid email (example@domain.com) or a valid mobile number.")
    st.markdown("</div>", unsafe_allow_html=True)

# 5. MAIN DASHBOARD
else:
    st.sidebar.title(f"Hi, {st.session_state.user_id}")
    base_url = os.getenv("APP_BASE_URL", "").strip().rstrip("/")
    share_path = f"?user={st.session_state.user_id}"
    share_link = f"{base_url}/{share_path}" if base_url else share_path
    st.sidebar.caption("Share link (opens directly to your history):")
    st.sidebar.code(share_link)

    if st.sidebar.button("Sign out"):
        st.session_state.signed_in = False
        st.session_state.user_id = ""
        st.session_state.current_topics = []
        st.session_state.current_plan_name = ""
        st.session_state.topic_notes = {}
        st.session_state.youtube_suggestions = {}
        st.session_state.topic_done = {}
        st.session_state.last_topic_key = ""
        set_query_user("")
        clear_local_session()
        st.rerun()
    
    # HISTORY SECTION
    user_past_data = load_history(st.session_state.user_id)
    if user_past_data:
        st.sidebar.subheader("Your History")
        past_plan = st.sidebar.selectbox("Reload Previous Plan", ["Select..."] + list(user_past_data.keys()))
        if st.sidebar.button("Load Plan") and past_plan != "Select...":
            plan_obj = coerce_plan_obj(user_past_data[past_plan])
            st.session_state.current_plan_name = past_plan
            st.session_state.current_topics = plan_obj.get("topics", [])
            st.session_state.topic_notes = plan_obj.get("notes", {}) or {}
            st.session_state.youtube_suggestions = plan_obj.get("youtube", {}) or {}
            st.session_state.topic_done = plan_obj.get("done", {}) or {}

    st.title("Your Personalized AI Roadmap")
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        pdf = st.file_uploader("Upload Syllabus (PDF)", type="pdf", key="pdf_input")
    with col2:
        days = st.number_input("Study Time (Days)", min_value=1, value=5, key="days_input")
    with col3:
        lang = st.selectbox("Language", ["English", "Hindi", "Telugu"], key="lang_input")

    # GENERATE PLAN
    if pdf and st.button("Generate AI Roadmap"):
        with st.spinner("Gemini is reading your syllabus..."):
            raw_text = get_pdf_text(pdf)
            prompt = f"Extract {days} main study topics from this syllabus: {raw_text}. Return only the list of topics, one per line."
            response = model.generate_content(prompt)
            topics = [t.strip(" -\t\r") for t in response.text.split("\n") if t.strip()]
            st.session_state.current_topics = topics
            st.session_state.current_plan_name = pdf.name
            st.session_state.topic_notes = {}
            st.session_state.youtube_suggestions = {}
            st.session_state.topic_done = {}
            save_plan(
                st.session_state.user_id,
                pdf.name,
                {"topics": topics, "lang": lang, "days": int(days), "notes": {}, "youtube": {}, "done": {}},
            )

    # DISPLAY ROADMAP
    if st.session_state.current_topics:
        total_topics = len(st.session_state.current_topics)
        done_count = sum(1 for v in (st.session_state.topic_done or {}).values() if v)
        progress = (done_count / total_topics) if total_topics else 0.0

        top_left, top_right = st.columns([2, 1])
        with top_left:
            st.progress(progress)
            st.caption(f"Progress: {done_count}/{total_topics} topics completed")
        with top_right:
            st.markdown("<div class='study-card'><b>Quick actions</b></div>", unsafe_allow_html=True)

        filter_col1, filter_col2, filter_col3 = st.columns([2, 1, 1])
        with filter_col1:
            topic_filter = st.text_input("Search topics", placeholder="Type to filter…", key="topic_filter")
        with filter_col2:
            show_pending_only = st.toggle("Pending only", value=False, key="pending_only")
        with filter_col3:
            if st.button("✅ Mark all done"):
                done_map = dict(st.session_state.topic_done or {})
                for i, topic in enumerate(st.session_state.current_topics):
                    done_map[f"{i}:{topic}"] = True
                st.session_state.topic_done = done_map
                persist_current_plan()
                st.rerun()

        if st.button("🎯 Suggest 1 YouTube video per topic"):
            with st.spinner("Finding the best YouTube video for each topic..."):
                suggestions = dict(st.session_state.youtube_suggestions or {})
                for topic in st.session_state.current_topics:
                    if topic not in suggestions:
                        top = get_youtube_top_video(topic, lang)
                        if top:
                            suggestions[topic] = top
                st.session_state.youtube_suggestions = suggestions
                persist_current_plan()

        # Download Option
        full_plan = "\n".join(st.session_state.current_topics)
        st.download_button("📥 Download This Plan", full_plan, file_name="study_plan.txt")

        for i, topic in enumerate(st.session_state.current_topics):
            if topic_filter and topic_filter.strip().lower() not in topic.lower():
                continue

            topic_key = f"{i}:{topic}"
            checkbox_key = f"done_{i}"
            existing_done = bool((st.session_state.topic_done or {}).get(topic_key, False))
            if show_pending_only and existing_done:
                continue

            st.markdown(f"<div class='study-card'>", unsafe_allow_html=True)
            status_badge = "✅" if existing_done else "⏳"
            is_last = (st.session_state.get("last_topic_key", "") == topic_key)
            if is_last:
                st.caption("Resume point: last activity here")
            st.subheader(f"{status_badge} Day {i+1}: {topic}")
            
            # AUTOMATED LINKS
            gemini_prompt = f"Explain {topic} in {lang}. Give a beginner-friendly explanation and 3 quick examples."
            gemini_link = f"https://gemini.google.com/app?prompt={quote(gemini_prompt)}"
            youtube_link = f"https://www.youtube.com/results?search_query={topic}+{lang}+tutorial"
            
            btn1, btn2, btn3, btn4 = st.columns([2, 2, 2, 1])
            with btn1:
                st.link_button("💎 Open Gemini", gemini_link)
            with btn2:
                suggested = (st.session_state.youtube_suggestions or {}).get(topic)
                if isinstance(suggested, dict) and suggested.get("url"):
                    st.link_button("⭐ Suggested YouTube Video", suggested["url"])
                else:
                    st.link_button("⭐ Suggested YouTube Video", youtube_link)
            with btn3:
                st.link_button("📺 More Videos (YouTube Search)", youtube_link)
            with btn4:
                st.checkbox(
                    "Done",
                    key=checkbox_key,
                    value=existing_done,
                    on_change=on_done_change,
                    args=(topic_key, checkbox_key),
                )

            with st.expander("📌 Notes (auto-generated, saved in history)", expanded=is_last):
                existing_note = (st.session_state.topic_notes or {}).get(topic, "")
                if existing_note:
                    st.write(existing_note)
                if st.button("Generate notes for this topic", key=f"gen_note_{i}"):
                    with st.spinner("Generating notes with Gemini..."):
                        resp = model.generate_content(gemini_prompt)
                        note = (resp.text or "").strip()
                        notes = dict(st.session_state.topic_notes or {})
                        notes[topic] = note
                        st.session_state.topic_notes = notes
                        set_local_last_topic(topic_key)
                        st.session_state.last_topic_key = topic_key
                        persist_current_plan()
                        st.rerun()

                st.code(gemini_prompt)
            st.markdown("</div>", unsafe_allow_html=True)