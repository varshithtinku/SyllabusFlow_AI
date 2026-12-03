"""Adaptive Learning Environments (ALE): Theme Registry & Dynamic CSS Engine."""
from __future__ import annotations

SCENE_LABELS = {
    "moon": "Lunar Surface Explorer (3D Moon)",
    "solar_system": "Interactive Solar System",
    "code_graph": "3D Algorithm & Data Structure Graph",
    "dna_cell": "3D DNA Double Helix & Cell",
    "molecule": "3D Molecular Structure Lab",
    "math_surface": "3D Parametric Surface & Coordinate Space",
    "physics_wave": "3D Wave & Electromagnetic Field",
    "gear_engine": "3D Mechanical Gear Assembly",
    "earth_globe": "Interactive 3D Earth Globe",
}

THEME_REGISTRY: dict[str, dict] = {
    "programming": {
        "id": "programming",
        "name": "Code Universe",
        "badge": "IDE // DEV ENVIRONMENT",
        "tagline": "Interactive syntax, algorithm graphs, and terminal precision.",
        "font_import": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600;700&display=swap",
        "font_display": "'JetBrains Mono', monospace",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#060b10",
        "bg2": "#0b131e",
        "surface": "rgba(13, 21, 32, 0.86)",
        "surface_hover": "rgba(20, 32, 48, 0.94)",
        "border": "rgba(16, 185, 129, 0.24)",
        "accent": "#10b981",
        "accent2": "#06b6d4",
        "accent3": "#8b5cf6",
        "text": "#ecfdf5",
        "text_dim": "#94a3b8",
        "glow": "0 0 28px rgba(16, 185, 129, 0.22)",
        "radius": "10px",
        "bg_pattern": "code-grid",
        "roadmap_style": "pipeline",
        "default_scene": "code_graph",
        "available_scenes": ["code_graph", "math_surface", "gear_engine"],
        "tutor_name": "Kernel Mentor",
        "tutor_role": "Systems & Algorithms Architect",
        "tutor_prompts": [
            "Walk me through time & space complexity",
            "Show a clean code example with edge cases",
            "How does this connect to the next module?",
        ],
    },
    "ai_ds": {
        "id": "ai_ds",
        "name": "Neural Matrix",
        "badge": "AI // DATA & MODELS",
        "tagline": "Tensor spaces, model architectures, and live analytical thinking.",
        "font_import": "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@400;600&display=swap",
        "font_display": "'Space Grotesk', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#060814",
        "bg2": "#0d1226",
        "surface": "rgba(15, 20, 42, 0.85)",
        "surface_hover": "rgba(24, 32, 66, 0.94)",
        "border": "rgba(99, 102, 241, 0.28)",
        "accent": "#6366f1",
        "accent2": "#22d3ee",
        "accent3": "#a855f7",
        "text": "#eef2ff",
        "text_dim": "#94a3b8",
        "glow": "0 0 30px rgba(99, 102, 241, 0.25)",
        "radius": "14px",
        "bg_pattern": "coord-grid",
        "roadmap_style": "pipeline",
        "default_scene": "code_graph",
        "available_scenes": ["code_graph", "math_surface"],
        "tutor_name": "Tensor Guide",
        "tutor_role": "ML & Data Science Coach",
        "tutor_prompts": [
            "Explain the intuition behind this algorithm",
            "What are the key mathematical assumptions?",
            "Give me a real-world dataset example",
        ],
    },
    "astronomy": {
        "id": "astronomy",
        "name": "Galaxy Explorer",
        "badge": "COSMOS // OBSERVATORY",
        "tagline": "Deep-space telemetry, planetary orbits, and lunar exploration.",
        "font_import": "https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap",
        "font_display": "'Orbitron', sans-serif",
        "font_body": "'Plus Jakarta Sans', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#030612",
        "bg2": "#090f24",
        "surface": "rgba(10, 16, 38, 0.82)",
        "surface_hover": "rgba(18, 28, 62, 0.92)",
        "border": "rgba(56, 189, 248, 0.28)",
        "accent": "#38bdf8",
        "accent2": "#a855f7",
        "accent3": "#ec4899",
        "text": "#f0f9ff",
        "text_dim": "#94a3b8",
        "glow": "0 0 34px rgba(56, 189, 248, 0.25)",
        "radius": "18px",
        "bg_pattern": "stars",
        "roadmap_style": "orbital",
        "default_scene": "moon",
        "available_scenes": ["moon", "solar_system", "earth_globe"],
        "tutor_name": "AstroNavigator",
        "tutor_role": "Planetary & Astrophysics Guide",
        "tutor_prompts": [
            "Explain the physics behind this celestial phenomenon",
            "How was this discovered or observed?",
            "Connect this topic to lunar & planetary missions",
        ],
    },
    "biology": {
        "id": "biology",
        "name": "Bio Universe",
        "badge": "BIOSCIENCE // LIVING SYSTEMS",
        "tagline": "Cellular architecture, genetic helices, and living anatomy.",
        "font_import": "https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Inter:wght@400;500;600&display=swap",
        "font_display": "'Outfit', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#04120e",
        "bg2": "#082018",
        "surface": "rgba(9, 31, 24, 0.84)",
        "surface_hover": "rgba(14, 46, 36, 0.94)",
        "border": "rgba(16, 185, 129, 0.28)",
        "accent": "#10b981",
        "accent2": "#14b8a6",
        "accent3": "#84cc16",
        "text": "#ecfdf5",
        "text_dim": "#9ca3af",
        "glow": "0 0 30px rgba(20, 184, 166, 0.24)",
        "radius": "18px",
        "bg_pattern": "bio-cells",
        "roadmap_style": "organic",
        "default_scene": "dna_cell",
        "available_scenes": ["dna_cell", "molecule"],
        "tutor_name": "BioLab Mentor",
        "tutor_role": "Molecular & Cellular Specialist",
        "tutor_prompts": [
            "Break down the structure-function relationship",
            "Trace this biological pathway step by step",
            "What happens if this mechanism is disrupted?",
        ],
    },
    "chemistry": {
        "id": "chemistry",
        "name": "Molecular Lab",
        "badge": "CHEMLAB // REACTIONS & BONDS",
        "tagline": "3D molecular geometry, atomic orbitals, and reaction energetics.",
        "font_import": "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap",
        "font_display": "'Space Grotesk', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#06111a",
        "bg2": "#0b1e2e",
        "surface": "rgba(11, 29, 44, 0.85)",
        "surface_hover": "rgba(16, 42, 64, 0.94)",
        "border": "rgba(6, 182, 212, 0.28)",
        "accent": "#06b6d4",
        "accent2": "#3b82f6",
        "accent3": "#f59e0b",
        "text": "#ecfeff",
        "text_dim": "#94a3b8",
        "glow": "0 0 30px rgba(6, 182, 212, 0.24)",
        "radius": "14px",
        "bg_pattern": "hex-lattice",
        "roadmap_style": "lattice",
        "default_scene": "molecule",
        "available_scenes": ["molecule", "dna_cell", "physics_wave"],
        "tutor_name": "ChemSynth",
        "tutor_role": "Molecular & Reaction Chemist",
        "tutor_prompts": [
            "Explain the bonding and 3D geometry here",
            "Walk through the reaction mechanism",
            "Give a balanced equation and lab example",
        ],
    },
    "mathematics": {
        "id": "mathematics",
        "name": "Mathematical Dimension",
        "badge": "AXIOM // PURE & APPLIED MATH",
        "tagline": "Coordinate manifolds, rigorous proofs, and geometric beauty.",
        "font_import": "https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap",
        "font_display": "'Fraunces', serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#080a16",
        "bg2": "#10142a",
        "surface": "rgba(16, 20, 42, 0.86)",
        "surface_hover": "rgba(24, 30, 62, 0.94)",
        "border": "rgba(234, 179, 8, 0.28)",
        "accent": "#eab308",
        "accent2": "#818cf8",
        "accent3": "#f8fafc",
        "text": "#fefce8",
        "text_dim": "#a1a1aa",
        "glow": "0 0 28px rgba(234, 179, 8, 0.2)",
        "radius": "12px",
        "bg_pattern": "coord-grid",
        "roadmap_style": "theorem",
        "default_scene": "math_surface",
        "available_scenes": ["math_surface", "code_graph", "physics_wave"],
        "tutor_name": "Euler Studio",
        "tutor_role": "Mathematical Proof & Intuition Tutor",
        "tutor_prompts": [
            "Prove or derive this step by step",
            "Give me a geometric 3D intuition",
            "Show a worked practice problem",
        ],
    },
    "physics": {
        "id": "physics",
        "name": "Physics Universe",
        "badge": "QUANTUM & MECHANICS LAB",
        "tagline": "Wave interference, force vectors, and physical laws in motion.",
        "font_import": "https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700&family=Inter:wght@400;500;600&display=swap",
        "font_display": "'Orbitron', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#070b18",
        "bg2": "#0e152d",
        "surface": "rgba(14, 21, 45, 0.85)",
        "surface_hover": "rgba(21, 32, 66, 0.94)",
        "border": "rgba(0, 229, 255, 0.26)",
        "accent": "#00e5ff",
        "accent2": "#7c3aed",
        "accent3": "#f43f5e",
        "text": "#f0f9ff",
        "text_dim": "#94a3b8",
        "glow": "0 0 30px rgba(0, 229, 255, 0.24)",
        "radius": "14px",
        "bg_pattern": "wave-field",
        "roadmap_style": "vector",
        "default_scene": "physics_wave",
        "available_scenes": ["physics_wave", "solar_system", "math_surface", "gear_engine"],
        "tutor_name": "Maxwell AI",
        "tutor_role": "Theoretical & Experimental Physicist",
        "tutor_prompts": [
            "Derive the governing equation and units",
            "Explain what happens as parameters change",
            "Solve a numerical physics example",
        ],
    },
    "engineering": {
        "id": "engineering",
        "name": "Engineering Forge",
        "badge": "CAD // SYSTEMS & MECHANICS",
        "tagline": "Blueprint precision, mechanical assemblies, and system design.",
        "font_import": "https://fonts.googleapis.com/css2?family=Rajdhani:wght@600;700&family=Inter:wght@400;500;600&display=swap",
        "font_display": "'Rajdhani', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#0a1018",
        "bg2": "#111b29",
        "surface": "rgba(17, 27, 41, 0.88)",
        "surface_hover": "rgba(25, 39, 58, 0.95)",
        "border": "rgba(249, 115, 22, 0.28)",
        "accent": "#f97316",
        "accent2": "#38bdf8",
        "accent3": "#eab308",
        "text": "#fff7ed",
        "text_dim": "#94a3b8",
        "glow": "0 0 28px rgba(249, 115, 22, 0.22)",
        "radius": "8px",
        "bg_pattern": "blueprint",
        "roadmap_style": "schematic",
        "default_scene": "gear_engine",
        "available_scenes": ["gear_engine", "physics_wave", "math_surface"],
        "tutor_name": "Forge Architect",
        "tutor_role": "Systems & Design Engineer",
        "tutor_prompts": [
            "Explain the trade-offs and design constraints",
            "Walk through a real engineering failure or case",
            "How are the tolerances or loads calculated?",
        ],
    },
    "history": {
        "id": "history",
        "name": "Time Explorer",
        "badge": "CHRONICLE // ARCHIVAL EDITION",
        "tagline": "Curated timelines, primary sources, and civilization arcs.",
        "font_import": "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@400;500;600&display=swap",
        "font_display": "'Playfair Display', serif",
        "font_body": "'Source Sans 3', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#120e0a",
        "bg2": "#1c150e",
        "surface": "rgba(30, 23, 16, 0.88)",
        "surface_hover": "rgba(44, 34, 24, 0.95)",
        "border": "rgba(217, 119, 6, 0.3)",
        "accent": "#d97706",
        "accent2": "#f59e0b",
        "accent3": "#a8a29e",
        "text": "#fef3c7",
        "text_dim": "#a8a29e",
        "glow": "0 0 26px rgba(217, 119, 6, 0.2)",
        "radius": "10px",
        "bg_pattern": "archival",
        "roadmap_style": "chronicle",
        "default_scene": "earth_globe",
        "available_scenes": ["earth_globe", "math_surface"],
        "tutor_name": "Archivist Clio",
        "tutor_role": "Historian & Primary-Source Guide",
        "tutor_prompts": [
            "Summarize the causes and turning points",
            "Compare two historical perspectives on this",
            "Place this event on a broader global timeline",
        ],
    },
    "geography": {
        "id": "geography",
        "name": "Earth Explorer",
        "badge": "ATLAS // PLANETARY SYSTEMS",
        "tagline": "Interactive globe, terrain dynamics, and climate systems.",
        "font_import": "https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Inter:wght@400;500;600&display=swap",
        "font_display": "'Outfit', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#051218",
        "bg2": "#091e28",
        "surface": "rgba(9, 30, 40, 0.85)",
        "surface_hover": "rgba(14, 44, 58, 0.94)",
        "border": "rgba(14, 165, 233, 0.28)",
        "accent": "#0ea5e9",
        "accent2": "#22c55e",
        "accent3": "#f59e0b",
        "text": "#f0f9ff",
        "text_dim": "#94a3b8",
        "glow": "0 0 28px rgba(14, 165, 233, 0.24)",
        "radius": "16px",
        "bg_pattern": "topo",
        "roadmap_style": "expedition",
        "default_scene": "earth_globe",
        "available_scenes": ["earth_globe", "moon", "solar_system"],
        "tutor_name": "Atlas Guide",
        "tutor_role": "Geographer & Earth Scientist",
        "tutor_prompts": [
            "Explain the geographic and climate factors",
            "Give real regional examples of this process",
            "How does human activity interact with this?",
        ],
    },
    "economics": {
        "id": "economics",
        "name": "Market & Strategy",
        "badge": "ECON // ANALYTICS & POLICY",
        "tagline": "Equilibrium curves, macro trends, and strategic decision models.",
        "font_import": "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700&family=JetBrains+Mono:wght@400;600&display=swap",
        "font_display": "'Plus Jakarta Sans', sans-serif",
        "font_body": "'Plus Jakarta Sans', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#071014",
        "bg2": "#0d1b22",
        "surface": "rgba(13, 27, 34, 0.86)",
        "surface_hover": "rgba(20, 40, 50, 0.94)",
        "border": "rgba(16, 185, 129, 0.26)",
        "accent": "#10b981",
        "accent2": "#f59e0b",
        "accent3": "#38bdf8",
        "text": "#f8fafc",
        "text_dim": "#94a3b8",
        "glow": "0 0 26px rgba(16, 185, 129, 0.2)",
        "radius": "12px",
        "bg_pattern": "coord-grid",
        "roadmap_style": "milestone",
        "default_scene": "math_surface",
        "available_scenes": ["math_surface", "earth_globe"],
        "tutor_name": "Macro Strategist",
        "tutor_role": "Economics & Policy Analyst",
        "tutor_prompts": [
            "Explain the incentives and trade-offs",
            "Walk through a real-world market case",
            "What shifts the equilibrium here?",
        ],
    },
    "literature": {
        "id": "literature",
        "name": "Literary Studio",
        "badge": "ATELIER // TEXT & RHETORIC",
        "tagline": "Editorial clarity, thematic close-reading, and narrative craft.",
        "font_import": "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600&display=swap",
        "font_display": "'Cormorant Garamond', serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#110c14",
        "bg2": "#1b1320",
        "surface": "rgba(27, 19, 32, 0.86)",
        "surface_hover": "rgba(38, 27, 45, 0.94)",
        "border": "rgba(244, 63, 94, 0.26)",
        "accent": "#f43f5e",
        "accent2": "#fbbf24",
        "accent3": "#c084fc",
        "text": "#fff1f2",
        "text_dim": "#a1a1aa",
        "glow": "0 0 26px rgba(244, 63, 94, 0.2)",
        "radius": "14px",
        "bg_pattern": "archival",
        "roadmap_style": "chapters",
        "default_scene": "math_surface",
        "available_scenes": ["math_surface", "earth_globe"],
        "tutor_name": "Editorial Fellow",
        "tutor_role": "Literature & Rhetoric Mentor",
        "tutor_prompts": [
            "Analyze the central themes and motifs",
            "Explain the historical & cultural context",
            "Help me structure an analytical essay",
        ],
    },
    "general": {
        "id": "general",
        "name": "Adaptive Studio",
        "badge": "SYLLABUSFLOW // ADAPTIVE",
        "tagline": "Structured mastery, interactive 3D exploration, and AI guidance.",
        "font_import": "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap",
        "font_display": "'Space Grotesk', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "bg": "#080c18",
        "bg2": "#0f162a",
        "surface": "rgba(15, 22, 42, 0.85)",
        "surface_hover": "rgba(24, 34, 64, 0.94)",
        "border": "rgba(124, 131, 255, 0.26)",
        "accent": "#7c83ff",
        "accent2": "#38bdf8",
        "accent3": "#a855f7",
        "text": "#f1f5f9",
        "text_dim": "#94a3b8",
        "glow": "0 0 28px rgba(124, 131, 255, 0.22)",
        "radius": "14px",
        "bg_pattern": "aurora",
        "roadmap_style": "milestone",
        "default_scene": "math_surface",
        "available_scenes": list(SCENE_LABELS.keys()),
        "tutor_name": "Flow AI",
        "tutor_role": "Personal Study Architect",
        "tutor_prompts": [
            "Explain this concept from first principles",
            "Give me a concrete real-world example",
            "Quiz me on the key takeaways",
        ],
    },
}


