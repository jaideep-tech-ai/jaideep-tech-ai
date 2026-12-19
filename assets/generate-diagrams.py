#!/usr/bin/env python3
"""
Generate dark-themed architectural diagram SVGs for P Jaideep's GitHub profile README.
Replaces collapsed <details> Mermaid blocks that can fail on GitHub with
"svg element not in render tree".

Zero external dependencies — pure Python + native SVG <animate> / <animateMotion>.
"""

import os
from html import escape

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

BG0 = "#030712"
BG1 = "#0A142C"
CYAN = "#22D3EE"
SKY = "#38BDF8"
BLUE = "#3B82F6"
VIOLET = "#8B5CF6"
PURPLE = "#6D28D9"
EMERALD = "#34D399"
TEXT = "#F8FAFC"
SLATE = "#CBD5E1"
MUTED = "#94A3B8"
FONT = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def shared_defs(width: int, height: int) -> str:
    return f"""  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG0}"/>
      <stop offset="55%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="#0C1430"/>
    </linearGradient>
    <radialGradient id="glowCyan" cx="76%" cy="22%" r="48%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowViolet" cx="22%" cy="80%" r="48%">
      <stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1D4ED8" stop-opacity="0"/>
      <stop offset="35%" stop-color="{CYAN}" stop-opacity="0.85"/>
      <stop offset="70%" stop-color="{VIOLET}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#1D4ED8" stop-opacity="0"/>
    </linearGradient>
    <filter id="softGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="3.5" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="cardClip"><rect x="0" y="0" width="{width}" height="{height}" rx="18"/></clipPath>
    <marker id="arrowSky" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{SKY}"/>
    </marker>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{BLUE}"/>
    </marker>
    <marker id="arrowCyan" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{CYAN}"/>
    </marker>
    <marker id="arrowViolet" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{VIOLET}"/>
    </marker>
    <marker id="arrowEmerald" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{EMERALD}"/>
    </marker>
  </defs>"""


def wrap_svg(width: int, height: int, title: str, body: str) -> str:
    t = escape(title)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{t}">
  <title>{t}</title>
{shared_defs(width, height)}
  <g clip-path="url(#cardClip)">
    <rect width="{width}" height="{height}" fill="url(#bgGrad)"/>
    <rect width="{width}" height="{height}" fill="url(#glowCyan)"/>
    <rect width="{width}" height="{height}" fill="url(#glowViolet)"/>
{body}
    <rect x="44" y="{height - 20}" width="{width - 88}" height="1.5" fill="url(#accentLine)" opacity="0.65"/>
    <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="17.5" fill="none" stroke="rgba(148,163,184,0.22)" stroke-width="1.2"/>
  </g>
