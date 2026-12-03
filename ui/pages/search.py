import streamlit as st
import state


def render(query: str = ""):
    if not state.has_plan():
        return

    plan = state.get_plan()
    topics = plan.get("topics", [])
    q = query.lower()

    results = [
        (i, t)
        for i, t in enumerate(topics)
        if q in t["title"].lower() or q in t.get("description", "").lower()
    ]

    st.markdown(f'<div class="sf-greet"><h1>🔍 Search: "{query}"</h1><p>{len(results)} topic(s) found</p></div>', unsafe_allow_html=True)

    if not results:
        st.markdown('<div class="sf-empty"><h3>No results</h3><p>Try a different search term.</p></div>', unsafe_allow_html=True)
        return

    for i, topic in results:
        with st.container():
            st.markdown(f'<div class="sf-panel"><strong>Topic {i+1}: {topic["title"]}</strong><br><span style="color:var(--text-dim)">{topic.get("description","")[:200]}</span></div>', unsafe_allow_html=True)
            if st.button("Open lesson →", key=f"search_open_{i}", type="primary"):
                state.go("lesson", i)
