"""Write one animated schematic SVG per project into projects/.

Run: python3 scripts/make-projects.py
"""
import textwrap
from html import escape
from pathlib import Path

W, H = 600, 330
MONO = "'IBM Plex Mono',Consolas,'SFMono-Regular',Menlo,monospace"
SANS = "'Schibsted Grotesk','Segoe UI',Helvetica,Arial,sans-serif"
BG, FG, MUTED, DIM, PANEL = "#1d2025", "#ece8e0", "#a3a7ae", "#5b6068", "#252932"
CYAN, AMBER, GREEN = "#4fb3c2", "#e3a83f", "#6cbf8a"

STYLE = """
    .draw { stroke-dasharray: 1000; stroke-dashoffset: 1000; animation: draw 2.4s ease-out .2s forwards; }
    @keyframes draw { to { stroke-dashoffset: 0 } }
    .flow { stroke-dasharray: 4 6; animation: flow 1.2s linear infinite; }
    @keyframes flow { to { stroke-dashoffset: -20 } }
    .pulse { transform-box: fill-box; transform-origin: center; animation: pulse 1.9s ease-out infinite; }
    @keyframes pulse { 0% { transform: scale(.7); opacity: .9 } 100% { transform: scale(2.4); opacity: 0 } }
    .fade { opacity: 0; animation: fade .6s ease-out forwards; }
    @keyframes fade { to { opacity: 1 } }
    .bar { transform-box: fill-box; transform-origin: center; animation: bar 1.8s ease-in-out infinite alternate; }
    @keyframes bar { from { transform: scaleY(.55) } to { transform: scaleY(1.1) } }
    @media (prefers-reduced-motion: reduce) {
      .draw,.flow,.pulse,.fade,.bar { animation: none; stroke-dashoffset: 0; opacity: 1 }
    }
"""


def t(x, y, s, size=11, fill=MUTED, font=MONO, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" '
        f'text-anchor="{anchor}" {extra}>{escape(s)}</text>'
    )


def dot_on(path, color, dur, begin="0s", r=4):
    return (
        f'<circle r="{r}" fill="{color}"><animateMotion dur="{dur}" begin="{begin}" '
        f'repeatCount="indefinite" path="{path}"/></circle>'
    )


def frame(title, kind, accent, caption, art, badge=None):
    o = [
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
        t(28, 38, kind, 11, accent, extra='letter-spacing="1.8"'),
        t(28, 72, title, 32, FG, SANS, extra='font-weight="700" letter-spacing="-.5"'),
    ]
    if badge:
        o.append(t(W - 28, 38, badge, 11, AMBER, anchor="end", extra='letter-spacing="1.4"'))
    o.append(art)
    for i, ln in enumerate(textwrap.wrap(caption, 70, break_on_hyphens=False)[:2]):
        o.append(t(28, 284 + i * 21, ln, 15, FG, SANS))
    body = "\n  ".join(o)
    label = f"{title}. {caption}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-label="{escape(label)}">\n  <style>{STYLE}</style>\n  {body}\n</svg>\n'
    )


