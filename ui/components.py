"""Shared UI components for SyllabusFlow AI."""
import streamlit as st
import state


def empty_state(title: str, body: str, cta_label: str = "", cta_page: str = "syllabus"):
    """Render a centred empty-state card with an optional CTA button."""
    st.markdown(
        f'<div class="sf-empty"><h3>{title}</h3><p>{body}</p></div>',
        unsafe_allow_html=True,
    )
    if cta_label:
        if st.button(cta_label, type="primary"):
            state.go(cta_page)


def stat_card(label: str, value: str):
    """Render a single stat card (used inside a sf-stats row)."""
    st.markdown(
        f'<div class="sf-stat">'
        f'<div class="sf-stat__label">{label}</div>'
        f'<div class="sf-stat__value">{value}</div>'
        f"</div>",
        unsafe_allow_html=True,
    )


def progress_bar(pct: int, label: str = ""):
    """Render a progress bar."""
    st.markdown(
        f'<div class="sf-bar"><div class="sf-bar__fill" style="width:{pct}%"></div></div>'
        + (f'<span class="sf-bar__label">{label}</span>' if label else ""),
        unsafe_allow_html=True,
    )


def section_header(title: str):
    """Render a section heading."""
    st.markdown(
        f'<div class="sf-section"><h2>{title}</h2></div>',
        unsafe_allow_html=True,
    )


def badge(text: str, variant: str = "default"):
    """Render an inline badge."""
    st.markdown(
        f'<span class="sf-badge sf-badge--{variant}">{text}</span>',
        unsafe_allow_html=True,
    )
