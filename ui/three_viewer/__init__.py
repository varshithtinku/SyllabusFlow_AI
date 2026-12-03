"""Bidirectional Three.js interactive 3D viewer component for SyllabusFlow ALE."""
import os
import streamlit.components.v1 as components

_COMPONENT_DIR = os.path.dirname(os.path.abspath(__file__))
_three_component = components.declare_component("sf_three_viewer", path=_COMPONENT_DIR)


def render_three_viewer(
    scene_id: str,
    subject: str,
    topics: list[dict] | None = None,
    accent: str = "#7c83ff",
    accent2: str = "#38bdf8",
    simplified: bool = False,
    height: int = 470,
    key: str = "sf_3d_viewer",
) -> dict | None:
    """Render an interactive Three.js 3D scene and return any clicked 3D region dict."""
    topic_payload = [
        {"index": i, "title": t.get("title", f"Topic {i+1}"), "description": t.get("description", "")[:140]}
        for i, t in enumerate(topics or [])
    ]
    return _three_component(
        sceneId=scene_id,
        subject=subject,
        topics=topic_payload,
        accent=accent,
        accent2=accent2,
        simplified=bool(simplified),
        height=int(height),
        key=key,
        default=None,
    )
