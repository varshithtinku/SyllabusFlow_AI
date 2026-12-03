"""Settings page with Adaptive Learning Environment (ALE) & 3D controls."""
import streamlit as st
import state
import db
from ui.themes import THEME_REGISTRY, SCENE_LABELS


def render():
    s = st.session_state
    ale, theme, scene_id = state.get_active_ale()

    st.markdown(
        '<div class="sf-greet"><h1>⚙️ Settings & Environment</h1>'
        '<p>Customize your Adaptive Learning Environment, 3D controls, and account.</p></div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sf-section"><h2>Adaptive Learning Environment (ALE)</h2></div>', unsafe_allow_html=True)
    theme_options = ["auto"] + list(THEME_REGISTRY.keys())
    theme_labels = {"auto": f"Auto-Detected ({THEME_REGISTRY.get(ale.get('theme_id', 'general'), {}).get('name', 'Adaptive Studio')})"}
    for tid, tcfg in THEME_REGISTRY.items():
        theme_labels[tid] = f"{tcfg['name']} — {tcfg['badge']}"

    cur_theme_idx = theme_options.index(s.theme_override) if s.theme_override in theme_options else 0
    selected_theme = st.selectbox(
        "Visual Theme Override",
        theme_options,
        index=cur_theme_idx,
        format_func=lambda k: theme_labels.get(k, k),
    )
    new_theme_override = None if selected_theme == "auto" else selected_theme

    scene_options = ["auto"] + list(SCENE_LABELS.keys())
    scene_labels = {"auto": f"Auto-Selected ({SCENE_LABELS.get(ale.get('scene_id', 'math_surface'), '3D Scene')})"}
    scene_labels.update(SCENE_LABELS)
    cur_scene_idx = scene_options.index(s.scene_override) if s.scene_override in scene_options else 0
    selected_scene = st.selectbox(
        "3D Environment Override",
        scene_options,
        index=cur_scene_idx,
        format_func=lambda k: scene_labels.get(k, k),
    )
    new_scene_override = None if selected_scene == "auto" else selected_scene

    c1, c2 = st.columns(2)
    with c1:
        simplified = st.toggle("Simplified 3D Mode (lighter GPU usage)", value=bool(s.get("simplified_3d", False)))
    with c2:
        reduced = st.toggle("Reduced Motion (minimal animations)", value=bool(s.get("reduced_motion", False)))

    if (
        new_theme_override != s.theme_override
        or new_scene_override != s.scene_override
        or simplified != s.get("simplified_3d", False)
        or reduced != s.get("reduced_motion", False)
    ):
        s.theme_override = new_theme_override
        s.scene_override = new_scene_override
        s.simplified_3d = simplified
        s.reduced_motion = reduced
        st.rerun()

    st.markdown('<div class="sf-section"><h2>Account & Plan Data</h2></div>', unsafe_allow_html=True)
    st.markdown(f'**Username:** `{s.user_id}`')
    if state.has_plan():
        plan = state.get_plan()
        st.info(
            f"Current plan: **{plan['subject']}** · {len(plan['topics'])} topics · "
            f"ALE Category: **{ale.get('category', 'General')}** ({ale.get('confidence', 'auto')})"
        )
        if st.button("🗑️ Delete current plan", type="secondary"):
            state.set_plan(None)
            s.selected_3d_region = None
            db.save_plan(s.user_id, {})
            st.success("Plan deleted.")
            st.rerun()
    else:
        st.info("No plan loaded.")

    st.markdown('<div class="sf-section"><h2>Account Actions</h2></div>', unsafe_allow_html=True)
    if st.button("🚪 Sign Out", type="primary"):
        state.sign_out()
        st.rerun()
