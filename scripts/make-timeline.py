"""Write timeline SVGs into timeline/: one clickable card per milestone.

Run: python3 scripts/make-timeline.py
"""
import textwrap
from html import escape
from pathlib import Path

W, H = 1200, 214
SPINE = 216
MONO = "'IBM Plex Mono',Consolas,'SFMono-Regular',Menlo,monospace"
SANS = "'Schibsted Grotesk','Segoe UI',Helvetica,Arial,sans-serif"
C = dict(bg="#1d2025", fg="#ece8e0", muted="#a3a7ae", rule="#ece8e0", cyan="#4fb3c2", amber="#e3a83f", chip="#262a31")

MILESTONES = [
    dict(
        slug="it-placement-ai",
        when=("DEC", "2026"),
        live=True,
        org="IT Placement AI · @theaitoday",
        role="AUTONOMOUS REELS PLATFORM  ·  $0/MONTH CLOUD",
        detail="Built a 24/7 pipeline across 6 CS interview categories with Remotion + Three.js rendering, "
               "triple-redundant scheduling, 23 pytest tests, and 25+ published Instagram Reels.",
        tags=["REMOTION", "THREE.JS", "SUPABASE", "META API"],
    ),
    dict(
        slug="fetchai",
        when=("OCT", "2026"),
        org="India Intel Agent · Fetch.ai",
        role="MULTI-AGENT HACKATHON BUILD  ·  AGENTVERSE / ASI:ONE",
        detail="Supervisor + transit subagent communicating over Fetch.ai uAgents ACP with LangGraph, "
               "Gemini 2.5 Flash, native interactive cards, live forex/weather, and ASI/FET tiers.",
        tags=["LANGGRAPH", "UAGENTS", "GEMINI"],
    ),
    dict(
        slug="rag-ml",
        when=("SEP", "2026"),
        org="Agentic AI RAG & 100 Days of ML",
        role="SELF-CORRECTING RAG  ·  CORE ML NOTEBOOKS",
        detail="Shipped a multi-PDF RAG app using Gemini embeddings, FAISS, DuckDuckGo web fallback, "
               "and automated answer verification alongside 35+ structured ML notebooks.",
        tags=["LANGCHAIN", "FAISS", "STREAMLIT", "SCIKIT-LEARN"],
    ),
    dict(
        slug="mentox-lnmiit",
        when=("2025–", "2026"),
        org="LNMIIT Jaipur · Mentox AI Bootcamp",
        role="GENERATIVE AI & AGENTIC SYSTEMS TRACK",
        detail="Completed weekly LangChain & CampusX implementations covering LCEL, retrievers, RAG, "
               "and LangGraph state workflows while practicing DSA and competitive programming in C++.",
        tags=["PYTHON", "C++", "LANGCHAIN", "DSA"],
    ),
]


def card(e, first, last):
    lines = textwrap.wrap(e["detail"], 98)[:2]
    top = 0 if not first else 64
    bot = H if not last else 64
    node_y = 64
    o = [
        f'<rect width="{W}" height="{H}" fill="{C["bg"]}"/>',
        f'<line x1="{SPINE}" y1="{top}" x2="{SPINE}" y2="{bot}" stroke="{C["rule"]}" stroke-opacity=".22"/>',
    ]
    if e.get("live"):
        o.append(f'<circle class="pulse" cx="{SPINE}" cy="{node_y}" r="9" fill="none" stroke="{C["cyan"]}"/>')
    col = C["cyan"] if e.get("live") else C["amber"]
    o.append(f'<path d="M{SPINE} {node_y - 8}L{SPINE + 8} {node_y}L{SPINE} {node_y + 8}L{SPINE - 8} {node_y}Z" fill="{col}"/>')
    o.append(f'<text x="{SPINE - 30}" y="{node_y - 2}" text-anchor="end" font-family="{MONO}" font-size="15" letter-spacing="1.5" fill="{C["muted"]}">{escape(e["when"][0])}</text>')
    o.append(f'<text x="{SPINE - 30}" y="{node_y + 26}" text-anchor="end" font-family="{SANS}" font-size="30" font-weight="700" fill="{C["fg"]}">{escape(e["when"][1])}</text>')
    x0, y0, cw, ch = 276, 22, W - 276 - 24, H - 44
    o.append(f'<rect class="frame" x="{x0}" y="{y0}" width="{cw}" height="{ch}" fill="none" stroke="{C["rule"]}" stroke-opacity=".2" pathLength="100"/>')
    o.append(f'<line x1="{SPINE + 10}" y1="{node_y}" x2="{x0}" y2="{node_y}" stroke="{C["rule"]}" stroke-opacity=".22" stroke-dasharray="2 4"/>')
    tx = x0 + 26
    o.append(f'<text x="{tx}" y="{y0 + 40}" font-family="{SANS}" font-size="25" font-weight="700" fill="{C["fg"]}">{escape(e["org"])}</text>')
    o.append(f'<text x="{x0 + cw - 22}" y="{y0 + 36}" text-anchor="end" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{C["amber"]}">OPEN &#8599;</text>')
    o.append(f'<text x="{tx}" y="{y0 + 64}" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{C["cyan"]}">{escape(e["role"])}</text>')
    for i, ln in enumerate(lines):
        o.append(f'<text x="{tx}" y="{y0 + 94 + i * 23}" font-family="{SANS}" font-size="17" fill="{C["muted"]}">{escape(ln)}</text>')
    cx = tx
    cy = y0 + ch - 34
    for i, tag in enumerate(e["tags"]):
        w = len(tag) * 8.4 + 22
        o.append(
            f'<g class="chip" style="animation-delay:{0.4 + i * 0.1:.2f}s">'
            f'<rect x="{cx:.0f}" y="{cy}" width="{w:.0f}" height="22" fill="{C["chip"]}" stroke="{C["rule"]}" stroke-opacity=".15"/>'
            f'<text x="{cx + 11:.0f}" y="{cy + 15}" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{C["fg"]}">{escape(tag)}</text></g>'
        )
        cx += w + 8
    body = "\n  ".join(o)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(e["org"])}, {escape(e["role"].title())}">
  <style>
    .frame {{ stroke-dasharray: 100; stroke-dashoffset: 100; animation: draw 1.4s ease-out .1s forwards; }}
    @keyframes draw {{ to {{ stroke-dashoffset: 0 }} }}
    .chip {{ opacity: 0; animation: in .5s ease-out forwards; }}
    @keyframes in {{ to {{ opacity: 1 }} }}
    .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.2s ease-out infinite; }}
    @keyframes pulse {{ 0% {{ transform: scale(.8); opacity: .9 }} 100% {{ transform: scale(2.2); opacity: 0 }} }}
    @media (prefers-reduced-motion: reduce) {{ .frame,.chip,.pulse {{ animation: none; stroke-dashoffset: 0; opacity: 1 }} }}
  </style>
  {body}
</svg>
'''


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "timeline"
    out.mkdir(exist_ok=True)
    n = len(MILESTONES)
    for i, e in enumerate(MILESTONES):
        (out / f"{i + 1:02d}-{e['slug']}.svg").write_text(card(e, i == 0, i == n - 1), encoding="utf-8")
    print("wrote", n, "cards to timeline/")
