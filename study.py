"""Study material generation with caching via Streamlit."""
import streamlit as st
from services.ai import generate_notes, generate_quiz, generate_flashcards
from services.youtube import search_videos


@st.cache_data(show_spinner=False)
def get_notes(topic_title: str, topic_description: str, subject: str) -> str:
    """Return AI-generated markdown notes for the given topic (cached)."""
    return generate_notes(topic_title, topic_description, subject)


@st.cache_data(show_spinner=False)
def get_quiz(topic_title: str, subject: str) -> list:
    """Return AI-generated quiz questions for the given topic (cached)."""
    return generate_quiz(topic_title, subject)


@st.cache_data(show_spinner=False)
def get_flashcards(topic_title: str, subject: str) -> list:
    """Return AI-generated flashcards for the given topic (cached)."""
    return generate_flashcards(topic_title, subject)


@st.cache_data(show_spinner=False)
def get_videos(query: str) -> list:
    """Return YouTube videos for the given search query (cached)."""
    return search_videos(query)
