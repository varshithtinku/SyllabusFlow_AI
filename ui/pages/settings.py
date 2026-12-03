import streamlit as st
import state
import db


def render():
    s = st.session_state
    st.markdown('<div class="sf-greet"><h1>⚙️ Settings</h1></div>', unsafe_allow_html=True)

    st.markdown('<div class="sf-section"><h2>Account</h2></div>', unsafe_allow_html=True)
    st.markdown(f'**Username:** `{s.user_id}`')

    st.markdown('<div class="sf-section"><h2>Data</h2></div>', unsafe_allow_html=True)
    if state.has_plan():
        plan = state.get_plan()
        st.info(f"Current plan: **{plan['subject']}** with {len(plan['topics'])} topics.")
        if st.button("🗑️ Delete current plan", type="secondary"):
            state.set_plan(None)
            db.save_plan(s.user_id, {})
            st.success("Plan deleted.")
            st.rerun()
    else:
        st.info("No plan loaded.")

    st.markdown('<div class="sf-section"><h2>Account Actions</h2></div>', unsafe_allow_html=True)
    if st.button("🚪 Sign Out", type="primary"):
        state.sign_out()
        st.rerun()
