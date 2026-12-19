#!/usr/bin/env python3
"""
Generate assets/github-stats-3d.svg from the live public GitHub API.
Zero external dependencies. Run daily via .github/workflows/stats.yml.

Usage:
    python3 assets/generate-stats-card.py jaideep-tech-ai
"""

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "github-stats-3d.svg")
FONT = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

LANG_COLORS = {
    "TypeScript": "#38BDF8",
    "JavaScript": "#FBBF24",
    "Dart": "#22D3EE",
    "Python": "#60A5FA",
    "C++": "#F472B6",
    "Shell": "#34D399",
    "CSS": "#A78BFA",
    "HTML": "#FB923C",
    "Java": "#F87171",
}


def gh_get(url: str):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "jaideep-stats-card"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def iso(x, y, z, ox, oy, s=1.0):
    return round(ox + (x - y) * 0.8660254 * s, 1), round(oy + (x + y) * 0.5 * s - z * s, 1)


def pts(p):
    return " ".join(f"{a},{b}" for a, b in p)


def shade(h, f):
    h = h.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return f"#{max(0,min(255,int(r*f))):02x}{max(0,min(255,int(g*f))):02x}{max(0,min(255,int(b*f))):02x}"


def iso_bar(cx, cy, w, h, color):
    p000 = iso(-w / 2, -w / 2, 0, cx, cy)
    p100 = iso(w / 2, -w / 2, 0, cx, cy)
    p010 = iso(-w / 2, w / 2, 0, cx, cy)
    p110 = iso(w / 2, w / 2, 0, cx, cy)
    p001 = iso(-w / 2, -w / 2, h, cx, cy)
    p101 = iso(w / 2, -w / 2, h, cx, cy)
    p011 = iso(-w / 2, w / 2, h, cx, cy)
    p111 = iso(w / 2, w / 2, h, cx, cy)
    return (
        f'<polygon points="{pts([p010,p110,p111,p011])}" fill="{shade(color,0.82)}" stroke="rgba(226,232,240,0.22)" stroke-width="0.8"/>'
        f'<polygon points="{pts([p100,p110,p111,p101])}" fill="{shade(color,0.52)}" stroke="rgba(226,232,240,0.22)" stroke-width="0.8"/>'
        f'<polygon points="{pts([p001,p101,p111,p011])}" fill="{shade(color,1.18)}" stroke="rgba(226,232,240,0.28)" stroke-width="0.9"/>'
    )


def main():
    username = sys.argv[1] if len(sys.argv) > 1 else "jaideep-tech-ai"
    user = gh_get(f"https://api.github.com/users/{username}")
    repos = gh_get(f"https://api.github.com/users/{username}/repos?per_page=100&type=owner")
    merged_search = gh_get(f"https://api.github.com/search/issues?q=author:{username}+type:pr+is:merged")

    public_repos = user.get("public_repos", len(repos))
    followers = user.get("followers", 0)
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    merged_prs = merged_search.get("total_count", 0)

    lang_bytes = {}
    for r in repos:
        if r.get("fork"):
            continue
        try:
            langs = gh_get(r["languages_url"])
            for k, v in langs.items():
                lang_bytes[k] = lang_bytes.get(k, 0) + v
        except Exception:
            pass

    total_bytes = sum(lang_bytes.values()) or 1
    top_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:5]

    W, H = 1200, 340
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d UTC")

    kpis = [
        ("PUBLIC REPOS", str(public_repos), "#38BDF8"),
        ("MERGED PRS", str(merged_prs), "#A78BFA"),
        ("TOTAL STARS", str(total_stars), "#FBBF24"),
        ("FOLLOWERS", str(followers), "#34D399"),
    ]
    kpi_svg = []
    for i, (label, val, col) in enumerate(kpis):
        x = 48 + (i % 2) * 246
        y = 88 + (i // 2) * 108
        kpi_svg.append(
            f'<rect x="{x}" y="{y}" width="226" height="90" rx="14" fill="#0B1328" stroke="{col}" stroke-opacity="0.38" stroke-width="1.2"/>'
            f'<text x="{x + 20}" y="{y + 30}" font-family="{MONO}" font-size="10.5" fill="#94A3B8" letter-spacing="1.4">{label}</text>'
            f'<text x="{x + 20}" y="{y + 68}" font-family="{FONT}" font-size="34" font-weight="800" fill="{col}">{val}</text>'
        )

    # 3D isometric bar chart for real byte shares
    bar_svg = []
    max_pct = (top_langs[0][1] / total_bytes) if top_langs else 1
    for i, (lang, b) in enumerate(top_langs):
        pct = 100.0 * b / total_bytes
        bh = max(18, int((b / total_bytes) / max_pct * 116))
        cx = 640 + i * 104
        cy = 248
        col = LANG_COLORS.get(lang, "#38BDF8")
        bar_svg.append(
            f'<g>{iso_bar(cx, cy, 44, bh, col)}'
            f'<text x="{cx}" y="{cy - bh - 30}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="#F8FAFC">{pct:.1f}%</text>'
            f'<text x="{cx}" y="276" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="{col}">{lang}</text>'
            f'</g>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Live GitHub statistics and 3D language distribution for {username}">
  <title>GitHub stats for {username}</title>
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#030712"/><stop offset="55%" stop-color="#0A142C"/><stop offset="100%" stop-color="#0F1D3F"/>
    </linearGradient>
    <linearGradient id="line" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1D4ED8" stop-opacity="0"/><stop offset="40%" stop-color="#22D3EE" stop-opacity="0.85"/><stop offset="75%" stop-color="#8B5CF6" stop-opacity="0.85"/><stop offset="100%" stop-color="#1D4ED8" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <text x="48" y="42" font-family="{MONO}" font-size="11.5" font-weight="600" fill="#22D3EE" letter-spacing="2">GITHUB STATS · @{username}</text>
    <text x="1152" y="42" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="#94A3B8">live API · updated {updated}</text>
    <rect x="48" y="54" width="1104" height="1" fill="url(#line)"/>
    {"".join(kpi_svg)}
    <text x="848" y="84" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="#94A3B8" letter-spacing="1.6">3D LANGUAGE SHARE (BY BYTES · NON-FORK REPOS)</text>
    {"".join(bar_svg)}
    <text x="48" y="316" font-family="{MONO}" font-size="10" fill="#64748B">Generated directly from GitHub REST API via assets/generate-stats-card.py · regenerated daily by .github/workflows/stats.yml</text>
    <rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="17.5" fill="none" stroke="rgba(148,163,184,0.22)" stroke-width="1.2"/>
  </g>
</svg>
"""
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Wrote {OUT_PATH} ({len(svg):,} bytes) — repos={public_repos}, prs={merged_prs}, stars={total_stars}, followers={followers}, langs={top_langs}")


if __name__ == "__main__":
    main()