</svg>
"""


def build_request_flow() -> str:
    W, H = 1200, 560
    xs = [124, 362, 600, 838, 1076]
    actors = [
        ("USER", "Client Browser", SKY, "rgba(56,189,248,0.42)"),
        ("NEXT.JS / REACT UI", "App Router Client", BLUE, "rgba(59,130,246,0.44)"),
        ("API ROUTE / EXPRESS", "HTTP Boundary", CYAN, "rgba(34,211,238,0.44)"),
        ("AUTH & DOMAIN LOGIC", "RBAC + Validation", VIOLET, "rgba(139,92,246,0.44)"),
        ("DATABASE", "PostgreSQL / Mongo / SQLite", EMERALD, "rgba(52,211,153,0.42)"),
    ]
    steps = [
        (1, 0, 1, "Submit action or form", False, SKY, "arrowSky"),
        (2, 1, 2, "HTTPS request + session/token", False, BLUE, "arrowBlue"),
        (3, 2, 3, "Verify identity, role & schema", False, CYAN, "arrowCyan"),
        (4, 3, 4, "Transactional read / write", False, VIOLET, "arrowViolet"),
        (5, 4, 3, "Persisted record", True, EMERALD, "arrowEmerald"),
        (6, 3, 2, "Typed result + audit entry", True, VIOLET, "arrowViolet"),
        (7, 2, 1, "Consistent status & JSON payload", True, CYAN, "arrowCyan"),
        (8, 1, 0, "Updated UI + clear feedback", True, SKY, "arrowSky"),
    ]

    parts = []
    # Header
    parts.append(f"""    <text x="44" y="38" font-family="{MONO}" font-size="11" font-weight="600" fill="{CYAN}" letter-spacing="1.8">GOVERNED FULL-STACK REQUEST FLOW</text>
    <text x="44" y="64" font-family="{FONT}" font-size="22" font-weight="700" fill="{TEXT}">How a governed full-stack request flows through the system</text>
    <rect x="974" y="32" width="182" height="28" rx="14" fill="rgba(15,23,42,0.78)" stroke="rgba(56,189,248,0.38)" stroke-width="1"/>
    <circle cx="991" cy="46" r="3.8" fill="{EMERALD}"><animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/></circle>
    <text x="1003" y="50" font-family="{MONO}" font-size="10" font-weight="600" fill="#BAE6FD" letter-spacing="0.9">8 STEPS · AUDITED</text>""")

    # Lifelines
    top_y, bot_y = 140, 480
    for x in xs:
        parts.append(
            f'    <line x1="{x}" y1="{top_y}" x2="{x}" y2="{bot_y}" stroke="rgba(148,163,184,0.28)" stroke-width="1.3" stroke-dasharray="4 6"/>'
        )

    # Subtle activation bars
    activations = [
        (xs[1], 172, 464, BLUE),
        (xs[2], 212, 424, CYAN),
        (xs[3], 252, 384, VIOLET),
        (xs[4], 292, 344, EMERALD),
    ]
    for x, y1, y2, color in activations:
        parts.append(
            f'    <rect x="{x - 4}" y="{y1}" width="8" height="{y2 - y1}" rx="4" fill="{color}" fill-opacity="0.16" stroke="{color}" stroke-opacity="0.48" stroke-width="0.9"/>'
        )

    # Top and bottom actor boxes
    for i, (name, sub, accent, border) in enumerate(actors):
        cx = xs[i]
        bw, bh = 188, 52
        bx = cx - bw / 2
        for by in (88, 480):
            parts.append(
                f"""    <g>
      <rect x="{bx:.1f}" y="{by}" width="{bw}" height="{bh}" rx="11" fill="rgba(15,23,42,0.88)" stroke="{border}" stroke-width="1.15"/>
      <rect x="{bx + 14:.1f}" y="{by + 1}" width="{bw - 28}" height="2.2" rx="1.1" fill="{accent}" opacity="0.85"/>
      <text x="{cx}" y="{by + 23}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{TEXT}" letter-spacing="0.4">{escape(name)}</text>
      <text x="{cx}" y="{by + 40}" text-anchor="middle" font-family="{FONT}" font-size="10.8" fill="{MUTED}">{escape(sub)}</text>
    </g>"""
            )

    # Sequence messages
    cycle = 8.0
    for idx, (num, src, dst, label, is_return, color, marker) in enumerate(steps):
        y = 176 + idx * 40
        sx = xs[src] + (6 if dst > src else -6)
        dx = xs[dst] + (-6 if dst > src else 6)
        mx = (sx + dx) / 2
        dash = ' stroke-dasharray="6 4"' if is_return else ""
        parts.append(
            f'    <line x1="{sx}" y1="{y}" x2="{dx}" y2="{y}" stroke="{color}" stroke-width="1.9"{dash} marker-end="url(#{marker})" opacity="0.92"/>'
        )
        # Pill background behind label for legibility (kept clear of activation bars)
        pill_w = min(214, max(126, len(label) * 5.6 + 34))
        pill_x = mx - pill_w / 2
        parts.append(
            f'    <rect x="{pill_x:.1f}" y="{y - 23}" width="{pill_w:.1f}" height="19" rx="9.5" fill="rgba(8,15,32,0.94)" stroke="{color}" stroke-opacity="0.34" stroke-width="0.9"/>'
        )
        # Step number badge
        bx = pill_x + 11
        parts.append(f'    <circle cx="{bx:.1f}" cy="{y - 13.5}" r="7.5" fill="{color}" fill-opacity="0.22" stroke="{color}" stroke-opacity="0.65" stroke-width="0.9"/>')
        parts.append(
            f'    <text x="{bx:.1f}" y="{y - 10}" text-anchor="middle" font-family="{MONO}" font-size="9.2" font-weight="700" fill="{TEXT}">{num}</text>'
        )
        text_cx = (bx + 8 + pill_x + pill_w - 6) / 2
        parts.append(
            f'    <text x="{text_cx:.1f}" y="{y - 10}" text-anchor="middle" font-family="{FONT}" font-size="10.4" font-weight="500" fill="{SLATE}">{escape(label)}</text>'
        )
        # Animated packet gliding across this step in turn
        t0 = idx * 0.125
        t1 = min(0.99, t0 + 0.12)
        parts.append(
            f"""    <circle r="3.4" fill="{color}" filter="url(#softGlow)" opacity="0">
      <animate attributeName="cx" values="{sx};{sx};{dx};{dx}" keyTimes="0;{t0:.3f};{t1:.3f};1" dur="{cycle}s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="{y};{y};{y};{y}" keyTimes="0;{t0:.3f};{t1:.3f};1" dur="{cycle}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{max(0, t0 - 0.005):.3f};{t0:.3f};{t1:.3f};{min(1, t1 + 0.015):.3f};1" dur="{cycle}s" repeatCount="indefinite"/>
    </circle>"""
        )

    return wrap_svg(
        W,
        H,
        "How a governed full-stack request flows through the system",
        "\n".join(parts),
    )


def build_mythbuster_arch() -> str:
    W, H = 1200, 340
    parts = []
    # Header
    parts.append(f"""    <text x="44" y="38" font-family="{MONO}" font-size="11" font-weight="600" fill="{CYAN}" letter-spacing="1.8">AI MYTHBUSTER · ARCHITECTURE</text>
    <text x="44" y="64" font-family="{FONT}" font-size="22" font-weight="700" fill="{TEXT}">Fake Science &amp; Viral Message Detection Pipeline</text>
    <g transform="translate(918, 32)">
      <circle cx="8" cy="14" r="4" fill="{BLUE}"/>
      <text x="17" y="18" font-family="{MONO}" font-size="10" fill="{MUTED}">CLIENT</text>
      <circle cx="78" cy="14" r="4" fill="{CYAN}"/>
      <text x="87" y="18" font-family="{MONO}" font-size="10" fill="{MUTED}">API / ENGINE</text>
      <circle cx="182" cy="14" r="4" fill="{VIOLET}"/>
      <text x="191" y="18" font-family="{MONO}" font-size="10" fill="{MUTED}">DATA / OUTPUT</text>
    </g>""")

    nodes = [
        # (x, y, w, h, tag, title, sub, fill, stroke, bar)
        (44, 134, 182, 78, "INPUT", "Viral / health claim", "WhatsApp & social text", "rgba(29,78,216,0.22)", "rgba(147,197,253,0.58)", BLUE),
        (270, 134, 188, 78, "FRONTEND", "React + Vite Client", "Claim input & report UI", "rgba(29,78,216,0.22)", "rgba(147,197,253,0.58)", BLUE),
        (502, 134, 192, 78, "GATEWAY", "Express API", "Validation + rate-limit", "rgba(14,116,144,0.24)", "rgba(103,232,249,0.58)", CYAN),
        (738, 134, 206, 78, "ANALYSIS", "Indicator Analysis Engine", "Structured claim checks", "rgba(14,116,144,0.24)", "rgba(103,232,249,0.58)", CYAN),
        (988, 92, 168, 72, "STORAGE", "MongoDB", "History & analytics", "rgba(109,40,217,0.24)", "rgba(196,181,253,0.58)", VIOLET),
        (988, 182, 168, 72, "OUTPUT", "Verdict + confidence", "Indicator breakdown", "rgba(109,40,217,0.24)", "rgba(196,181,253,0.58)", VIOLET),
    ]

    # Forward arrows (drawn under nodes so endpoints tuck cleanly)
    arrows = [
        ("M 226 173 L 266 173", SKY, "arrowSky", 0.0),
        ("M 458 173 L 498 173", BLUE, "arrowBlue", 0.8),
        ("M 694 173 L 734 173", CYAN, "arrowCyan", 1.6),
        ("M 944 162 L 966 162 L 966 128 L 984 128", VIOLET, "arrowViolet", 2.4),
        ("M 944 184 L 966 184 L 966 218 L 984 218", VIOLET, "arrowViolet", 2.4),
    ]
    for d, color, marker, delay in arrows:
        parts.append(
            f'    <path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" marker-end="url(#{marker})" opacity="0.9"/>'
        )
        parts.append(
            f"""    <circle r="3.2" fill="{color}" filter="url(#softGlow)">
      <animateMotion path="{d}" dur="2.8s" begin="{delay:.1f}s" repeatCount="indefinite"/>
    </circle>"""
        )

    # Return arrow from Verdict + confidence back to React + Vite Client
    ret_path = "M 1072 254 L 1072 284 L 364 284 L 364 216"
    parts.append(
        f'    <path d="{ret_path}" fill="none" stroke="{VIOLET}" stroke-width="1.9" stroke-dasharray="6 5" stroke-linejoin="round" marker-end="url(#arrowViolet)" opacity="0.88"/>'
    )
    parts.append(
        f"""    <circle r="3.5" fill="{VIOLET}" filter="url(#softGlow)">
      <animateMotion path="{ret_path}" dur="4.2s" begin="1.2s" repeatCount="indefinite"/>
    </circle>"""
    )
    parts.append(
        f"""    <rect x="614" y="272" width="212" height="22" rx="11" fill="rgba(8,15,32,0.94)" stroke="rgba(139,92,246,0.42)" stroke-width="0.95"/>
    <text x="720" y="287" text-anchor="middle" font-family="{MONO}" font-size="10.2" font-weight="600" fill="#DDD6FE">Verdict + confidence JSON</text>"""
    )

    # Nodes
    for x, y, w, h, tag, title, sub, fill, stroke, bar in nodes:
        cx = x + w / 2
        parts.append(
            f"""    <g>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#0B142A"/>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>
      <rect x="{x + 14}" y="{y + 1}" width="{w - 28}" height="2.4" rx="1.2" fill="{bar}" opacity="0.92"/>
      <text x="{cx}" y="{y + 22}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{MUTED}" letter-spacing="1.2">{escape(tag)}</text>
      <text x="{cx}" y="{y + 42}" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{TEXT}">{escape(title)}</text>
      <text x="{cx}" y="{y + 60}" text-anchor="middle" font-family="{FONT}" font-size="11" fill="{SLATE}" opacity="0.88">{escape(sub)}</text>
    </g>"""
        )

    return wrap_svg(
        W,
        H,
        "AI Mythbuster architecture — viral message detection pipeline",
        "\n".join(parts),
    )


def main():
    outputs = [
        ("request-flow-diagram.svg", build_request_flow()),
        ("mythbuster-architecture.svg", build_mythbuster_arch()),
    ]
    for name, content in outputs:
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Wrote {name} ({len(content.encode('utf-8')):,} bytes)")


if __name__ == "__main__":
    main()
