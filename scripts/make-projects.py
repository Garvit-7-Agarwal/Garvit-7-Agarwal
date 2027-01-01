"""Bespoke animated project cards for Garvit Agarwal's profile README.
Run: python scripts/make-projects.py  ->  assets/projects/01..04.svg
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from theme import ACCENT, BG, FAINT, FG, MUTED, OCHRE, PANEL, RULE, SAGE, svg as theme_svg, text as ttext

OUT = Path(__file__).resolve().parent.parent / "assets" / "projects"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 600, 330

CARD_CSS = """
.draw{stroke-dasharray:var(--len,800);stroke-dashoffset:var(--len,800);animation:draw 6s ease-in-out infinite}
@keyframes draw{0%{stroke-dashoffset:var(--len,800)}35%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.2s ease-out infinite}
@keyframes pulse{0%{transform:scale(.6);opacity:.8}100%{transform:scale(2.6);opacity:0}}
.blink{animation:blink 6s ease-in-out infinite}
@keyframes blink{0%,30%{opacity:0}40%,85%{opacity:1}100%{opacity:0}}
.shine{animation:shine 4s ease-in-out infinite}
@keyframes shine{0%,60%{transform:translateX(0);opacity:0}70%{opacity:.35}100%{transform:translateX(220px);opacity:0}}
"""


def t(x, y, s, size=10.5, fill=MUTED, font="m", anchor="start", weight=None, ls=1.2, extra=""):
    cls = font if font in ("d", "di", "m", "mm", "s") else "m"
    if weight and cls == "m":
        cls = "mm"
    return ttext(x, y, s, cls, size, fill, anchor, ls, extra)


def pill(label):
    w = len(label) * 7.2 + 24
    return (
        f'<clipPath id="pclip-{abs(hash(label)) % 10000}"><rect x="{572 - w:.1f}" y="24" width="{w:.1f}" height="24" rx="12"/></clipPath>'
        f'<rect x="{572 - w:.1f}" y="24" width="{w:.1f}" height="24" rx="12" fill="{ACCENT}"/>'
        + t(572 - w / 2, 40, label, 10, BG, anchor="middle", weight=500, ls=1.3)
        + f'<g clip-path="url(#pclip-{abs(hash(label)) % 10000})">'
        + f'<rect class="shine" x="{572 - w - 24:.1f}" y="24" width="18" height="24" fill="#fff" opacity=".25"/>'
        + '</g>'
    )


def frame(kicker, title, badge, desc_lines, body, css="", label="", highlight=False):
    desc = "".join(t(28, 284 + i * 21, l, 13.5, MUTED, "s", ls=0) for i, l in enumerate(desc_lines))
    head = (
        t(28, 40, kicker, 10.5, MUTED, ls=1.8)
        + t(26, 75, title, 38, FG, "d", ls=-.6)
        + (pill(badge) if highlight else t(572, 40, badge, 10.5, ACCENT, anchor="end", weight=500, ls=1.4))
    )
    return theme_svg(
        W,
        H,
        head + body + f'<line x1="28" x2="572" y1="258" y2="258" stroke="{RULE}"/>' + desc,
        label,
        CARD_CSS + css,
    )


# ------------------------------------------------------------ 1. IT Placement AI
def it_placement_ai():
    # 6 CS category discovery grid on the left
    cats = ["DSA", "SYS", "OS", "DBMS", "OOP", "AI/ML"]
    tiles = [t(28, 99, "6 CS CATEGORIES", 9.5, MUTED, ls=1.4)]
    for i, c in enumerate(cats):
        x = 28 + (i % 2) * 80
        y = 110 + (i // 2) * 38
        hot = c in ("DSA", "SYS")
        tiles.append(
            f'<rect x="{x}" y="{y}" width="72" height="30" rx="4" fill="{PANEL}" stroke="{ACCENT if hot else RULE}" stroke-opacity="{.85 if hot else 1}"/>'
            + t(x + 36, y + 19, c, 9.5, FG if hot else MUTED, anchor="middle", weight=500 if hot else None, ls=1.0)
        )
    scan = '<rect class="cscan" x="28" y="110" width="152" height="2" fill="#ff5b35" opacity=".7"/>'
    left = f'<g><clipPath id="pc"><rect x="28" y="110" width="152" height="106" rx="4"/></clipPath>{"".join(tiles)}<g clip-path="url(#pc)">{scan}</g></g>'

    # Arrows to dual render engines
    arr1 = (
        f'<path class="flow" d="M188 140 H232" stroke="{FG}" stroke-opacity=".55" fill="none"/>'
        f'<path class="flow" d="M188 186 H232" stroke="{FG}" stroke-opacity=".55" fill="none"/>'
    )
    engines = (
        t(294, 99, "DUAL ENGINES", 9.5, MUTED, anchor="middle", ls=1.4)
        + f'<rect x="236" y="118" width="116" height="40" rx="5" fill="{PANEL}" stroke="{RULE}"/>'
        + t(294, 136, "REMOTION", 10, FG, anchor="middle", weight=500, ls=1.2)
        + t(294, 150, "cloud · 15 scenes", 8.5, MUTED, anchor="middle", ls=0.4)
        + f'<rect x="236" y="168" width="116" height="40" rx="5" fill="{PANEL}" stroke="{RULE}"/>'
        + t(294, 186, "THREE.JS", 10, FG, anchor="middle", weight=500, ls=1.2)
        + t(294, 200, "3D WebGL · M4", 8.5, MUTED, anchor="middle", ls=0.4)
    )

    arr2 = (
        f'<path class="flow" d="M358 163 H402" stroke="{ACCENT}" stroke-opacity=".8" fill="none"/>'
        f'<path d="M402 158 L410 163 L402 168Z" fill="{ACCENT}"/>'
    )

    # Vertical 9:16 Reel frame
    rx, ry, rw, rh = 418, 96, 86, 134
    reel = (
        f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="10" fill="{PANEL}" stroke="{RULE}" stroke-width="1.3"/>'
        f'<rect x="{rx + 28}" y="{ry + 6}" width="30" height="3" rx="1.5" fill="{FAINT}"/>'
        + f'<rect x="{rx + 10}" y="{ry + 22}" width="66" height="40" rx="4" fill="#1c222b" stroke="{RULE}"/>'
        + t(rx + 43, ry + 45, "O(N) → 1", 8.5, FG, anchor="middle", ls=0.6)
        + f'<rect x="{rx + 10}" y="{ry + 72}" width="54" height="5" rx="2.5" fill="{FAINT}"/>'
        + f'<rect x="{rx + 10}" y="{ry + 83}" width="66" height="5" rx="2.5" fill="{FAINT}"/>'
        + f'<rect x="{rx + 10}" y="{ry + 94}" width="42" height="5" rx="2.5" fill="{ACCENT}"/>'
        + f'<rect x="{rx + 10}" y="{ry + 114}" width="66" height="4" rx="2" fill="{RULE}"/>'
        + f'<rect class="prog" x="{rx + 10}" y="{ry + 114}" width="66" height="4" rx="2" fill="{ACCENT}"/>'
    )

    # Stats chip beside phone
    meta = (
        f'<circle class="pulse" cx="524" cy="118" r="5" fill="none" stroke="{SAGE}" stroke-width="1.2"/>'
        f'<circle cx="524" cy="118" r="3" fill="{SAGE}"/>'
        + t(534, 121, "5x/DAY", 9, SAGE, weight=500, ls=1.0)
        + t(518, 150, "25+", 26, FG, "d", ls=-.4)
        + t(518, 165, "REELS", 8.5, MUTED, ls=1.2)
        + t(518, 196, "23", 26, ACCENT, "d", ls=-.4)
        + t(518, 211, "TESTS", 8.5, MUTED, ls=1.2)
    )

    # Insights feedback loop along bottom
    fb = (
        f'<path class="flow" d="M461 232 V243 H104 V224" stroke="{OCHRE}" stroke-opacity=".7" fill="none"/>'
        f'<path d="M99 224 L104 217 L109 224Z" fill="{OCHRE}"/>'
        f'<rect x="190" y="233" width="184" height="18" rx="9" fill="{BG}"/>'
        + t(282, 245, "Meta Insights → reprioritize topics", 8.8, OCHRE, anchor="middle", ls=0.4)
    )

    css = """
