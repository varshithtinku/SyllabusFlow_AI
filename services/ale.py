"""Adaptive Learning Environments (ALE): AI subject classification & scene routing."""
from __future__ import annotations
import json
import re
from config import get_secret

THEME_IDS = [
    "programming",
    "ai_ds",
    "astronomy",
    "biology",
    "chemistry",
    "mathematics",
    "physics",
    "engineering",
    "history",
    "geography",
    "economics",
    "literature",
    "general",
]

DEFAULT_SCENE_BY_THEME = {
    "programming": "code_graph",
    "ai_ds": "code_graph",
    "astronomy": "moon",
    "biology": "dna_cell",
    "chemistry": "molecule",
    "mathematics": "math_surface",
    "physics": "physics_wave",
    "engineering": "gear_engine",
    "history": "earth_globe",
    "geography": "earth_globe",
    "economics": "math_surface",
    "literature": "math_surface",
    "general": "math_surface",
}

_KEYWORDS = {
    "astronomy": [
        "astronomy", "astrophysics", "cosmology", "planet", "solar system", "moon", "lunar",
        "galaxy", "nebula", "star", "orbit", "telescope", "exoplanet", "mars", "saturn", "space",
    ],
    "programming": [
        "programming", "python", "java", "javascript", "typescript", "c++", "rust", "software",
        "algorithm", "data structure", "linked list", "tree", "graph", "recursion", "oop",
        "web development", "react", "api", "database", "sql", "compiler", "operating system", "software project", "project management", "stepwise", "sdlc", "agile", "scrum", "sprint", "gantt", "wbs", "project planning", "software engineering",
    ],
    "ai_ds": [
        "artificial intelligence", "machine learning", "deep learning", "neural network",
        "data science", "nlp", "computer vision", "transformer", "llm", "regression",
        "clustering", "pandas", "scikit", "tensorflow", "pytorch", "statistics",
    ],
    "biology": [
        "biology", "anatomy", "physiology", "cell", "dna", "rna", "genetics", "mitochondria",
        "organelle", "evolution", "ecology", "microbiology", "neuroscience", "brain", "heart",
        "medical", "pathology", "immunology", "botany", "zoology",
    ],
    "chemistry": [
        "chemistry", "organic", "inorganic", "molecule", "atom", "covalent", "ionic",
        "periodic table", "stoichiometry", "thermodynamics", "acid", "base", "reaction",
        "orbital", "crystal", "polymer", "biochemistry", "bond",
    ],
    "physics": [
        "physics", "mechanics", "quantum", "electromagnetism", "optics", "wave", "pendulum",
        "kinematics", "relativity", "thermodynamics", "magnetic", "electric", "force", "energy",
        "photon", "nuclear", "fluid dynamics",
    ],
    "mathematics": [
        "mathematics", "math", "calculus", "linear algebra", "matrix", "differential",
        "geometry", "trigonometry", "topology", "probability", "number theory", "vector",
        "integral", "derivative", "eigenvalue", "graph theory",
    ],
    "engineering": [
        "engineering", "mechanical", "civil", "electrical", "cad", "gear", "engine",
        "robotics", "control system", "circuit", "embedded", "aerospace", "manufacturing",
        "structural", "mechatronics",
    ],
    "history": [
        "history", "civilization", "empire", "revolution", "medieval", "ancient", "renaissance",
        "world war", "colonial", "dynasty", "archival", "archaeology", "modern history",
    ],
    "geography": [
        "geography", "earth", "continent", "climate", "tectonic", "geology", "cartography",
        "ocean", "atmosphere", "biome", "latitude", "longitude", "terrain", "topography",
    ],
    "economics": [
        "economics", "microeconomics", "macroeconomics", "finance", "business", "marketing",
        "accounting", "gdp", "inflation", "supply", "demand", "management", "entrepreneurship",
    ],
    "literature": [
        "literature", "english", "poetry", "novel", "drama", "linguistics", "language",
        "grammar", "rhetoric", "shakespeare", "writing", "composition", "philosophy",
    ],
}


def _heuristic_classify(subject: str, topics: list[dict] | None = None) -> dict:
    """Classify subject using subject title + topic titles and descriptions."""
    corpus_parts = [subject or ""]
    for t in topics or []:
        corpus_parts.append(t.get("title", ""))
        corpus_parts.append(t.get("description", ""))
    corpus = " ".join(corpus_parts).lower()

    best_theme = "general"
    best_score = 0
    for theme_id, words in _KEYWORDS.items():
        score = 0
        for w in words:
            if w in (subject or "").lower():
                score += 4
            elif w in corpus:
                score += 1
        if score > best_score:
            best_score = score
            best_theme = theme_id

    # Refine astronomy vs physics/geography if moon/planets appear
    if best_theme == "astronomy" and any(k in corpus for k in ["solar system", "planet", "mars", "saturn", "jupiter"]):
        scene = "solar_system" if "solar system" in corpus else "moon"
    else:
        scene = DEFAULT_SCENE_BY_THEME.get(best_theme, "math_surface")

    return {
        "theme_id": best_theme,
        "category": best_theme.replace("_", " ").title(),
        "subcategory": subject or "General Studies",
        "scene_id": scene,
        "confidence": "heuristic",
    }


