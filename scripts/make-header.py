"""Profile header: editorial typography on the left, autonomous agent loop on the right.
Run: python scripts/make-header.py  ->  assets/header.svg
"""
import math
from pathlib import Path

from theme import ACCENT, BG, FAINT, FG, MUTED, PANEL, RULE, svg, text

OUT = Path(__file__).resolve().parent.parent / "assets" / "header.svg"
W, H = 1200, 340

# --- right panel: autonomous agent state loop ------------------------------
PX, PY, PW, PH = 748, 44, 412, 250
grid = [f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="6" fill="none" stroke="{RULE}"/>']
for i in range(1, 6):
    gx = PX + i * PW / 6
    grid.append(f'<line x1="{gx:.1f}" y1="{PY}" x2="{gx:.1f}" y2="{PY + PH}" stroke="{RULE}" stroke-opacity=".35"/>')
for j in range(1, 4):
    gy = PY + j * PH / 4
    grid.append(f'<line x1="{PX}" y1="{gy:.1f}" x2="{PX + PW}" y2="{gy:.1f}" stroke="{RULE}" stroke-opacity=".35"/>')

CX, CY, RX, RY = PX + PW / 2, PY + PH / 2 + 2, 114, 68
# Subtle orbital guide & flowing dashed cycle
orbit_d = (
    f"M{CX} {CY - RY} "
    f"A{RX} {RY} 0 1 1 {CX - 0.01} {CY - RY}"
)
ring = (
    f'<ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}" fill="none" stroke="{RULE}" stroke-width="1.4"/>'
    f'<ellipse class="flow" cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}" fill="none" stroke="{FG}" stroke-opacity=".45" stroke-width="1.2"/>'
)

# 6 cycle nodes
nodes = [
    (-90,  "DISCOVER", 0,   -20, "middle"),
    (-30,  "SCRIPT",   16,  -8,  "start"),
    (30,   "RENDER",   16,  14,  "start"),
    (90,   "PUBLISH",  0,   28,  "middle"),
    (150,  "INSIGHTS", -16, 14,  "end"),
    (210,  "ADAPT",    -16, -8,  "end"),
]
node_svg = []
for k, (deg, label, dx, dy, anc) in enumerate(nodes):
    a = math.radians(deg)
    nx = CX + RX * math.cos(a)
    ny = CY + RY * math.sin(a)
    # Faint radial spoke to center core
    node_svg.append(
        f'<line x1="{CX:.1f}" y1="{CY:.1f}" x2="{nx:.1f}" y2="{ny:.1f}" '
        f'stroke="{FAINT}" stroke-width="1" stroke-dasharray="2 4" stroke-opacity=".7"/>'
    )
    active = label == "PUBLISH"
    fill = ACCENT if active else FG
    if active:
        node_svg.append(f'<circle class="ping" cx="{nx:.1f}" cy="{ny:.1f}" r="7" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>')
    node_svg.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="8" fill="{BG}" stroke="{RULE}" stroke-width="1.2"/>')
    node_svg.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="3.6" fill="{fill}"/>')
    node_svg.append(text(f"{nx + dx:.1f}", f"{ny + dy:.1f}", label, "mm" if active else "m", 9.5, ACCENT if active else MUTED, anc, 1.3))

# Moving signal dot orbiting the agent loop
token = (
    f'<circle r="4.2" fill="{ACCENT}">'
    f'<animateMotion dur="7s" repeatCount="indefinite" path="{orbit_d}"/>'
    f'</circle>'
)

# Center state core
core = (
    f'<rect x="{CX - 46}" y="{CY - 20}" width="92" height="40" rx="20" fill="{PANEL}" stroke="{RULE}" stroke-width="1.2"/>'
    + text(CX, CY - 2, "STATE", "mm", 9, FG, "middle", 1.8)
    + text(CX, CY + 11, "GRAPH", "m", 8.5, MUTED, "middle", 1.6)
)

# Sweep line across grid
sweep = f'<rect class="sweep" x="{PX}" y="{PY}" width="1" height="{PH}" fill="{ACCENT}" opacity=".35"/>'
panel_label = text(PX + 2, PY - 10, "FIG I — AUTONOMOUS AGENT LOOP", "m", 9, MUTED, ls=1.4)
panel_foot = text(PX + PW - 8, PY + PH - 10, "24/7 · $0/mo", "m", 8.5, FAINT, "end", 1.0)

diagram = (
    panel_label
    + f'<g>{"".join(grid)}</g>'
    + f'<clipPath id="hc"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="6"/></clipPath>'
    + f'<g clip-path="url(#hc)">{sweep}</g>'
    + ring
    + "".join(node_svg)
    + core
    + token
    + panel_foot
)

# --- left side: editorial typography ---------------------------------------
left = (
    text(48, 64, "N° 001 · PROFILE · JAIPUR, IN", "m", 11, MUTED, ls=2)
    + text(44, 158, "Garvit Agarwal", "d", 88, FG, ls=-1.5)
    + text(48, 206, "builds AI agents that run on their own.", "di", 30, MUTED)
    + f'<line x1="48" x2="700" y1="248" y2="248" stroke="{RULE}"/>'
    + text(48, 276, "AI/ML & AGENTIC AI BUILDER", "m", 11, FG, ls=1.4)
    + text(48, 296, "LNMIIT JAIPUR · MENTOX ALUM", "m", 11, MUTED, ls=1.4)
    + text(382, 276, "25+ AUTONOMOUS REELS SHIPPED", "mm", 11, ACCENT, ls=1.3)
    + text(382, 296, "$0/MO CLOUD PIPELINES", "mm", 11, ACCENT, ls=1.3)
)

css = """
.sweep{animation:sweep 9s linear infinite}
@keyframes sweep{from{transform:translateX(0)}to{transform:translateX(412px)}}
"""

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(
    svg(W, H, left + diagram, "Garvit Agarwal — builds AI agents that run on their own. AI/ML and Agentic AI builder at LNMIIT Jaipur.", css),
    encoding="utf-8",
)
print("wrote", OUT)
