"""Gemini AI adapter for SyllabusFlow AI."""
import google.generativeai as genai
import json
import re
from config import get_secret


def _client() -> genai.GenerativeModel:
    genai.configure(api_key=get_secret("GEMINI_API_KEY"))
    return genai.GenerativeModel("gemini-2.5-flash")


def _strip_code_fence(text: str) -> str:
    """Remove markdown code fences if the model wrapped its JSON in them."""
    text = text.strip()
    text = re.sub(r'^```[a-z]*\n?', '', text)
    text = re.sub(r'\n?```$', '', text)
    return text.strip()


def generate_roadmap(syllabus_text: str) -> dict:
    """Return {subject: str, topics: [{title, description, prerequisites, videos, notes, quiz, flashcards}]}."""
    model = _client()
    prompt = f"""You are an expert curriculum designer. Given this syllabus, extract an ordered learning roadmap.
Return ONLY valid JSON (no markdown, no explanation) in this exact format:
{{"subject": "Subject Name", "topics": [{{"title": "Topic Title", "description": "2-3 sentence description", "prerequisites": []}}]}}

Syllabus:
{syllabus_text[:8000]}

Rules:
- 5-15 topics max
- Order from fundamentals to advanced
- Each topic title is concise (3-6 words)
- Return ONLY the JSON object"""

    response = model.generate_content(prompt)
    text = _strip_code_fence(response.text)
    data = json.loads(text)

    # Ensure topics have all required fields
    for t in data.get("topics", []):
        t.setdefault("title", "Topic")
        t.setdefault("description", "")
        t.setdefault("prerequisites", [])
        t.setdefault("videos", [])
        t.setdefault("notes", "")
        t.setdefault("quiz", [])
        t.setdefault("flashcards", [])

    from services.ale import classify_subject
    data["ale"] = classify_subject(data.get("subject", ""), data.get("topics", []), use_ai=True)
    return data


def generate_notes(topic_title: str, topic_description: str, subject: str) -> str:
    """Return comprehensive markdown study notes for a topic."""
    model = _client()
    prompt = f"""Create comprehensive study notes for a student learning about "{topic_title}" in {subject}.
Description: {topic_description}

Format as clean markdown with:
- ## Key Concepts section with bullet points
- ## Detailed Explanation section  
- ## Examples section with 2-3 examples
- ## Summary section

Be educational, clear, and thorough. Use markdown formatting."""
    response = model.generate_content(prompt)
    return response.text


def generate_quiz(topic_title: str, subject: str, n: int = 5) -> list:
    """Return list of {{question, options: [str], answer: int (0-indexed), explanation}}."""
    model = _client()
    prompt = f"""Create {n} multiple-choice quiz questions about "{topic_title}" in {subject}.
Return ONLY valid JSON array (no markdown):
[{{"question": "...", "options": ["A", "B", "C", "D"], "answer": 0, "explanation": "..."}}]
- answer is 0-indexed position of correct answer
- 4 options each
- Clear, unambiguous questions
- Include brief explanation"""
    response = model.generate_content(prompt)
    text = _strip_code_fence(response.text)
    return json.loads(text)


def generate_flashcards(topic_title: str, subject: str, n: int = 8) -> list:
    """Return list of {{front: str, back: str}}."""
    model = _client()
    prompt = f"""Create {n} flashcards for studying "{topic_title}" in {subject}.
Return ONLY valid JSON array:
[{{"front": "question or term", "back": "answer or definition"}}]
Make them useful for active recall."""
    response = model.generate_content(prompt)
    text = _strip_code_fence(response.text)
    return json.loads(text)


def tutor_chat(messages: list, topic_title: str, subject: str, user_message: str) -> str:
    """Multi-turn AI tutor chat.

    Args:
        messages: List of {role, content} dicts (chat history).
        topic_title: The topic being studied.
        subject: The overall subject.
        user_message: The latest message from the student.

    Returns:
        The assistant's reply as a string.
    """
    model = _client()
    system = (
        f'You are an expert AI tutor helping a student learn "{topic_title}" in {subject}. '
        "Be encouraging, clear, and educational. Use examples. Answer questions about this topic."
    )

    # Build Gemini chat history (keep last 10 exchanges for context)
    history = []
    for m in messages[-10:]:
        role = m["role"]
        # Gemini uses "model" instead of "assistant"
        if role == "assistant":
            role = "model"
        history.append({"role": role, "parts": [m["content"]]})

    chat = model.start_chat(history=history)
    full_prompt = f"{system}\n\nStudent: {user_message}"
    response = chat.send_message(full_prompt)
    return response.text


