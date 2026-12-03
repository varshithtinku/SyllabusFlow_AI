"""Redesigned Practice page: animated quiz + 3D-styled flashcards for SyllabusFlow AI."""
import html
import streamlit as st
import state
import db
import study


def render():
    if not state.has_plan():
        st.info("Upload a syllabus first.")
        return

    s = st.session_state
    plan = state.get_plan()
    topics = plan["topics"]
    idx = s.current_topic if 0 <= s.current_topic < len(topics) else 0
    topic = topics[idx]
    _, theme, _ = state.get_active_ale()

    st.markdown(
        f'<div class="sf-greet"><h1>✏️ Practice &amp; Recall Lab</h1>'
        f'<p>{html.escape(topic["title"])} · {html.escape(theme["name"])}</p></div>',
        unsafe_allow_html=True,
    )

    names = [f"Topic {i + 1}: {t['title']}" for i, t in enumerate(topics)]
    sel = st.selectbox("Topic", names, index=idx)
    new_idx = names.index(sel)
    if new_idx != idx:
        state.go("practice", new_idx)

    tab_quiz, tab_flash = st.tabs(["🧠 Interactive Quiz", "🃏 3D Flashcards"])

    with tab_quiz:
        _render_quiz(topic, idx, s.user_id, plan["subject"])

    with tab_flash:
        _render_flashcards(topic, idx, s.user_id, plan["subject"])


def _render_quiz(topic: dict, idx: int, user_id: str, subject: str):
    if st.button("🔄 Generate New Quiz", key="new_quiz"):
        study.get_quiz.clear()

    with st.spinner("Loading quiz..."):
        questions = study.get_quiz(topic["title"], subject)

    if not questions:
        st.warning("Could not load quiz. Try again.")
        return

    score_key = f"quiz_score_{idx}"
    answers_key = f"quiz_answers_{idx}"
    submitted_key = f"quiz_submitted_{idx}"

    if score_key not in st.session_state:
        st.session_state[score_key] = None
        st.session_state[answers_key] = {}
        st.session_state[submitted_key] = False

    if not st.session_state[submitted_key]:
        for qi, q in enumerate(questions):
            st.markdown(
                f'<div class="sf-card" style="margin-bottom:0.65rem;">'
                f'<div class="sf-eyebrow">Question {qi + 1} of {len(questions)}</div>'
                f'<div style="font-size:1.05rem;font-weight:600;margin-top:0.35rem;">{html.escape(q["question"])}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
            choice = st.radio(
                "Answer",
                q["options"],
                key=f"q_{idx}_{qi}",
                label_visibility="collapsed",
                index=None,
            )
            st.session_state[answers_key][qi] = choice

        if st.button("Submit Quiz →", type="primary", use_container_width=True):
            correct = sum(
                1
                for qi, q in enumerate(questions)
                if st.session_state[answers_key].get(qi) == q["options"][q["answer"]]
            )
            score = int(correct / len(questions) * 100)
            st.session_state[score_key] = score
            st.session_state[submitted_key] = True
            db.log_event(user_id, idx, "quiz_attempt", str(score))
            st.rerun()
    else:
        score = st.session_state[score_key]
        verdict = "Mastery Unlocked!" if score >= 80 else ("Solid Progress!" if score >= 60 else "Keep Practicing!")
        st.markdown(
            f'<div class="sf-card" style="text-align:center;margin-bottom:1rem;">'
            f'<span class="sf-eyebrow">Quiz Results</span>'
            f'<h1 style="margin:0.3rem 0;color:var(--accent);">{score}%</h1>'
            f'<p style="margin:0;color:var(--text-dim);">{verdict}</p></div>',
            unsafe_allow_html=True,
        )
        for qi, q in enumerate(questions):
            user_ans = st.session_state[answers_key].get(qi)
            correct_ans = q["options"][q["answer"]]
            is_ok = user_ans == correct_ans
            icon = "✅" if is_ok else "❌"
            st.markdown(
                f'<div class="sf-card" style="margin-bottom:0.6rem;border-left:4px solid {"#10b981" if is_ok else "#ef4444"};">'
                f'<strong>{icon} Q{qi + 1}: {html.escape(q["question"])}</strong><br/>'
                f'<span style="color:var(--text-dim);font-size:0.88rem;">Your answer: {html.escape(str(user_ans or "None"))} · Correct: {html.escape(correct_ans)}</span><br/>'
                f'<span style="font-size:0.86rem;">{html.escape(q.get("explanation", ""))}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )
        if st.button("Retake Quiz", type="primary"):
            st.session_state[submitted_key] = False
            st.session_state[answers_key] = {}
            st.rerun()


def _render_flashcards(topic: dict, idx: int, user_id: str, subject: str):
    with st.spinner("Loading flashcards..."):
        cards = study.get_flashcards(topic["title"], subject)

    if not cards:
        st.warning("Could not load flashcards.")
        return

    card_idx_key = f"flash_idx_{idx}"
    flip_key = f"flash_flip_{idx}"
    if card_idx_key not in st.session_state:
        st.session_state[card_idx_key] = 0
        st.session_state[flip_key] = False

    ci = st.session_state[card_idx_key] % len(cards)
    card = cards[ci]
    flipped = st.session_state[flip_key]

    pct = int((ci + 1) / len(cards) * 100)
    st.markdown(
        f'<div class="sf-bar"><div class="sf-bar__fill" style="width:{pct}%"></div></div>'
        f'<span class="sf-bar__label">Card {ci + 1} of {len(cards)}</span>',
        unsafe_allow_html=True,
    )

    side_class = "sf-flash-card sf-flash-card--back" if flipped else "sf-flash-card"
    side_tag = "BACK · ANSWER" if flipped else "FRONT · PROMPT"
    body = card["back"] if flipped else card["front"]

    st.markdown(
        f'<div class="sf-flash-wrap"><div class="{side_class}">'
        f'<div class="sf-flash-tag">{side_tag}</div>'
        f'<div style="font-size:1.22rem;font-weight:600;line-height:1.45;">{html.escape(body)}</div>'
        f'</div></div>',
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("← Prev Card", use_container_width=True):
            st.session_state[card_idx_key] = (ci - 1) % len(cards)
            st.session_state[flip_key] = False
            st.rerun()
    with c2:
        if st.button("🔄 Flip Card", type="primary", use_container_width=True):
            st.session_state[flip_key] = not flipped
            st.rerun()
    with c3:
        if st.button("Next Card →", use_container_width=True):
            st.session_state[card_idx_key] = (ci + 1) % len(cards)
            st.session_state[flip_key] = False
            st.rerun()

    st.caption("Rate your recall (1 = Hard, 5 = Mastered):")
    r_cols = st.columns(5)
    for r, col in enumerate(r_cols, start=1):
        with col:
            if st.button(f"{r} ★", key=f"rate_{idx}_{ci}_{r}", use_container_width=True):
                db.log_event(user_id, idx, "flash_rate", str(r))
                st.session_state[card_idx_key] = (ci + 1) % len(cards)
                st.session_state[flip_key] = False
                st.rerun()
