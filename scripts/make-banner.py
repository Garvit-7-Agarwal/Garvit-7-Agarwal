"""Write adaptive banner-dark.svg and banner-light.svg for Garvit Agarwal's profile.

Run: python3 scripts/make-banner.py
"""
import random
from pathlib import Path

W, H = 1200, 360
THEMES = {
    "dark": dict(
        bg="#1d2025", fg="#ece8e0", muted="#a3a7ae", rule="#ece8e0", star="#ece8e0",
        cyan="#4fb3c2", amber="#e3a83f", green="#6cbf8a", core="#252932",
    ),
    "light": dict(
        bg="#f7f3ec", fg="#1c1f24", muted="#5d6168", rule="#1c1f24", star="#1c1f24",
        cyan="#1f8796", amber="#b87a12", green="#2e7d52", core="#eae4d9",
    ),
}


def stars(c):
    rnd = random.Random(11)
    out = []
    for i in range(68):
        x, y = rnd.uniform(30, W - 30), rnd.uniform(30, H - 30)
        if x < 680 and 68 < y < 305:
            continue
        r = rnd.choice([0.8, 1.0, 1.2, 1.5])
        out.append(f'<circle class="tw t{i % 3}" cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c["star"]}"/>')
    return "\n    ".join(out)


def diamond(x, y, c, s=5):
    return f'<path d="M{x} {y - s}L{x + s} {y}L{x} {y + s}L{x - s} {y}Z" fill="{c["amber"]}"/>'


