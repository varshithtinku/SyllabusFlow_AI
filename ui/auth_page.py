"""Authentication page for SyllabusFlow AI."""
import re
import time
import streamlit as st
import db
import state
from auth import hash_pin, verify_pin, validate_pin_format
from config import MAX_WRONG_ATTEMPTS, LOCKOUT_MINUTES


def validate_user_id(uid: str) -> str:
    """Return cleaned (lowercase) user_id or empty string if invalid.

    Valid: 3-24 characters, letters/numbers/underscore only.
    """
    uid = uid.strip().lower()
    if re.match(r'^[a-z0-9_]{3,24}$', uid):
        return uid
    return ""


def render_auth_page():
    """Render the full sign-in / registration page."""
    st.markdown('<div class="st-key-auth_card">', unsafe_allow_html=True)
    _, col, _ = st.columns([1, 2, 1])

    with col:
        st.markdown(
            '<div class="sf-brand sf-brand--large">'
            '<div class="sf-brand__mark">S</div> SyllabusFlow'
            "</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p class="sf-auth__sub">Your AI learning companion</p>',
            unsafe_allow_html=True,
        )

        tab_login, tab_register = st.tabs(["Sign In", "Create Account"])

        with tab_login:
            _render_login()

        with tab_register:
            _render_register()

    st.markdown("</div>", unsafe_allow_html=True)


def _render_login():
    prefill = st.session_state.get("prefill_login", "")

    with st.form("login_form"):
        uid = st.text_input("Username", value=prefill, placeholder="your_username")
        pin = st.text_input("PIN", type="password", placeholder="Your PIN")
        submitted = st.form_submit_button(
            "Sign In", use_container_width=True, type="primary"
        )

    if submitted:
        clean_uid = validate_user_id(uid)
        if not clean_uid:
            st.error(
                "Username must be 3-24 characters (letters, numbers, underscore)."
            )
            return

        user = db.get_user(clean_uid)
        if not user:
            st.error("Account not found. Please register first.")
            return

        # Check lockout
        if user["locked_until"] and time.time() < user["locked_until"]:
            remaining = int((user["locked_until"] - time.time()) / 60) + 1
            st.error(f"Account locked. Try again in {remaining} minute(s).")
            return

        if verify_pin(pin, user["pin_hash"], user["pin_salt"]):
            db.reset_wrong_attempts(clean_uid)
            state.sign_in(clean_uid)
            state.load_persisted_plan(clean_uid)
            st.rerun()
        else:
            db.record_wrong_attempt(clean_uid)
            updated = db.get_user(clean_uid)
            attempts = updated["wrong_attempts"]
            remaining_attempts = MAX_WRONG_ATTEMPTS - attempts
            if remaining_attempts <= 0:
                st.error(
                    f"Too many wrong attempts. Account locked for {LOCKOUT_MINUTES} minutes."
                )
            else:
                st.error(f"Wrong PIN. {remaining_attempts} attempt(s) remaining.")


def _render_register():
    with st.form("register_form"):
        uid = st.text_input("Choose a username", placeholder="e.g. john_doe")
        pin = st.text_input(
            "Choose a PIN", type="password", placeholder="4-8 characters"
        )
        pin2 = st.text_input("Confirm PIN", type="password", placeholder="Repeat PIN")
        submitted = st.form_submit_button(
            "Create Account", use_container_width=True, type="primary"
        )

    if submitted:
        clean_uid = validate_user_id(uid)
        if not clean_uid:
            st.error("Username: 3-24 chars, letters/numbers/underscore only.")
            return

        err = validate_pin_format(pin)
        if err:
            st.error(err)
            return

        if pin != pin2:
            st.error("PINs do not match.")
            return

        if db.user_exists(clean_uid):
            st.error("Username already taken. Choose another.")
            return

        h, s = hash_pin(pin)
        db.create_user(clean_uid, h, s)
        state.sign_in(clean_uid)
        st.success("Account created! Welcome to SyllabusFlow.")
        st.rerun()