.cscan{animation:cscan 3.4s ease-in-out infinite alternate}
@keyframes cscan{from{transform:translateY(0)}to{transform:translateY(104px)}}
.prog{transform-box:fill-box;transform-origin:left;animation:prog 4.5s linear infinite}
@keyframes prog{from{transform:scaleX(.08)}to{transform:scaleX(1)}}
"""
    return frame(
        "AUTONOMOUS 3D & REELS PLATFORM",
        "IT Placement AI",
        "$0/MO · 24/7 LIVE",
        [
            "Discovers CS interview questions, writes bilingual scripts, renders Remotion +",
            "Three.js Reels, and publishes 5x/day via Meta Graph API. @theaitoday",
        ],
        left + arr1 + engines + arr2 + reel + meta + fb,
        css,
        "IT Placement AI project card",
        highlight=True,
    )


# ------------------------------------------------------------ 2. India Intel Agent
def india_intel_agent():
    sx, sy, sw, sh = 32, 128, 152, 68
    sup = (
        f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="6" fill="{PANEL}" stroke="{ACCENT}" stroke-width="1.3"/>'
        + t(sx + 76, sy + 24, "SUPERVISOR", 10, ACCENT, anchor="middle", weight=500, ls=1.4)
        + t(sx + 76, sy + 41, "@india-intel-agent", 8.8, FG, anchor="middle", ls=0.3)
        + t(sx + 76, sy + 56, "LangGraph · Gemini", 8, MUTED, anchor="middle", ls=0.3)
    )

    # Transit companion subagent below
    tx, ty, tw, th = 32, 212, 152, 34
    sub = (
        f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="5" fill="{PANEL}" stroke="{RULE}"/>'
        + t(tx + 76, ty + 14, "TRANSIT SUBAGENT", 8.8, FG, anchor="middle", ls=1.0)
        + t(tx + 76, ty + 26, "Fetch.ai uAgents ACP", 7.8, MUTED, anchor="middle", ls=0.3)
        + f'<line x1="108" y1="196" x2="108" y2="212" stroke="{FG}" stroke-opacity=".5" stroke-dasharray="2 3"/>'
        + f'<circle r="2.6" fill="{ACCENT}"><animateMotion dur="2s" repeatCount="indefinite" path="M108 196 L108 212 L108 196"/></circle>'
    )

    # ACP wires fanning to 3 live card outputs
    outputs = [
        (106, "INTERACTIVE CARDS", "Form · Review · Carousel", FG),
        (154, "LIVE FOREX & TRAVEL", "Open ER API · IRCTC links", OCHRE),
        (202, "WEATHER & DOSSIERS", "Open-Meteo · 429 fallback", SAGE),
    ]
    wires, cards = [], []
    for k, (oy, title_o, sub_o, col) in enumerate(outputs):
        p = f"M{sx + sw} {sy + 34} C230 {sy + 34} 230 {oy + 18} 276 {oy + 18}"
        wires.append(f'<path class="flow" d="{p}" stroke="{col}" stroke-opacity=".65" fill="none"/>')
        wires.append(f'<circle r="2.6" fill="{col}"><animateMotion dur="{2.8 + k * 0.4:.1f}s" repeatCount="indefinite" path="{p}"/></circle>')
        cards.append(
            f'<rect x="278" y="{oy}" width="184" height="36" rx="5" fill="{PANEL}" stroke="{RULE}"/>'
            f'<rect x="278" y="{oy + 8}" width="3" height="20" rx="1.5" fill="{col}"/>'
            + t(292, oy + 15, title_o, 9.2, FG, weight=500, ls=1.0)
            + t(292, oy + 28, sub_o, 8.2, MUTED, ls=0.2)
        )

    # Payment tiers column on far right
    tiers = [
        ("FREE", "Public dossiers", MUTED),
        ("1.0 ASI", "VIP travel pass", OCHRE),
        ("2.0 ASI", "Investor dossier", ACCENT),
    ]
    tbox = [t(480, 99, "TIERS", 9, MUTED, ls=1.4)]
    for k, (price, desc_t, col) in enumerate(tiers):
        yy = 108 + k * 46
        tbox.append(
            f'<rect x="478" y="{yy}" width="94" height="36" rx="5" fill="{PANEL}" stroke="{RULE}"/>'
            + t(525, yy + 15, price, 9.5, col, anchor="middle", weight=500, ls=1.0)
            + t(525, yy + 28, desc_t, 7.6, MUTED, anchor="middle", ls=0.1)
        )

    top_label = t(32, 99, "MULTI-AGENT PROTOCOL", 9.5, MUTED, ls=1.4)
    return frame(
        "MULTI-AGENT INTELLIGENCE PLATFORM",
        "India Intel Agent",
        "AGENTVERSE · ASI:ONE",
        [
            "Dual-agent Fetch.ai + LangGraph system on Gemini 2.5 Flash rendering native",
            "ASI:One cards with live forex, weather, and quota-resilient fallbacks.",
        ],
        top_label + sup + sub + "".join(wires) + "".join(cards) + "".join(tbox),
        "",
        "India Intel Agent project card",
        highlight=True,
    )


# ------------------------------------------------------------ 3. Animal Story Studio
def animal_story_studio():
    stages = [
        (28,  "STORY",  "Ollama / Gemini", FG),
        (168, "FRAMES", "Blender · 2.5D",  OCHRE),
        (308, "AUDIO",  "Edge / Piper TTS", SAGE),
        (448, "UPLOAD", "YouTube OAuth",   ACCENT),
    ]
    nodes = []
    for k, (x, title_s, sub_s, col) in enumerate(stages):
        nodes.append(
            f'<rect x="{x}" y="108" width="124" height="48" rx="5" fill="{PANEL}" stroke="{ACCENT if col == ACCENT else RULE}"/>'
            + t(x + 62, 129, title_s, 10, col, anchor="middle", weight=500, ls=1.4)
            + t(x + 62, 145, sub_s, 8.2, MUTED, anchor="middle", ls=0.2)
        )
        if k < len(stages) - 1:
            nodes.append(
                f'<path class="flow" d="M{x + 124} 132 H{x + 140}" stroke="{FG}" stroke-opacity=".55" fill="none"/>'
            )

    # Bottom audio waveform & render bar
    tx, ty, tw, th = 28, 174, 398, 66
    heights = [8, 14, 10, 20, 26, 17, 12, 23, 28, 18, 11, 22, 27, 16, 12, 24, 20, 14, 23, 17, 11, 18, 14, 10]
    bars = []
    for i, bh in enumerate(heights):
        bx = tx + 14 + i * 15.5
        by = ty + 35 - bh / 2
        col = ACCENT if i in (8, 12) else FG
        bars.append(
            f'<rect class="bar" style="animation-delay:{i * .08:.2f}s" x="{bx:.1f}" y="{by:.1f}" width="6" height="{bh}" rx="3" fill="{col}" fill-opacity="{.9 if col == ACCENT else .55}"/>'
        )
    timeline = (
        f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="5" fill="{PANEL}" stroke="{RULE}"/>'
        + "".join(bars)
        + t(tx + tw - 12, ty + th - 7, "1080x1920 · 24 FPS · H.264", 8, MUTED, anchor="end", ls=0.6)
        + t(tx + 12, ty + 13, "AUDIO + SCENE TRACK", 8, MUTED, ls=1.1)
    )

    # Zero budget meter box on right
    budget = (
        f'<rect x="448" y="174" width="124" height="66" rx="5" fill="{PANEL}" stroke="{RULE}"/>'
        + t(510, 209, "₹0", 30, SAGE, "d", anchor="middle", ls=-.5)
        + t(510, 228, "ENFORCED BUDGET", 7.8, MUTED, anchor="middle", ls=1.0)
    )

    css = """
