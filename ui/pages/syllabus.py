import streamlit as st
import state
import db
from config import MAX_SYLLABUS_CHARS
from services.ai import generate_roadmap
from services.youtube import search_videos
from services.pdf import extract_text


def render():
    s = st.session_state

    st.markdown('<div class="sf-greet"><h1>📄 Upload Your Syllabus</h1><p>Paste your syllabus or upload a PDF to generate your personalised learning path.</p></div>', unsafe_allow_html=True)

    tab_text, tab_pdf = st.tabs(["Paste Text", "Upload PDF"])

    syllabus_text = ""

    with tab_text:
        syllabus_text = st.text_area(
            "Paste your syllabus here",
            height=300,
            placeholder="e.g. Unit 1: Introduction to Python\n- Variables and data types\n- Control flow\n...",
            max_chars=MAX_SYLLABUS_CHARS,
        )

    with tab_pdf:
        uploaded = st.file_uploader("Upload PDF syllabus", type=["pdf"])
        if uploaded:
            with st.spinner("Extracting text from PDF..."):
                syllabus_text = extract_text(uploaded)
            if syllabus_text:
                st.success(f"✅ Extracted {len(syllabus_text)} characters from PDF.")
                with st.expander("Preview extracted text"):
                    st.text(syllabus_text[:2000])
            else:
                st.warning("Could not extract text. Try pasting manually.")

    if syllabus_text and syllabus_text.strip():
        if st.button("🚀 Generate Learning Path", type="primary", use_container_width=True):
            _generate(syllabus_text.strip(), s.user_id)

    if state.has_plan():
        plan = state.get_plan()
        st.success(f"✅ Current plan: **{plan['subject']}** — {len(plan['topics'])} topics")
        if st.button("🗑️ Clear plan and start over"):
            state.set_plan(None)
            db.save_plan(s.user_id, {})
            st.rerun()


def _generate(text: str, user_id: str):
    with st.spinner("🧠 AI is building your personalised learning roadmap..."):
        try:
            plan = generate_roadmap(text)
            st.info("🎬 Finding YouTube videos for each topic...")
            for topic in plan["topics"]:
                query = f"{plan['subject']} {topic['title']} tutorial"
                topic["videos"] = search_videos(query, max_results=4)
            state.set_plan(plan)
            db.save_plan(user_id, plan)
            st.success(f"✅ Roadmap generated: {len(plan['topics'])} topics!")
            state.go("home")
        except Exception as e:
            st.error(f"Failed to generate roadmap: {e}")