def get_theme(theme_id: str | None) -> dict:
    """Return theme config dict with intelligent fallback."""
    if theme_id and theme_id in THEME_REGISTRY:
        return THEME_REGISTRY[theme_id]
    return THEME_REGISTRY["general"]


def render_theme_css(theme: dict, reduced_motion: bool = False) -> str:
    """Generate dynamic CSS variables, subject backgrounds, typography, and motion."""
    anim_dur = "0s" if reduced_motion else "0.38s"
    bg_anim = "none" if reduced_motion else "sfFloatBg 18s ease-in-out infinite alternate"

    pattern = theme.get("bg_pattern", "aurora")
    pattern_css = {
        "stars": f"radial-gradient(1.5px 1.5px at 20% 30%, rgba(255,255,255,0.55) 50%, transparent 51%), radial-gradient(1px 1px at 70% 20%, rgba(168,85,247,0.6) 50%, transparent 51%), radial-gradient(1.5px 1.5px at 85% 75%, rgba(56,189,248,0.55) 50%, transparent 51%), radial-gradient(circle at 18% 15%, rgba(168,85,247,0.18), transparent 45%), radial-gradient(circle at 82% 80%, rgba(56,189,248,0.16), transparent 45%)",
        "code-grid": f"linear-gradient(rgba(16,185,129,0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(16,185,129,0.05) 1px, transparent 1px), radial-gradient(circle at 80% 15%, rgba(6,182,212,0.14), transparent 42%)",
        "bio-cells": f"radial-gradient(circle at 15% 25%, rgba(16,185,129,0.18), transparent 40%), radial-gradient(circle at 85% 70%, rgba(20,184,166,0.16), transparent 42%), radial-gradient(circle at 50% 50%, rgba(132,204,22,0.07), transparent 55%)",
        "hex-lattice": f"radial-gradient(circle at 20% 20%, rgba(6,182,212,0.16), transparent 40%), radial-gradient(circle at 80% 80%, rgba(245,158,11,0.12), transparent 42%)",
        "coord-grid": f"linear-gradient(rgba(129,140,248,0.06) 1px, transparent 1px), linear-gradient(90deg, rgba(129,140,248,0.06) 1px, transparent 1px), radial-gradient(circle at 85% 15%, rgba(234,179,8,0.12), transparent 40%)",
        "wave-field": f"repeating-radial-gradient(circle at 75% 25%, rgba(0,229,255,0.05) 0, rgba(0,229,255,0.05) 2px, transparent 2px, transparent 28px), radial-gradient(circle at 20% 80%, rgba(124,58,237,0.16), transparent 45%)",
        "blueprint": f"linear-gradient(rgba(56,189,248,0.07) 1px, transparent 1px), linear-gradient(90deg, rgba(56,189,248,0.07) 1px, transparent 1px), radial-gradient(circle at 85% 20%, rgba(249,115,22,0.14), transparent 42%)",
        "archival": f"radial-gradient(circle at 20% 20%, rgba(217,119,6,0.14), transparent 45%), radial-gradient(circle at 80% 75%, rgba(180,83,9,0.12), transparent 45%)",
        "topo": f"repeating-radial-gradient(circle at 30% 40%, rgba(14,165,233,0.06) 0, rgba(14,165,233,0.06) 1px, transparent 1px, transparent 24px), radial-gradient(circle at 80% 20%, rgba(34,197,94,0.14), transparent 45%)",
        "aurora": f"radial-gradient(circle at 18% 20%, rgba(124,131,255,0.18), transparent 44%), radial-gradient(circle at 82% 78%, rgba(56,189,248,0.14), transparent 44%)",
    }.get(pattern, "")

    grid_size = "32px 32px, 32px 32px, 100% 100%" if pattern in ("code-grid", "coord-grid", "blueprint") else "100% 100%"

    return f"""<style>
@import url('{theme["font_import"]}');

:root {{
  --bg: {theme["bg"]};
  --bg2: {theme["bg2"]};
  --surface: {theme["surface"]};
  --surface-hover: {theme["surface_hover"]};
  --border: {theme["border"]};
  --accent: {theme["accent"]};
  --accent2: {theme["accent2"]};
  --accent3: {theme["accent3"]};
  --text: {theme["text"]};
  --text-dim: {theme["text_dim"]};
  --glow: {theme["glow"]};
  --radius: {theme["radius"]};
  --font-display: {theme["font_display"]};
  --font-body: {theme["font_body"]};
  --font-mono: {theme["font_mono"]};
}}

.stApp {{
  background-color: var(--bg) !important;
  background-image: {pattern_css} !important;
  background-size: {grid_size} !important;
  color: var(--text) !important;
  font-family: var(--font-body) !important;
  transition: background-color {anim_dur} ease, color {anim_dur} ease;
}}

[data-testid="stSidebar"] {{
  background: linear-gradient(180deg, var(--bg2) 0%, var(--bg) 100%) !important;
  border-right: 1px solid var(--border) !important;
}}

h1, h2, h3, .sf-hero__title, .sf-greet h1 {{
  font-family: var(--font-display) !important;
  letter-spacing: -0.02em;
}}

code, pre, .sf-badge, .sf-eyebrow {{
  font-family: var(--font-mono) !important;
}}

@keyframes sfFadeUp {{
  from {{ opacity: 0; transform: translateY(10px); }}
  to {{ opacity: 1; transform: translateY(0); }}
}}
@keyframes sfFloatBg {{
  from {{ background-position: 0% 0%; }}
  to {{ background-position: 100% 100%; }}
}}
@keyframes sfPulseGlow {{
  0%, 100% {{ box-shadow: 0 0 0 0 rgba(124, 131, 255, 0.25); }}
  50% {{ box-shadow: var(--glow); }}
}}

.sf-ale-banner {{
  display: flex; align-items: center; justify-content: space-between; gap: 1rem;
  padding: 0.7rem 1.1rem; border-radius: var(--radius);
  background: var(--surface); border: 1px solid var(--border);
  backdrop-filter: blur(14px); margin-bottom: 1.1rem;
  animation: sfFadeUp {anim_dur} ease both;
  box-shadow: var(--glow);
}}
.sf-ale-pill {{
  display: inline-flex; align-items: center; gap: 0.45rem;
  padding: 0.25rem 0.7rem; border-radius: 999px;
  background: rgba(255,255,255,0.06); border: 1px solid var(--border);
  color: var(--accent); font-size: 0.74rem; font-weight: 600;
  letter-spacing: 0.06em; text-transform: uppercase;
}}
.sf-card {{
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 1.15rem 1.25rem;
  backdrop-filter: blur(12px);
  transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
  animation: sfFadeUp {anim_dur} ease both;
}}
.sf-card:hover {{
  transform: translateY(-2px);
  border-color: var(--accent);
  box-shadow: var(--glow);
}}
.sf-stat {{
  background: var(--surface) !important;
  border: 1px solid var(--border) !important;
  border-radius: var(--radius) !important;
  backdrop-filter: blur(12px);
  transition: transform 0.22s ease, border-color 0.22s ease;
}}
.sf-stat:hover {{
  transform: translateY(-2px);
  border-color: var(--accent) !important;
}}
.sf-stat__value {{
  color: var(--accent) !important;
  font-family: var(--font-display) !important;
}}
.sf-bar__fill {{
  background: linear-gradient(90deg, var(--accent), var(--accent2)) !important;
}}
.stButton > button[kind="primary"] {{
  background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
  border: none !important;
  color: #06080f !important;
  font-weight: 700 !important;
  border-radius: var(--radius) !important;
  box-shadow: var(--glow);
}}
.stButton > button[kind="secondary"] {{
  background: var(--surface) !important;
  border: 1px solid var(--border) !important;
  color: var(--text) !important;
  border-radius: var(--radius) !important;
}}
.stButton > button:hover {{
  transform: translateY(-1px);
  border-color: var(--accent) !important;
}}

/* 3D Flip Flashcard */
.sf-flash-wrap {{ perspective: 1200px; margin: 1rem 0; }}
.sf-flash-card {{
  position: relative; width: 100%; min-height: 220px;
  border-radius: var(--radius); padding: 2rem;
  background: linear-gradient(145deg, var(--surface), var(--bg2));
  border: 1px solid var(--border); box-shadow: var(--glow);
  display: flex; flex-direction: column; justify-content: center; align-items: center;
  text-align: center; animation: sfFadeUp {anim_dur} ease both;
}}
.sf-flash-card--back {{
  border-color: var(--accent2);
  background: linear-gradient(145deg, var(--bg2), var(--surface-hover));
}}
.sf-flash-tag {{
  position: absolute; top: 0.9rem; left: 1.1rem;
  font-size: 0.7rem; letter-spacing: 0.08em; text-transform: uppercase;
  color: var(--accent); font-family: var(--font-mono);
}}

/* Roadmap timeline & subject-specific nodes */
.sf-node {{
  background: var(--surface) !important;
  border: 1px solid var(--border) !important;
  border-radius: var(--radius) !important;
  backdrop-filter: blur(12px);
}}
.sf-roadmap-rail {{
  border-left: 2px dashed var(--border);
  padding-left: 1.25rem;
  margin-left: 0.6rem;
}}

/* AI Tutor Pulse Avatar */
.sf-tutor-head {{
  display: flex; align-items: center; gap: 1rem;
  padding: 1rem 1.25rem; border-radius: var(--radius);
  background: var(--surface); border: 1px solid var(--border);
  margin-bottom: 1rem;
}}
.sf-tutor-orb {{
  width: 46px; height: 46px; border-radius: 50%;
  background: radial-gradient(circle at 30% 30%, var(--accent2), var(--accent));
  animation: sfPulseGlow 2.8s infinite;
  flex-shrink: 0;
}}

/* Full-screen interactive 3D background */
iframe[title="ui.three_viewer.sf_three_viewer"] {{
  position: fixed !important;
  inset: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  z-index: 0 !important;
  border: none !important;
  pointer-events: auto !important;
}}
[data-testid="stAppViewContainer"], .stMain {{
  background: transparent !important;
}}
[data-testid="stMainBlockContainer"] {{
  position: relative;
  z-index: 2;
  pointer-events: none;
}}
[data-testid="stMainBlockContainer"] .stButton,
[data-testid="stMainBlockContainer"] .stSelectbox,
[data-testid="stMainBlockContainer"] .stTextInput,
[data-testid="stMainBlockContainer"] .stTextArea,
[data-testid="stMainBlockContainer"] .stRadio,
[data-testid="stMainBlockContainer"] .stTabs,
[data-testid="stMainBlockContainer"] .stFileUploader,
[data-testid="stMainBlockContainer"] .stChatInput,
[data-testid="stMainBlockContainer"] .stDownloadButton,
[data-testid="stMainBlockContainer"] .stExpander,
[data-testid="stMainBlockContainer"] .stAlert,
[data-testid="stMainBlockContainer"] .stForm,
[data-testid="stMainBlockContainer"] .sf-card,
[data-testid="stMainBlockContainer"] .sf-ale-banner,
[data-testid="stMainBlockContainer"] .sf-stat,
[data-testid="stMainBlockContainer"] .sf-flash-card,
[data-testid="stMainBlockContainer"] .sf-tutor-head,
[data-testid="stMainBlockContainer"] a,
[data-testid="stMainBlockContainer"] button,
[data-testid="stMainBlockContainer"] input,
[data-testid="stMainBlockContainer"] video {{
  pointer-events: auto !important;
}}
/* Mobile responsiveness */
@media (max-width: 768px) {{
  .sf-ale-banner {{ flex-direction: column; align-items: flex-start; }}
  .sf-stats {{ grid-template-columns: repeat(2, 1fr) !important; }}
}}
</style>"""


