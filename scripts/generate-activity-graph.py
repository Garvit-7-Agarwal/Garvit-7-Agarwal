#!/usr/bin/env python3
"""Render a 90-day contribution activity graph SVG matching SirjanSingh's dark telemetry palette.

Usage:
  GITHUB_TOKEN=... python3 scripts/generate-activity-graph.py [output.svg] [label_step]
  python3 scripts/generate-activity-graph.py --json /path/to/stats.json [output.svg] [label_step]
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

USER = os.environ.get("GITHUB_USER", "Garvit-7-Agarwal")
DAYS = 90
WIDTH, HEIGHT = 1200, 280
BG, ACCENT, MUTED, GRID = "#1d2025", "#4fb3c2", "#a3a7ae", "#2d323b"
AMBER = "#e3a83f"
PAD_L, PAD_R, PAD_T, PAD_B = 56, 28, 48, 42

QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch_counts(token: str) -> list[tuple[dt.date, int]]:
    today = dt.datetime.now(dt.timezone.utc).date()
    start = today - dt.timedelta(days=DAYS - 1)
    variables = {
        "login": USER,
        "from": f"{start.isoformat()}T00:00:00Z",
        "to": f"{today.isoformat()}T23:59:59Z",
    }
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "activity-graph-generator",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        payload = json.load(resp)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        raise SystemExit(f"GraphQL error: {payload.get('errors') or 'user not found'}")
    return extract_counts(payload["data"]["user"], today)


def extract_counts(user_obj: dict, end_day: dt.date | None = None) -> list[tuple[dt.date, int]]:
    weeks = user_obj["contributionsCollection"]["contributionCalendar"]["weeks"]
    by_day = {
        dt.date.fromisoformat(day["date"]): day["contributionCount"]
        for week in weeks
        for day in week["contributionDays"]
    }
    today = end_day or max(by_day.keys())
    start = today - dt.timedelta(days=DAYS - 1)
    return [(start + dt.timedelta(days=i), by_day.get(start + dt.timedelta(days=i), 0)) for i in range(DAYS)]


def render(points: list[tuple[dt.date, int]], step: int) -> str:
    peak = max(c for _, c in points)
    total = sum(c for _, c in points)
    top = max(4, peak + (-peak % 4))
    plot_w = WIDTH - PAD_L - PAD_R
    plot_h = HEIGHT - PAD_T - PAD_B
    mono = "'IBM Plex Mono',Consolas,'SFMono-Regular',Menlo,monospace"

    def x(i: int) -> float:
        return PAD_L + plot_w * i / max(1, len(points) - 1)

    def y(v: int) -> float:
        return PAD_T + plot_h * (1 - v / top)

    parts = [
        f'<svg width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" fill="none" '
        f'xmlns="http://www.w3.org/2000/svg" role="img" '
        f'aria-label="GitHub contributions for {USER} over the last {DAYS} days">',
        f'<defs><linearGradient id="area" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{ACCENT}" stop-opacity=".22"/>'
        f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient></defs>',
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="{BG}"/>',
        f'<rect x=".5" y=".5" width="{WIDTH - 1}" height="{HEIGHT - 1}" fill="none" stroke="#ece8e0" stroke-opacity=".14"/>',
        f'<text x="{PAD_L}" y="29" fill="{ACCENT}" font-family="{mono}" font-size="13" letter-spacing="1.6">'
        f'CONTRIBUTIONS  &#9670;  LAST {DAYS} DAYS</text>',
        f'<text x="{WIDTH - PAD_R}" y="29" text-anchor="end" fill="{AMBER}" font-family="{mono}" font-size="13" letter-spacing="1.4">'
        f'{total} TOTAL  ·  PEAK {peak}</text>',
    ]

    for tick in range(0, top + 1, top // 4 or 1):
        parts.append(f'<line x1="{PAD_L}" x2="{WIDTH - PAD_R}" y1="{y(tick):.1f}" y2="{y(tick):.1f}" stroke="{GRID}"/>')
        parts.append(
            f'<text x="{PAD_L - 12}" y="{y(tick) + 4:.1f}" fill="{MUTED}" text-anchor="end" '
            f'font-family="{mono}" font-size="11">{tick}</text>'
        )

    for i, (day, _) in enumerate(points):
        if i % step == 0 or i == len(points) - 1:
            parts.append(
                f'<text x="{x(i):.1f}" y="{HEIGHT - 15}" fill="{MUTED}" text-anchor="middle" '
                f'font-family="{mono}" font-size="11">{day.strftime("%b %d").replace(" 0", " ")}</text>'
            )

    line_d = " ".join(f'{"M" if i == 0 else "L"}{x(i):.1f},{y(c):.1f}' for i, (_, c) in enumerate(points))
    area_d = f'{line_d} L{x(len(points) - 1):.1f},{y(0):.1f} L{x(0):.1f},{y(0):.1f} Z'
    parts.append(f'<path d="{area_d}" fill="url(#area)"/>')
    parts.append(f'<path d="{line_d}" stroke="{ACCENT}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    for i, (day, count) in enumerate(points):
        col = AMBER if (count == peak and peak > 0) else ACCENT
        r = "4.2" if (count == peak and peak > 0) else "2.6"
        parts.append(
            f'<circle cx="{x(i):.1f}" cy="{y(count):.1f}" r="{r}" fill="{col}">'
            f'<title>{day.isoformat()}: {count} contributions</title></circle>'
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> int:
    args = sys.argv[1:]
    if "--json" in args:
        idx = args.index("--json")
        raw = json.loads(Path(args[idx + 1]).read_text(encoding="utf-8"))
        user_obj = raw["data"]["user"] if "data" in raw else raw
        rest = [a for i, a in enumerate(args) if i not in (idx, idx + 1)]
        output = rest[0] if rest else "github-activity-graph.svg"
        step = int(rest[1]) if len(rest) > 1 else 7
        points = extract_counts(user_obj)
    else:
        output = args[0] if args else "github-activity-graph.svg"
        step = int(args[1]) if len(args) > 1 else 7
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            raise SystemExit("GITHUB_TOKEN is not set")
        points = fetch_counts(token)

    Path(output).write_text(render(points, step), encoding="utf-8")
    print(f"Wrote {output} ({DAYS} days, labels every {step} days)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