def it_placement_ai():
    xs = [48, 166, 284, 402, 520]
    labels = ["TOPICS", "SCRIPT", "RENDER", "PUBLISH", "INSIGHTS"]
    y = 142
    a = [f'<path class="draw" d="M{xs[0]} {y} H{xs[-1]}" stroke="{DIM}" stroke-width="1.5" fill="none"/>']
    for i, (x, lb) in enumerate(zip(xs, labels)):
        col = CYAN if i in (0, 3) else (AMBER if i == 4 else FG)
        a.append(
            f'<path class="fade" style="animation-delay:{.15 + i * .2:.2f}s" '
            f'd="M{x} {y - 7}L{x + 7} {y}L{x} {y + 7}L{x - 7} {y}Z" fill="{col}"/>'
        )
        a.append(t(x, y - 18, lb, 10.5, MUTED, anchor="middle", extra='letter-spacing="1.2"'))
    a.append(f'<circle class="pulse" cx="{xs[3]}" cy="{y}" r="9" fill="none" stroke="{CYAN}"/>')
    # engine tags under RENDER
    a.append(f'<rect x="{xs[2] - 58}" y="{y + 18}" width="54" height="20" fill="{PANEL}" stroke="{DIM}"/>')
    a.append(t(xs[2] - 31, y + 32, "REMOTION", 8.5, FG, anchor="middle"))
    a.append(f'<rect x="{xs[2] + 4}" y="{y + 18}" width="54" height="20" fill="{PANEL}" stroke="{DIM}"/>')
    a.append(t(xs[2] + 31, y + 32, "THREE.JS", 8.5, FG, anchor="middle"))
    loop = f"M{xs[-1]} {y + 10} V{y + 62} H{xs[0]} V{y + 10}"
    a.append(f'<path class="flow" d="{loop}" stroke="{AMBER}" stroke-opacity=".75" fill="none"/>')
    a.append(t((xs[0] + xs[-1]) / 2, y + 82, "Meta Insights reprioritizes 6 CS categories · 5x/day", 10.5, AMBER, anchor="middle"))
    a.append(dot_on(f"M{xs[0]} {y} H{xs[-1]} V{y + 62} H{xs[0]} V{y}", CYAN, "5.2s"))
    return frame(
        "IT Placement AI",
        "AUTONOMOUS 3D & REELS PLATFORM",
        CYAN,
        "Zero-cost 24/7 pipeline rendering Remotion + Three.js interview Reels "
        "and publishing 25+ videos directly to @theaitoday.",
        "\n  ".join(a),
        "$0/MO · 25+ REELS",
    )


def india_intel_agent():
    a = [
        f'<rect x="34" y="114" width="166" height="64" fill="{PANEL}" stroke="{CYAN}" stroke-width="1.4"/>',
        t(117, 141, "SUPERVISOR", 11, CYAN, anchor="middle", extra='letter-spacing="1.4"'),
        t(117, 160, "@india-intel-agent", 9.5, FG, anchor="middle"),
        f'<rect x="34" y="198" width="166" height="42" fill="{PANEL}" stroke="{DIM}"/>',
        t(117, 217, "TRANSIT SUBAGENT", 9.5, FG, anchor="middle", extra='letter-spacing="1.0"'),
        t(117, 231, "Fetch.ai ACP", 9, MUTED, anchor="middle"),
        f'<line x1="117" y1="178" x2="117" y2="198" stroke="{DIM}" stroke-dasharray="2 3"/>',
        dot_on("M117 178 L117 198 L117 178", AMBER, "2.2s", r=3),
    ]
    outs = [
        (110, "ASI:ONE CARDS", "Form · Review · Carousel", CYAN),
        (158, "LIVE FOREX", "Open ER API · IRCTC links", AMBER),
        (206, "WEATHER + FALLBACK", "Open-Meteo · 429 safe", GREEN),
    ]
    for k, (yy, title_o, sub_o, col) in enumerate(outs):
        p = f"M200 146 C236 146 236 {yy + 18} 274 {yy + 18}"
        a.append(f'<path class="flow" d="{p}" stroke="{col}" stroke-opacity=".7" fill="none"/>')
        a.append(dot_on(p, col, f"{2.6 + k * 0.4:.1f}s", r=3))
        a.append(f'<rect x="276" y="{yy}" width="184" height="36" fill="{PANEL}" stroke="{DIM}"/>')
        a.append(f'<rect x="276" y="{yy}" width="3" height="36" fill="{col}"/>')
        a.append(t(290, yy + 15, title_o, 9.5, FG, extra='letter-spacing="0.8"'))
        a.append(t(290, yy + 28, sub_o, 8.8, MUTED))
    tiers = [("FREE", "Dossiers", MUTED), ("1.0 ASI", "VIP pass", AMBER), ("2.0 ASI", "Investor", CYAN)]
    for k, (price, desc_t, col) in enumerate(tiers):
        yy = 110 + k * 48
        a.append(f'<rect x="478" y="{yy}" width="92" height="36" fill="{PANEL}" stroke="{DIM}"/>')
        a.append(t(524, yy + 16, price, 10, col, anchor="middle", extra='letter-spacing="0.8"'))
        a.append(t(524, yy + 28, desc_t, 8.5, MUTED, anchor="middle"))
    return frame(
        "India Intel Agent",
        "MULTI-AGENT INTELLIGENCE PLATFORM",
        AMBER,
        "Dual-agent LangGraph + Gemini 2.5 Flash platform on Agentverse & "
        "ASI:One with interactive cards, live data, and ASI/FET tiers.",
        "\n  ".join(a),
        "FETCH.AI · ASI:ONE",
    )