.bar{transform-box:fill-box;transform-origin:center;animation:bar 1.8s ease-in-out infinite alternate}
@keyframes bar{from{transform:scaleY(.55)}to{transform:scaleY(1.1)}}
"""
    return frame(
        "ZERO-BUDGET YOUTUBE SHORTS STUDIO",
        "Animal Story Studio",
        "₹0 API SPEND",
        [
            "Generates bilingual animated stories locally with FastAPI, OpenCV, Pillow,",
            "and Edge TTS, uploads via YouTube Data API, and learns from retention.",
        ],
        "".join(nodes) + timeline + budget,
        css,
        "Autonomous Animal Story Studio project card",
    )


# ------------------------------------------------------------ 4. Agentic AI RAG
def agentic_rag():
    # PDF doc stack
    pdfs = (
        f'<rect x="34" y="122" width="54" height="68" rx="4" fill="{PANEL}" stroke="{FAINT}"/>'
        f'<rect x="28" y="116" width="54" height="68" rx="4" fill="{PANEL}" stroke="{RULE}"/>'
        f'<line x1="38" y1="132" x2="70" y2="132" stroke="{FAINT}" stroke-width="2"/>'
        f'<line x1="38" y1="142" x2="66" y2="142" stroke="{FAINT}" stroke-width="2"/>'
        f'<line x1="38" y1="152" x2="72" y2="152" stroke="{ACCENT}" stroke-width="2"/>'
        f'<line x1="38" y1="162" x2="62" y2="162" stroke="{FAINT}" stroke-width="2"/>'
        + t(55, 204, "PDFs", 9, MUTED, anchor="middle", ls=1.2)
    )

    # FAISS vector cluster
    pts = [(146, 130, 0), (166, 124, 0), (154, 148, 1), (176, 146, 1), (144, 168, 0), (168, 170, 0), (186, 132, 0), (184, 164, 0)]
    faiss_dots = "".join(
        f'<circle cx="{px}" cy="{py}" r="{4 if hot else 2.8}" fill="{ACCENT if hot else FAINT}"/>'
        for px, py, hot in pts
    )
    faiss = (
        f'<rect x="128" y="114" width="76" height="72" rx="6" fill="{PANEL}" stroke="{RULE}"/>'
        + faiss_dots
        + t(166, 204, "FAISS INDEX", 9, MUTED, anchor="middle", ls=1.2)
    )

    # Gemini synthesis node
    gem = (
        f'<rect x="242" y="124" width="102" height="52" rx="6" fill="{PANEL}" stroke="{RULE}"/>'
        + t(293, 148, "GEMINI", 10.5, FG, anchor="middle", weight=500, ls=1.4)
        + t(293, 164, "RAG answer", 8.5, MUTED, anchor="middle", ls=0.3)
    )

    # Verify diamond
    dx, dy = 418, 150
    diamond = (
        f'<polygon points="{dx},{dy - 30} {dx + 38},{dy} {dx},{dy + 30} {dx - 38},{dy}" fill="{PANEL}" stroke="{OCHRE}" stroke-width="1.3"/>'
        + t(dx, dy + 4, "CHECK", 9, OCHRE, anchor="middle", weight=500, ls=1.2)
    )

    # Verified output badge
    out = (
        f'<rect x="492" y="130" width="80" height="40" rx="5" fill="{PANEL}" stroke="{SAGE}" stroke-width="1.3"/>'
        + t(532, 148, "CITED", 9.5, SAGE, anchor="middle", weight=500, ls=1.2)
        + t(532, 161, "answer ✓", 8.2, MUTED, anchor="middle", ls=0.2)
    )

    # Forward arrows
    fw = (
        f'<path class="flow" d="M88 150 H128" stroke="{FG}" stroke-opacity=".55" fill="none"/>'
        f'<path class="flow" d="M204 150 H242" stroke="{FG}" stroke-opacity=".55" fill="none"/>'
        f'<path class="flow" d="M344 150 H380" stroke="{FG}" stroke-opacity=".55" fill="none"/>'
        f'<path class="flow" d="M456 150 H492" stroke="{SAGE}" stroke-opacity=".8" fill="none"/>'
        + f'<circle r="3" fill="{SAGE}"><animateMotion dur="3.6s" repeatCount="indefinite" path="M88 150 H492"/></circle>'
    )

    # Self-correction retry loop via DuckDuckGo web search
    retry = (
        f'<path class="flow" d="M418 180 V222 H293 V182" stroke="{ACCENT}" stroke-opacity=".8" fill="none"/>'
        f'<path d="M288 183 L293 176 L298 183Z" fill="{ACCENT}"/>'
        + f'<rect x="308" y="210" width="96" height="22" rx="11" fill="{BG}" stroke="{ACCENT}" stroke-opacity=".7"/>'
        + t(356, 224, "WEB SEARCH", 8.2, ACCENT, anchor="middle", weight=500, ls=0.9)
        + t(430, 200, "unsupported", 8, ACCENT, ls=0.3)
    )

    return frame(
        "SELF-CORRECTING PDF Q&A",
        "Agentic AI RAG",
        "LANGCHAIN · FAISS",
        [
            "Multi-PDF semantic search with Gemini embeddings & FAISS, optional web",
            "fallback, automated answer verification, and self-correction with sources.",
        ],
        pdfs + faiss + gem + diamond + out + fw + retry,
        "",
        "Agentic AI RAG project card",
    )


def main():
    jobs = [
        ("01-it-placement-ai.svg", it_placement_ai),
        ("02-india-intel-agent.svg", india_intel_agent),
        ("03-animal-story-studio.svg", animal_story_studio),
        ("04-agentic-rag.svg", agentic_rag),
    ]
    for name, fn in jobs:
        p = OUT / name
        p.write_text(fn(), encoding="utf-8")
        print("wrote", p)


if __name__ == "__main__":
    main()
