"""Practice page: quiz + flashcards for SyllabusFlow AI."""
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
    idx = s.current_topic
    if idx >= len(topics):
        idx = 0
    topic = topics[idx]

    st.markdown(
        f'<div class="sf-greet"><h1>✏️ Practice</h1>'
        f"<p>{topic['title']}</p></div>",
        unsafe_allow_html=True,
    )

    # Topic selector
    names = [f"Topic {i + 1}: {t['title']}" for i, t in enumerate(topics)]
    sel = st.selectbox("Topic", names, index=idx)
    new_idx = names.index(sel)
    if new_idx != idx:
        state.go("practice", new_idx)

    tab_quiz, tab_flash = st.tabs(["Quiz", "Flashcards"])

    with tab_quiz:
        _render_quiz(topic, idx, s.user_id, plan["subject"])

    with tab_flash:
        _render_flashcards(topic, idx, s.user_id, plan["subject"])


def _render_quiz(topic: dict, idx: int, user_id: str, subject: str):
    if st.button("🔄 New Quiz", key="new_quiz"):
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
                f'<div class="sf-quiz__meta">Question {qi + 1} of {len(questions)}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="sf-quiz__question">{q["question"]}</div>',
                unsafe_allow_html=True,
            )
            with st.container(key=f"quiz_options_{idx}_{qi}"):
                choice = st.radio(
                    "",
                    q["options"],
                    key=f"q_{idx}_{qi}",
                    label_visibility="collapsed",
                    index=None,
                )
                st.session_state[answers_key][qi] = choice
            st.markdown("---")

        if st.button("Submit Quiz", type="primary", use_container_width=True):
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
        if score >= 80:
            verdict = "Excellent! 🎉"
        elif score >= 60:
            verdict = "Good job! 👍"
        else:
            verdict = "Keep practicing! 💪"

        st.markdown(
            f'<div class="sf-result">'
            f'<div class="sf-result__score">{score}<small>/100</small></div>'
            f'<div class="sf-result__verdict">{verdict}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )

        # Review answers
        for qi, q in enumerate(questions):
            user_ans = st.session_state[answers_key].get(qi)
            correct_ans = q["options"][q["answer"]]
            is_correct = user_ans == correct_ans
            cls = "ok" if is_correct else "bad"
            icon = "✅" if is_correct else "❌"
            st.markdown(
                f'<div class="sf-feedback {cls}">'
                f"<strong>{icon} Q{qi + 1}:</strong> {q['question']}<br>"
                f"<em>Your answer:</em> {user_ans or '—'} | <em>Correct:</em> {correct_ans}<br>"
                f"<small>{q.get('explanation', '')}</small></div>",
                unsafe_allow_html=True,
            )

        if st.button("Retake Quiz", use_container_width=True):
            st.session_state[submitted_key] = False
            st.session_state[score_key] = None
            st.rerun()


def _render_flashcards(topic: dict, idx: int, user_id: str, subject: str):
    with st.spinner("Loading flashcards..."):
        cards = study.get_flashcards(topic["title"], subject)

    if not cards:
        st.warning("Could not load flashcards.")
        return

    card_idx_key = f"flash_idx_{idx}"
    revealed_key = f"flash_revealed_{idx}"

    if card_idx_key not in st.session_state:
        st.session_state[card_idx_key] = 0
        st.session_state[revealed_key] = False

    ci = st.session_state[card_idx_key]
    if ci >= len(cards):
        ci = 0
        st.session_state[card_idx_key] = 0

    card = cards[ci]
    revealed = st.session_state[revealed_key]

    st.markdown(
        f'<div class="sf-flash__count">Card {ci + 1} of {len(cards)}</div>',
        unsafe_allow_html=True,
    )

    if not revealed:
        st.markdown(
            f'<div class="sf-flash">'
            f'<div class="sf-flash__label">FRONT</div>'
            f'<div class="sf-flash__text">{card["front"]}</div>'
            f'<div class="sf-flash__hint">Click to reveal answer</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
        if st.button("Reveal Answer", use_container_width=True, type="primary"):
            st.session_state[revealed_key] = True
            st.rerun()
    else:
        st.markdown(
            f'<div class="sf-flash is-revealed">'
            f'<div class="sf-flash__label">ANSWER</div>'
            f'<div class="sf-flash__text">{card["back"]}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
        st.markdown("**Rate your recall:**")
        cols = st.columns(5)
        ratings = ["😕 1", "😐 2", "🙂 3", "😊 4", "🎯 5"]
        for col, (r, label) in zip(cols, enumerate(ratings, 1)):
            with col:
                if st.button(label, use_container_width=True, key=f"rate_{idx}_{ci}_{r}"):
                    db.log_event(user_id, idx, "flash_rate", str(r))
                    st.session_state[card_idx_key] = (ci + 1) % len(cards)
                    st.session_state[revealed_key] = False
                    st.rerun()