def classify_subject(subject: str, topics: list[dict] | None = None, use_ai: bool = True) -> dict:
    """Classify subject and syllabus topics into an Adaptive Learning Environment."""
    heuristic = _heuristic_classify(subject, topics)
    if not use_ai or not get_secret("GEMINI_API_KEY"):
        return heuristic

    try:
        import google.generativeai as genai
        genai.configure(api_key=get_secret("GEMINI_API_KEY"))
        model = genai.GenerativeModel("gemini-2.5-flash")

        topic_summary = "; ".join(
            f"{t.get('title', '')}: {t.get('description', '')[:80]}"
            for t in (topics or [])[:10]
        )
        prompt = f"""Classify this course into the best Adaptive Learning Environment.
Subject Title: {subject}
Syllabus Topics: {topic_summary}

Allowed theme_id values: {", ".join(THEME_IDS)}
Allowed scene_id values: moon, solar_system, code_graph, dna_cell, molecule, math_surface, physics_wave, gear_engine, earth_globe

Return ONLY valid JSON:
{{"theme_id": "...", "category": "Short Category Name", "subcategory": "Specific Subdomain", "scene_id": "..."}}"""
        resp = model.generate_content(prompt)
        raw = re.sub(r"^```[a-z]*\n?", "", resp.text.strip())
        raw = re.sub(r"\n?```$", "", raw).strip()
        data = json.loads(raw)
        theme_id = data.get("theme_id", heuristic["theme_id"])
        if theme_id not in THEME_IDS:
            theme_id = heuristic["theme_id"]
        scene_id = data.get("scene_id", DEFAULT_SCENE_BY_THEME.get(theme_id, "math_surface"))
        if scene_id not in DEFAULT_SCENE_BY_THEME.values():
            scene_id = DEFAULT_SCENE_BY_THEME.get(theme_id, "math_surface")
        return {
            "theme_id": theme_id,
            "category": str(data.get("category") or heuristic["category"])[:60],
            "subcategory": str(data.get("subcategory") or heuristic["subcategory"])[:60],
            "scene_id": scene_id,
            "confidence": "ai",
        }
    except Exception:
        return heuristic


def ensure_plan_ale(plan: dict | None) -> dict | None:
    """Ensure a plan dict has an 'ale' classification block (backwards-compatible)."""
    if not plan or not isinstance(plan, dict):
        return plan
    if not plan.get("ale") or not isinstance(plan.get("ale"), dict):
        plan["ale"] = classify_subject(plan.get("subject", ""), plan.get("topics", []), use_ai=False)
    return plan


_TOPIC_SCENE_KEYWORDS = {
    "moon": ["moon", "lunar", "crater", "tycho", "apollo", "mare", "eclipse", "tide"],
    "solar_system": ["solar system", "planet", "mercury", "venus", "mars", "jupiter", "saturn", "orbit", "kepler", "exoplanet", "sun", "star"],
    "earth_globe": ["earth", "continent", "ocean", "climate", "atmosphere", "tectonic", "geography", "latitude", "monsoon", "biome"],
    "dna_cell": ["dna", "rna", "gene", "cell", "mitochondria", "nucleus", "protein", "helix", "chromosome", "organelle", "genetics", "biology"],
    "molecule": ["molecule", "atom", "bond", "covalent", "ionic", "carbon", "organic", "compound", "reaction", "orbital", "acid", "polymer"],
    "code_graph": ["tree", "graph", "node", "linked list", "algorithm", "recursion", "sort", "search", "bfs", "dfs", "neural", "network", "code", "python", "api", "data structure", "project", "planning", "stepwise", "software", "management", "agile", "scrum", "sprint", "milestone", "scope", "estimation", "risk", "workflow", "sdlc"],
    "gear_engine": ["gear", "engine", "torque", "machine", "cad", "mechanical", "robotics", "motor", "turbine", "shaft"],
    "physics_wave": ["wave", "electromagnetic", "photon", "quantum", "pendulum", "oscillation", "frequency", "optics", "magnetic", "electric", "force"],
    "math_surface": ["calculus", "integral", "derivative", "matrix", "vector", "surface", "manifold", "equation", "geometry", "topology", "eigenvalue"],
}


def classify_topic_scene(topic: dict | None, subject: str = "", default_scene: str = "math_surface") -> str:
    """Automatically choose the best 3D scene for ANY active subject/topic (cached on topic)."""
    if not topic:
        return default_scene
    if topic.get("_scene_id") in DEFAULT_SCENE_BY_THEME.values():
        return topic["_scene_id"]

    title_l = (topic.get("title") or "").lower()
    text = f"{title_l} {topic.get('description', '')} {subject}".lower()
    best_scene = None
    best_score = 0
    for scene_id, words in _TOPIC_SCENE_KEYWORDS.items():
        score = sum(2 if w in title_l else 1 for w in words if w in text)
        if score > best_score:
            best_score = score
            best_scene = scene_id

    if best_scene and best_score >= 2:
        topic["_scene_id"] = best_scene
        return best_scene

    # Universal Gemini fallback for any arbitrary subject/topic
    if get_secret("GEMINI_API_KEY"):
        try:
            import google.generativeai as genai
            genai.configure(api_key=get_secret("GEMINI_API_KEY"))
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = (
                f"Pick the single best 3D visualization scene for Subject='{subject}', "
                f"Topic='{topic.get('title', '')}': {topic.get('description', '')[:160]}.\n"
                "Choices: moon, solar_system, earth_globe, dna_cell, molecule, code_graph, gear_engine, physics_wave, math_surface.\n"
                "Reply with ONLY the exact choice id."
            )
            choice = model.generate_content(prompt).text.strip().lower().split()[0]
            if choice in DEFAULT_SCENE_BY_THEME.values():
                topic["_scene_id"] = choice
                return choice
        except Exception:
            pass

    resolved = best_scene or default_scene
    topic["_scene_id"] = resolved
    return resolved
