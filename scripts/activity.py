"""Draws the activity graph of the profile README as an SVG.

Reads only the number of contributions. Repository names are never requested.
"""

import json
import math
import os
import sys
import urllib.request
from pathlib import Path

USER = "GoatedYuno"
ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = "'Segoe UI', -apple-system, 'Helvetica Neue', 'Noto Sans', Arial, sans-serif"

QUERY = """
query($user: String!) {
  user(login: $user) {
    contributionsCollection {
      totalCommitContributions
      totalRepositoryContributions
      totalPullRequestContributions
      totalIssueContributions
    }
  }
}
"""

THEMES = {
    "dark": dict(bg="#0d1117", border="#30363d", grid="#262c36", axis="#3d444d",
                 text="#f0f6fc", muted="#9198a1", accent="#3fb950"),
    "light": dict(bg="#ffffff", border="#d1d9e0", grid="#e4e8ec", axis="#c3cad1",
                  text="#1f2328", muted="#59636e", accent="#1a7f37"),
}


def fetch(token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"user": USER}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        answer = json.load(response)
    if answer.get("errors"):
        sys.exit(f"GitHub reported an error: {answer['errors']}")
    numbers = answer["data"]["user"]["contributionsCollection"]
    # Clockwise, starting at the top
    return [
        ("Commits", numbers["totalCommitContributions"]),
        ("Repositories", numbers["totalRepositoryContributions"]),
        ("Pull requests", numbers["totalPullRequestContributions"]),
        ("Issues", numbers["totalIssueContributions"]),
    ]


def draw(values, theme):
    c = THEMES[theme]
    width, height, cx, cy, radius = 880, 330, 235, 165, 104
    directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    highest = max(1, *(count for _, count in values))
    total = sum(count for _, count in values)
    summary = ", ".join(f"{count} {name.lower()}" for name, count in values)

    def points(lengths):
        return " ".join(f"{cx + dx * r:.1f},{cy + dy * r:.1f}"
                        for (dx, dy), r in zip(directions, lengths))

    def text(x, y, content, size, color, anchor="start", weight=400):
        return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                f'fill="{color}" text-anchor="{anchor}">{content}</text>')

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="GitHub activity in the last 12 months: {summary}" font-family="{FONT}">',
        f'<rect x=".75" y=".75" width="{width - 1.5}" height="{height - 1.5}" rx="10" '
        f'fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5"/>',
    ]

    for step in (0.25, 0.5, 0.75, 1):
        svg.append(f'<polygon points="{points([radius * step] * 4)}" fill="none" stroke="{c["grid"]}" stroke-width="1.5"/>')
    svg.append(f'<path d="M{cx - radius} {cy}H{cx + radius}M{cx} {cy - radius}V{cy + radius}" '
               f'stroke="{c["axis"]}" stroke-width="1.5"/>')

    # Square root scale, so that small numbers stay visible next to many commits
    lengths = [radius * math.sqrt(count / highest) for _, count in values]
    svg.append(f'<polygon points="{points(lengths)}" fill="{c["accent"]}" fill-opacity=".28" '
               f'stroke="{c["accent"]}" stroke-width="2.5" stroke-linejoin="round"/>')
    for (dx, dy), r in zip(directions, lengths):
        svg.append(f'<circle cx="{cx + dx * r:.1f}" cy="{cy + dy * r:.1f}" r="5" '
                   f'fill="{c["accent"]}" stroke="{c["bg"]}" stroke-width="2"/>')

    gap = 14
    labels = [(cx, cy - radius - gap, "middle"), (cx + radius + gap, cy + 5, "start"),
              (cx, cy + radius + gap + 12, "middle"), (cx - radius - gap, cy + 5, "end")]
    for (name, _), (x, y, anchor) in zip(values, labels):
        svg.append(text(x, y, name, 16, c["muted"], anchor))

    left, right = 530, 838
    svg.append(text(left, 88, f"{total:,}", 52, c["text"], weight=700))
    svg.append(text(left, 116, "contributions in the last 12 months", 16, c["muted"]))
    for row, (name, count) in enumerate(values):
        y = 164 + row * 38
        svg.append(text(left, y, name, 16, c["text"]))
        svg.append(text(right, y, f"{count:,}", 16, c["text"], "end", 600))
        svg.append(f'<rect x="{left}" y="{y + 9}" width="{right - left}" height="4" rx="2" fill="{c["grid"]}"/>')
        if count:
            svg.append(f'<rect x="{left}" y="{y + 9}" width="{max(4, (right - left) * count / highest):.1f}" '
                       f'height="4" rx="2" fill="{c["accent"]}"/>')
    return "\n".join(svg + ["</svg>", ""])


def main():
    token = os.environ.get("STATS_TOKEN")
    if not token:
        print("::notice::The secret STATS_TOKEN is missing. The graph stays as it is.")
        return
    values = fetch(token)
    for theme in THEMES:
        (ASSETS / f"activity-{theme}.svg").write_text(draw(values, theme), encoding="utf-8")


if __name__ == "__main__":
    main()