def svg(c):
    mono = "'IBM Plex Mono',Consolas,'SFMono-Regular',Menlo,monospace"
    sans = "'Schibsted Grotesk','Segoe UI',Helvetica,Arial,sans-serif"
    cx, cy = 945, 192
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Garvit Agarwal. AI/ML and Agentic AI builder. Learn by implementing. Experiment. Ship things that run.">
  <style>
    .tw {{ animation: tw 4s ease-in-out infinite; }}
    .t1 {{ animation-delay: -1.3s; }} .t2 {{ animation-delay: -2.6s; }}
    @keyframes tw {{ 0%,100% {{ opacity: .15 }} 50% {{ opacity: .82 }} }}
    .orbit-cw {{ animation: spin 16s linear infinite; transform-origin: {cx}px {cy}px; }}
    .orbit-ccw {{ animation: spin 26s linear infinite reverse; transform-origin: {cx}px {cy}px; }}
    @keyframes spin {{ to {{ transform: rotate(360deg) }} }}
    .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.6s ease-out infinite; }}
    @keyframes pulse {{ 0% {{ transform: scale(.85); opacity: .75 }} 100% {{ transform: scale(1.75); opacity: 0 }} }}
    .packet {{ animation: fly 9s linear infinite; }}
    @keyframes fly {{ 0% {{ transform: translate(-60px, 35px); opacity: 0 }} 10% {{ opacity: 1 }} 75% {{ opacity: 1 }} 90%,100% {{ transform: translate(420px, -210px); opacity: 0 }} }}
    .caret {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
    @media (prefers-reduced-motion: reduce) {{ .tw,.orbit-cw,.orbit-ccw,.pulse,.packet,.caret {{ animation: none }} }}
  </style>
  <rect width="{W}" height="{H}" fill="{c["bg"]}"/>
  <g>
    {stars(c)}
  </g>

  <!-- hairline frame with diamond corners -->
  <rect x="18" y="18" width="{W - 36}" height="{H - 36}" fill="none" stroke="{c["rule"]}" stroke-opacity=".18"/>
  {diamond(18, 18, c)} {diamond(W - 18, 18, c)} {diamond(18, H - 18, c)} {diamond(W - 18, H - 18, c)}

  <!-- left copy -->
  <text x="64" y="88" font-family="{mono}" font-size="15" letter-spacing="2.5" fill="{c["cyan"]}">GA / 001   AI/ML + AGENTIC AI BUILDER</text>
  <text x="60" y="176" font-family="{sans}" font-size="82" font-weight="700" letter-spacing="-2" fill="{c["fg"]}">Garvit Agarwal</text>
  <text x="64" y="224" font-family="{sans}" font-size="22" fill="{c["muted"]}">Learn by implementing. Experiment. Ship things that run.<tspan class="caret" fill="{c["amber"]}"> _</tspan></text>
  <line x1="64" y1="258" x2="650" y2="258" stroke="{c["rule"]}" stroke-opacity=".18"/>
  <text x="64" y="292" font-family="{mono}" font-size="14" letter-spacing="1" fill="{c["muted"]}">LNMIIT Jaipur  <tspan fill="{c["amber"]}">&#9670;</tspan>  Mentox AI Bootcamp  <tspan fill="{c["amber"]}">&#9670;</tspan>  @theaitoday</text>
  <text x="{W - 64}" y="62" text-anchor="end" font-family="{mono}" font-size="12" letter-spacing="2" fill="{c["amber"]}">TRANSMISSION: NAMASTE</text>

  <!-- right motif: orbital autonomous agent core -->
  <circle cx="{cx}" cy="{cy}" r="114" fill="none" stroke="{c["rule"]}" stroke-opacity=".14" stroke-dasharray="2 7"/>
  <circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="{c["cyan"]}" stroke-opacity=".24" stroke-dasharray="6 6"/>
  <circle cx="{cx}" cy="{cy}" r="50" fill="none" stroke="{c["rule"]}" stroke-opacity=".22"/>
  <line x1="{cx - 128}" y1="{cy}" x2="{cx + 128}" y2="{cy}" stroke="{c["rule"]}" stroke-opacity=".1"/>
  <line x1="{cx}" y1="{cy - 118}" x2="{cx}" y2="{cy + 118}" stroke="{c["rule"]}" stroke-opacity=".1"/>

  <g class="orbit-cw">
    <circle cx="{cx + 114}" cy="{cy}" r="5" fill="{c["cyan"]}"/>
    <circle cx="{cx - 114}" cy="{cy}" r="3.5" fill="{c["amber"]}"/>
    <rect x="{cx + 102}" y="{cy - 12}" width="24" height="24" rx="12" fill="none" stroke="{c["cyan"]}" stroke-opacity=".35"/>
  </g>
  <g class="orbit-ccw">
    <path d="M{cx} {cy - 88}L{cx + 6} {cy - 82}L{cx} {cy - 76}L{cx - 6} {cy - 82}Z" fill="{c["green"]}"/>
    <circle cx="{cx}" cy="{cy + 82}" r="4.5" fill="{c["amber"]}"/>
  </g>

  <circle class="pulse" cx="{cx}" cy="{cy}" r="38" fill="none" stroke="{c["cyan"]}" stroke-width="1.4"/>
  <rect x="{cx - 42}" y="{cy - 42}" width="84" height="84" rx="18" fill="{c["core"]}" stroke="{c["cyan"]}" stroke-opacity=".65" stroke-width="1.5"/>
  <text x="{cx}" y="{cy + 2}" text-anchor="middle" font-family="{mono}" font-size="18" font-weight="700" letter-spacing="2" fill="{c["fg"]}">AGENT</text>
  <text x="{cx}" y="{cy + 21}" text-anchor="middle" font-family="{mono}" font-size="10" letter-spacing="1.6" fill="{c["cyan"]}">24/7 &#9670; $0</text>

  <!-- diagonal telemetry signal -->
  <g class="packet">
    <g transform="translate(730 300) rotate(-27)">
      <path d="M-18 0 H8" stroke="{c["amber"]}" stroke-width="1.6" stroke-opacity=".55"/>
      <path d="M12 0 L4 -4 L6 0 L4 4Z" fill="{c["amber"]}"/>
    </g>
  </g>

  <text x="{cx}" y="330" text-anchor="middle" font-family="{mono}" font-size="10.5" letter-spacing="1.8" fill="{c["muted"]}">AUTONOMOUS PIPELINES  &#9670;  MULTI-AGENT SYSTEMS</text>
</svg>
'''


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    for name, c in THEMES.items():
        (root / f"banner-{name}.svg").write_text(svg(c), encoding="utf-8")
        print("wrote", f"banner-{name}.svg")