def animal_story_studio():
    stages = [
        (34, "STORY", "Ollama / Gemini", FG),
        (170, "FRAMES", "Blender · 2.5D", AMBER),
        (306, "VOICE", "Edge / Piper TTS", CYAN),
        (442, "UPLOAD", "YT OAuth 2.0", GREEN),
    ]
    a = []
    for k, (x, title_s, sub_s, col) in enumerate(stages):
        a.append(f'<rect x="{x}" y="108" width="122" height="48" fill="{PANEL}" stroke="{col if k == 3 else DIM}"/>')
        a.append(t(x + 61, 129, title_s, 10.5, col, anchor="middle", extra='letter-spacing="1.4"'))
        a.append(t(x + 61, 145, sub_s, 8.8, MUTED, anchor="middle"))
        if k < 3:
            a.append(f'<path class="flow" d="M{x + 122} 132 H{x + 136}" stroke="{FG}" stroke-opacity=".6" fill="none"/>')
    # waveform box
    a.append(f'<rect x="34" y="176" width="394" height="62" fill="{PANEL}" stroke="{DIM}"/>')
    heights = [8, 14, 10, 20, 26, 17, 12, 23, 28, 18, 11, 22, 26, 16, 12, 24, 20, 14, 22, 17, 11, 18, 14, 10]
    for i, bh in enumerate(heights):
        bx = 48 + i * 15.5
        by = 207 - bh / 2
        col = CYAN if i in (8, 12) else FG
        a.append(
            f'<rect class="bar" style="animation-delay:{i * .08:.2f}s" x="{bx:.1f}" y="{by:.1f}" '
            f'width="5.5" height="{bh}" rx="2.5" fill="{col}" fill-opacity="{.9 if col == CYAN else .45}"/>'
        )
    a.append(t(418, 232, "1080x1920 · 24 FPS", 8.5, MUTED, anchor="end"))
    a.append(f'<rect x="442" y="176" width="122" height="62" fill="{PANEL}" stroke="{GREEN}" stroke-opacity=".7"/>')
    a.append(t(503, 210, "₹0", 28, GREEN, SANS, anchor="middle", extra='font-weight="700"'))
    a.append(t(503, 227, "API BUDGET", 8.5, MUTED, anchor="middle", extra='letter-spacing="1.2"'))
    return frame(
        "Animal Story Studio",
        "ZERO-BUDGET YOUTUBE SHORTS STUDIO",
        GREEN,
        "Generates bilingual animated stories locally with FastAPI, OpenCV, "
        "Pillow, and Edge TTS, then uploads and adapts from retention.",
        "\n  ".join(a),
        "₹0 API SPEND",
    )


def agentic_rag():
    y = 148
    a = [
        # PDFs
        f'<rect x="38" y="120" width="54" height="64" fill="{PANEL}" stroke="{DIM}"/>',
        f'<rect x="32" y="114" width="54" height="64" fill="{PANEL}" stroke="{FG}" stroke-opacity=".5"/>',
        f'<line x1="42" y1="130" x2="74" y2="130" stroke="{DIM}" stroke-width="2"/>',
        f'<line x1="42" y1="141" x2="76" y2="141" stroke="{CYAN}" stroke-width="2"/>',
        f'<line x1="42" y1="152" x2="68" y2="152" stroke="{DIM}" stroke-width="2"/>',
        t(59, 198, "PDFS", 9.5, MUTED, anchor="middle", extra='letter-spacing="1.2"'),
        # FAISS cluster
        f'<rect x="130" y="114" width="76" height="64" fill="{PANEL}" stroke="{DIM}"/>',
        f'<circle cx="150" cy="132" r="3" fill="{DIM}"/><circle cx="172" cy="126" r="3" fill="{DIM}"/>',
        f'<circle cx="158" cy="150" r="4" fill="{CYAN}"/><circle cx="182" cy="146" r="4" fill="{CYAN}"/>',
        f'<circle cx="146" cy="166" r="3" fill="{DIM}"/><circle cx="174" cy="166" r="3" fill="{DIM}"/>',
        t(168, 198, "FAISS", 9.5, MUTED, anchor="middle", extra='letter-spacing="1.2"'),
        # Gemini
        f'<rect x="246" y="122" width="98" height="48" fill="{PANEL}" stroke="{DIM}"/>',
        t(295, 145, "GEMINI", 10.5, FG, anchor="middle", extra='letter-spacing="1.4"'),
        t(295, 160, "answer gen", 8.8, MUTED, anchor="middle"),
        # Verify diamond
        f'<path d="M418 {y - 28}L452 {y}L418 {y + 28}L384 {y}Z" fill="{PANEL}" stroke="{AMBER}" stroke-width="1.4"/>',
        t(418, y + 4, "CHECK", 9.5, AMBER, anchor="middle", extra='letter-spacing="1.0"'),
        # Cited output
        f'<rect x="490" y="126" width="80" height="44" fill="{PANEL}" stroke="{GREEN}" stroke-width="1.4"/>',
        t(530, 146, "CITED", 10, GREEN, anchor="middle", extra='letter-spacing="1.2"'),
        t(530, 160, "verified", 8.8, MUTED, anchor="middle"),
        # Forward flow
        f'<path class="draw" d="M86 146 H130 M206 146 H246 M344 146 H384 M452 146 H490" stroke="{DIM}" stroke-width="1.4" fill="none"/>',
        dot_on("M86 146 H490", GREEN, "3.8s", r=3.5),
        # Self-correction retry loop
        f'<path class="flow" d="M418 {y + 28} V220 H295 V176" stroke="{AMBER}" stroke-opacity=".8" fill="none"/>',
        f'<path d="M290 177 L295 170 L300 177Z" fill="{AMBER}"/>',
        f'<rect x="308" y="209" width="96" height="22" fill="{BG}" stroke="{AMBER}" stroke-opacity=".7"/>',
        t(356, 224, "WEB SEARCH", 8.8, AMBER, anchor="middle", extra='letter-spacing="0.9"'),
        t(428, 200, "unsupported", 8.5, AMBER),
    ]
    return frame(
        "Agentic AI RAG",
        "SELF-CORRECTING PDF Q&A",
        CYAN,
        "Multi-PDF semantic search with Gemini embeddings & FAISS, DuckDuckGo "
        "web fallback, automated verification, and cited answers.",
        "\n  ".join(a),
        "LANGCHAIN · FAISS",
    )


CARDS = [
    ("it-placement-ai", it_placement_ai),
    ("india-intel-agent", india_intel_agent),
    ("animal-story-studio", animal_story_studio),
    ("agentic-rag", agentic_rag),
]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "projects"
    out.mkdir(exist_ok=True)
    for i, (slug, fn) in enumerate(CARDS, 1):
        (out / f"{i:02d}-{slug}.svg").write_text(fn(), encoding="utf-8")
    print("wrote", len(CARDS), "cards to projects/")
