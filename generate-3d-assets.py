#!/usr/bin/env python3
"""
Generate 8 original, hand-crafted, animated isometric 3D SVGs for P Jaideep's
GitHub profile README (jaideep-tech-ai/jaideep-tech-ai).

Zero external dependencies — pure Python math + native SVG <animate> / <animateMotion>.
Palette: Obsidian Midnight (#040714 / #0B1220), Electric Cobalt (#1D4ED8 / #3B82F6),
         Luminous Cyan (#00D4FF / #22D3EE), Controlled Violet (#6D28D9 / #A78BFA).
"""

import math
import os

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# Shared palette
BG0 = "#030712"
BG1 = "#0A142C"
BG2 = "#0F1E42"
GRID = "#1E3A5F"
CYAN = "#22D3EE"
BLUE = "#3B82F6"
COBALT = "#1D4ED8"
VIOLET = "#8B5CF6"
PURPLE = "#6D28D9"
EMERALD = "#34D399"
AMBER = "#FBBF24"
TEXT = "#F8FAFC"
MUTED = "#94A3B8"
FONT = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def iso(x: float, y: float, z: float, ox: float, oy: float, s: float = 1.0):
    """Project 3D (x, y, z) coordinates into 2D isometric SVG pixels."""
    px = ox + (x - y) * 0.8660254 * s
    py = oy + (x + y) * 0.5 * s - z * s
    return round(px, 1), round(py, 1)


def pts(points) -> str:
    return " ".join(f"{p[0]},{p[1]}" for p in points)


def hex_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def shade(hex_col: str, factor: float) -> str:
    r, g, b = hex_rgb(hex_col)
    r = max(0, min(255, int(r * factor)))
    g = max(0, min(255, int(g * factor)))
    b = max(0, min(255, int(b * factor)))
    return f"#{r:02x}{g:02x}{b:02x}"


def iso_box(x, y, z, w, d, h, ox, oy, s=1.0, top="#38BDF8", left="#1D4ED8", right="#1E3A8A", stroke="rgba(148,163,184,0.28)", opacity=1.0):
    """Render an isometric cuboid with top, left (front-west), and right (front-east) faces."""
    p000 = iso(x, y, z, ox, oy, s)
    p100 = iso(x + w, y, z, ox, oy, s)
    p010 = iso(x, y + d, z, ox, oy, s)
    p110 = iso(x + w, y + d, z, ox, oy, s)
    p001 = iso(x, y, z + h, ox, oy, s)
    p101 = iso(x + w, y, z + h, ox, oy, s)
    p011 = iso(x, y + d, z + h, ox, oy, s)
    p111 = iso(x + w, y + d, z + h, ox, oy, s)
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    return (
        f'<g{op}>'
        f'<polygon points="{pts([p010, p110, p111, p011])}" fill="{left}" stroke="{stroke}" stroke-width="0.8"/>'
        f'<polygon points="{pts([p100, p110, p111, p101])}" fill="{right}" stroke="{stroke}" stroke-width="0.8"/>'
        f'<polygon points="{pts([p001, p101, p111, p011])}" fill="{top}" stroke="{stroke}" stroke-width="0.9"/>'
        f'</g>'
    )


def svg_shell(w: int, h: int, inner: str, title: str, extra_defs: str = "") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">
  <title>{title}</title>
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG0}"/>
      <stop offset="52%" stop-color="{BG1}"/>
      <stop offset="100%" stop-color="#0C1430"/>
    </linearGradient>
    <radialGradient id="glowCyan" cx="72%" cy="46%" r="48%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowViolet" cx="28%" cy="62%" r="46%">
      <stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowBlue" cx="50%" cy="35%" r="55%">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="{BLUE}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accentLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{COBALT}" stop-opacity="0"/>
      <stop offset="35%" stop-color="{CYAN}" stop-opacity="0.9"/>
      <stop offset="68%" stop-color="{VIOLET}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{COBALT}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glassShine" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.22"/>
      <stop offset="48%" stop-color="#FFFFFF" stop-opacity="0.02"/>
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0.06"/>
    </linearGradient>
    <filter id="softGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="4.5" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="strongGlow" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="8" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="cardClip"><rect x="0" y="0" width="{w}" height="{h}" rx="18"/></clipPath>
    {extra_defs}
  </defs>
  <g clip-path="url(#cardClip)">
    <rect width="{w}" height="{h}" fill="url(#bgGrad)"/>
    <rect width="{w}" height="{h}" fill="url(#glowCyan)"/>
    <rect width="{w}" height="{h}" fill="url(#glowViolet)"/>
    <rect width="{w}" height="{h}" fill="url(#glowBlue)"/>
    {inner}
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="17.5" fill="none" stroke="rgba(148,163,184,0.22)" stroke-width="1.2"/>
  </g>
</svg>
"""


def iso_grid(ox, oy, cols, rows, step, s=1.0, opacity=0.22):
    lines = []
    for i in range(cols + 1):
        a = iso(i * step, 0, 0, ox, oy, s)
        b = iso(i * step, rows * step, 0, ox, oy, s)
        lines.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{GRID}" stroke-width="1" opacity="{opacity}"/>')
    for j in range(rows + 1):
        a = iso(0, j * step, 0, ox, oy, s)
        b = iso(cols * step, j * step, 0, ox, oy, s)
        lines.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{GRID}" stroke-width="1" opacity="{opacity}"/>')
    return "\n".join(lines)


def write(name: str, content: str):
    path = os.path.join(OUT_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {name} ({len(content):,} bytes)")


# ---------------------------------------------------------------------------
# 1. HERO-3D: Isometric Floating Skyline + P JAIDEEP Editorial Title
# ---------------------------------------------------------------------------
def build_hero():
    W, H = 1200, 420
    ox, oy = 845, 195
    parts = [iso_grid(ox - 125, oy - 35, 7, 7, 42, 0.95, 0.34)]

    # Back-to-front sorted isometric skyline towers (x, y, height, color, bob_amp, dur, delay)
    towers = [
        (0, 0, 58, "#1E40AF", 5, 5.2, 0.0),
        (1, 0, 92, "#2563EB", 7, 6.0, 0.4),
        (2, 0, 68, "#4F46E5", 6, 5.6, 0.8),
        (3, 0, 128, "#7C3AED", 9, 6.4, 0.2),
        (4, 0, 76, "#0284C7", 5, 4.9, 1.1),
        (0, 1, 86, "#0369A1", 7, 5.8, 0.6),
        (1, 1, 142, "#0EA5E9", 10, 6.8, 0.1),
        (2, 1, 178, "#22D3EE", 12, 7.2, 0.5),
        (3, 1, 118, "#6366F1", 8, 5.5, 0.9),
        (4, 1, 64, "#1E3A8A", 5, 4.8, 1.3),
        (0, 2, 50, "#312E81", 4, 5.1, 0.3),
        (1, 2, 108, "#3B82F6", 8, 6.1, 0.7),
        (2, 2, 134, "#8B5CF6", 9, 6.3, 1.0),
        (3, 2, 88, "#06B6D4", 6, 5.3, 0.2),
        (4, 2, 52, "#1D4ED8", 5, 4.7, 1.5),
        (1, 3, 62, "#0284C7", 5, 5.0, 0.4),
        (2, 3, 98, "#4F46E5", 7, 5.9, 0.8),
        (3, 3, 72, "#2563EB", 6, 5.4, 1.2),
    ]
    towers.sort(key=lambda t: (t[0] + t[1]))
    step = 42
    for idx, (gx, gy, th, col, amp, dur, delay) in enumerate(towers):
        top_c = shade(col, 1.28)
        left_c = shade(col, 0.86)
        right_c = shade(col, 0.56)
        x0, y0 = (gx - 2) * step, (gy - 1.5) * step
        box = iso_box(x0, y0, 0, 30, 30, th, ox, oy, 0.95, top=top_c, left=left_c, right=right_c, stroke="rgba(226,232,240,0.22)")
        # Glowing cap beacon on tallest 3 towers
        cap = ""
        if th >= 134:
            cx, cy = iso(x0 + 15, y0 + 15, th + 10, ox, oy, 0.95)
            cap = (
                f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#F8FAFC" filter="url(#softGlow)">'
                f'<animate attributeName="opacity" values="0.5;1;0.5" dur="{round(dur * 0.55, 2)}s" begin="{delay}s" repeatCount="indefinite"/>'
                f'</circle>'
            )
        # Subtle lit window strips on front faces
        wins = []
        if th >= 80:
            for wz in range(20, th - 14, 22):
                a = iso(x0 + 6, y0 + 30, wz, ox, oy, 0.95)
                b = iso(x0 + 24, y0 + 30, wz, ox, oy, 0.95)
                wins.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#E0F2FE" stroke-width="2" stroke-linecap="round" opacity="0.45"/>')
        parts.append(
            f'<g>{box}{"".join(wins)}{cap}'
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="0 0; 0 -{amp}; 0 0" dur="{dur}s" begin="{delay}s" '
            f'keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" calcMode="spline" repeatCount="indefinite"/>'
            f'</g>'
        )

    # Sparse twinkling atmospheric stars
    stars = [(60, 56), (140, 92), (240, 48), (390, 62), (485, 118), (540, 44), (620, 88), (1120, 60), (1080, 128), (1150, 290), (88, 360), (310, 378), (560, 364)]
    for i, (sx, sy) in enumerate(stars):
        r = 1.6 if i % 2 == 0 else 1.1
        parts.append(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="{CYAN if i % 3 == 0 else "#E2E8F0"}"><animate attributeName="opacity" values="0.2;0.95;0.2" dur="{3.2 + (i % 4) * 0.8:.1f}s" begin="{(i * 0.35):.2f}s" repeatCount="indefinite"/></circle>')

    # Editorial left identity lockup
    parts.append(f'''
    <g>
      <rect x="64" y="84" width="258" height="28" rx="14" fill="rgba(15,23,42,0.72)" stroke="rgba(56,189,248,0.42)" stroke-width="1"/>
      <circle cx="80" cy="98" r="4" fill="{EMERALD}"><animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/></circle>
      <text x="93" y="102" font-family="{MONO}" font-size="11" font-weight="600" fill="#BAE6FD" letter-spacing="0.8">OPEN TO INTERNSHIPS · INDIA</text>

      <text x="64" y="182" font-family="{FONT}" font-size="68" font-weight="800" fill="{TEXT}" letter-spacing="-1.5">P JAIDEEP</text>
      <rect x="64" y="198" width="290" height="3" rx="1.5" fill="url(#accentLine)"/>

      <text x="64" y="232" font-family="{MONO}" font-size="14.5" font-weight="600" fill="{CYAN}" letter-spacing="2.2">FULL-STACK · APPLIED AI · OPEN SOURCE</text>
      <text x="64" y="266" font-family="{FONT}" font-size="15" fill="#CBD5E1">B.Tech CSE @ Lovely Professional University (CGPA 8.09)</text>
      <text x="64" y="290" font-family="{FONT}" font-size="14" fill="{MUTED}">Shipping Next.js, TypeScript, Node.js &amp; geospatial AI systems that hold up beyond demos.</text>

      <g transform="translate(64, 326)">
        <rect x="0" y="0" width="166" height="38" rx="9" fill="rgba(15,23,42,0.78)" stroke="rgba(56,189,248,0.34)" stroke-width="1"/>
        <text x="14" y="16" font-family="{MONO}" font-size="9.5" fill="{MUTED}" letter-spacing="1">CODENEXUS 2026</text>
        <text x="14" y="30" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{TEXT}">Rank #29 / 1,537</text>

        <rect x="178" y="0" width="154" height="38" rx="9" fill="rgba(15,23,42,0.78)" stroke="rgba(139,92,246,0.38)" stroke-width="1"/>
        <text x="192" y="16" font-family="{MONO}" font-size="9.5" fill="{MUTED}" letter-spacing="1">KESTRA OSS</text>
        <text x="192" y="30" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{TEXT}">2 Merged PRs</text>

        <rect x="344" y="0" width="144" height="38" rx="9" fill="rgba(15,23,42,0.78)" stroke="rgba(52,211,153,0.34)" stroke-width="1"/>
        <text x="358" y="16" font-family="{MONO}" font-size="9.5" fill="{MUTED}" letter-spacing="1">PRODUCTION</text>
        <text x="358" y="30" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{TEXT}">6 Live Web Apps</text>
      </g>
    </g>
    ''')

    # Ambient bottom scan hairline
    parts.append(f'<rect x="64" y="394" width="1072" height="1.5" fill="url(#accentLine)" opacity="0.7"/>')
    write("hero-3d.svg", svg_shell(W, H, "\n".join(parts), "P Jaideep — Full-Stack Developer, Applied AI, and Open Source"))


# ---------------------------------------------------------------------------
# 2. SHIP-LOOP-3D: plan → build → test → ship → iterate
# ---------------------------------------------------------------------------
def build_ship_loop():
    W, H = 1200, 250
    stages = [
        ("01", "PLAN", "Constraints &amp; schema", COBALT, "#60A5FA"),
        ("02", "BUILD", "Type-safe full stack", "#2563EB", CYAN),
        ("03", "TEST", "Auth, QA &amp; edge cases", PURPLE, "#C4B5FD"),
        ("04", "SHIP", "Live Vercel deploy", "#0284C7", "#67E8F9"),
        ("05", "ITERATE", "Measure &amp; simplify", "#4F46E5", "#A5B4FC"),
    ]
    parts = [
        f'<text x="48" y="42" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{CYAN}" letter-spacing="2">ENGINEERING LOOP · HOW I SHIP</text>',
        f'<rect x="48" y="54" width="1104" height="1" fill="url(#accentLine)" opacity="0.5"/>',
    ]
    centers = []
    for i, (num, label, sub, col, top_col) in enumerate(stages):
        cx = 152 + i * 224
        cy = 132
        centers.append((cx, cy))
        # Isometric platform slab
        parts.append(iso_box(-36, -36, 0, 72, 72, 18, cx, cy, 0.92, top=shade(col, 0.78), left=shade(col, 0.56), right=shade(col, 0.36), stroke=top_col))
        # Sequential lighting halo
        parts.append(
            f'<ellipse cx="{cx}" cy="{cy - 16}" rx="42" ry="18" fill="none" stroke="{top_col}" stroke-width="2" opacity="0.15">'
            f'<animate attributeName="opacity" values="0.12;0.95;0.12;0.12" keyTimes="0;0.15;0.32;1" dur="7.5s" begin="{i * 1.5}s" repeatCount="indefinite"/>'
            f'</ellipse>'
        )
        parts.append(
            f'<text x="{cx}" y="{cy - 16}" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="#E0F2FE">{num}</text>'
            f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="800" fill="{TEXT}" letter-spacing="1.2">{label}</text>'
            f'<text x="{cx}" y="{cy + 66}" text-anchor="middle" font-family="{FONT}" font-size="11.5" fill="{MUTED}">{sub}</text>'
        )

    # Track path + glowing packet looping smoothly
    path_d = "M 152 115 " + " ".join(f"L {cx} {cy - 17}" for cx, cy in centers[1:])
    parts.append(f'<path id="loopPath" d="{path_d}" fill="none" stroke="rgba(56,189,248,0.28)" stroke-width="2" stroke-dasharray="6 6"/>')
    parts.append(
        f'<circle r="5.5" fill="{CYAN}" filter="url(#softGlow)">'
        f'<animateMotion dur="7.5s" repeatCount="indefinite"><mpath href="#loopPath"/></animateMotion>'
        f'</circle>'
    )
    # Return feedback arc beneath
    parts.append(
        f'<path id="retPath" d="M 1048 164 C 1048 234, 152 234, 152 164" fill="none" stroke="rgba(139,92,246,0.38)" stroke-width="1.6" stroke-dasharray="5 5"/>'
        f'<circle r="4" fill="{VIOLET}" filter="url(#softGlow)">'
        f'<animateMotion dur="5s" repeatCount="indefinite"><mpath href="#retPath"/></animateMotion>'
        f'</circle>'
        f'<text x="600" y="232" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="#A78BFA" letter-spacing="1.8">FEEDBACK &amp; REFINEMENT LOOP</text>'
    )
    write("ship-loop-3d.svg", svg_shell(W, H, "\n".join(parts), "Engineering loop: Plan, Build, Test, Ship, Iterate"))


# ---------------------------------------------------------------------------
# 3. STACK-ORBIT-3D: Core Isometric Cube + 10 Orbiting Tech Nodes
# ---------------------------------------------------------------------------
def build_stack_orbit():
    W, H = 1200, 340
    cx, cy = 600, 178
    parts = [
        f'<text x="48" y="40" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{CYAN}" letter-spacing="2">CORE STACK IN ORBIT</text>',
        f'<text x="1152" y="40" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{MUTED}">verified repository dependencies</text>',
        f'<rect x="48" y="52" width="1104" height="1" fill="url(#accentLine)" opacity="0.45"/>',
        # Dual tilted orbital track ellipses
        f'<ellipse cx="{cx}" cy="{cy}" rx="420" ry="96" fill="none" stroke="rgba(56,189,248,0.22)" stroke-width="1.5" stroke-dasharray="5 5"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="285" ry="66" fill="none" stroke="rgba(139,92,246,0.28)" stroke-width="1.5"/>',
    ]

    # Central isometric glowing core cube
    parts.append(
        f'<g>'
        f'{iso_box(-46, -46, 0, 92, 92, 54, cx, cy + 16, 1.0, top="#38BDF8", left="#1D4ED8", right="#4C1D95", stroke="#E0F2FE")}'
        f'<text x="{cx}" y="{cy - 20}" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="#040714" letter-spacing="1.2">CORE</text>'
        f'<text x="{cx}" y="{cy - 6}" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="800" fill="#040714">STACK</text>'
        f'<animateTransform attributeName="transform" type="translate" values="0 0; 0 -8; 0 0" dur="4.8s" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" calcMode="spline" repeatCount="indefinite"/>'
        f'</g>'
    )

    outer_nodes = [
        ("TypeScript", "#3178C6", 0.0),
        ("Next.js 16", "#38BDF8", 0.166),
        ("React 19", "#22D3EE", 0.333),
        ("Node.js", "#34D399", 0.5),
        ("PostgreSQL", "#60A5FA", 0.666),
        ("MongoDB", "#4ADE80", 0.833),
    ]
    inner_nodes = [
        ("Prisma", "#A78BFA", 0.12),
        ("Tailwind", "#38BDF8", 0.37),
        ("Express", "#94A3B8", 0.62),
        ("C++ / DSA", "#F472B6", 0.87),
    ]

    def orbit_pill(label, accent, rx, ry, dur, frac):
        begin = -round(dur * frac, 2)
        # Generate elliptical path starting at right apex
        p = f"M {cx + rx} {cy} A {rx} {ry} 0 1 1 {cx - rx} {cy} A {rx} {ry} 0 1 1 {cx + rx} {cy} Z"
        pw = max(84, len(label) * 7.8 + 26)
        return (
            f'<g>'
            f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{p}"/>'
            f'<animate attributeName="opacity" values="0.96;1;0.52;0.42;0.52;1;0.96" keyTimes="0;0.15;0.45;0.5;0.55;0.85;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
            f'<rect x="{-pw/2:.1f}" y="-14" width="{pw:.1f}" height="28" rx="14" fill="#0B1328" stroke="{accent}" stroke-width="1.4"/>'
            f'<circle cx="{-pw/2 + 13:.1f}" cy="0" r="3.5" fill="{accent}"/>'
            f'<text x="6" y="4" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="600" fill="{TEXT}">{label}</text>'
            f'</g>'
        )

    for label, acc, frac in outer_nodes:
        parts.append(orbit_pill(label, acc, 420, 96, 26, frac))
    for label, acc, frac in inner_nodes:
        parts.append(orbit_pill(label, acc, 285, 66, 18, frac))

    write("stack-orbit-3d.svg", svg_shell(W, H, "\n".join(parts), "Tech stack orbiting a central core cube"))


# ---------------------------------------------------------------------------
# 4. ARCHITECTURE-3D: 4-Layer Isometric Full-Stack Architecture
# ---------------------------------------------------------------------------
def build_architecture():
    W, H = 1200, 390
    ox = 720
    layers = [
        (286, "L4 · PERSISTENCE", "PostgreSQL · MongoDB · SQLite · Prisma / Drizzle", "#1E3A8A", "#0284C7"),
        (228, "L3 · DOMAIN &amp; AI", "Services · Rule Engine · RAG / LLM · Audit Chain", "#4C1D95", VIOLET),
        (170, "L2 · API &amp; AUTH", "REST / Express · Server RBAC · Input Validation", "#1D4ED8", BLUE),
        (112, "L1 · CLIENT UI", "Next.js 16 · React · Tailwind · Leaflet · Recharts", "#0E7490", CYAN),
    ]
    parts = [
        f'<text x="48" y="40" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{CYAN}" letter-spacing="2">FULL-STACK ARCHITECTURE · LAYERED ISOMETRIC VIEW</text>',
        f'<text x="1152" y="40" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{MUTED}">Unified Mentor + shipped apps</text>',
        f'<rect x="48" y="52" width="1104" height="1" fill="url(#accentLine)" opacity="0.45"/>',
    ]

    for idx, (ly, title, desc, fill_c, accent) in enumerate(layers):
        # Wide thin isometric slab
        parts.append(iso_box(-120, -76, 0, 240, 152, 16, ox, ly, 0.85, top=shade(fill_c, 1.15), left=shade(fill_c, 0.72), right=shade(fill_c, 0.45), stroke=accent, opacity=0.92))
        # Left editorial callout label linked with thin horizontal line
        lx = 48
        y_mid = ly - 10
        parts.append(
            f'<line x1="382" y1="{y_mid}" x2="540" y2="{y_mid}" stroke="{accent}" stroke-width="1" stroke-dasharray="4 4" opacity="0.65"/>'
            f'<circle cx="382" cy="{y_mid}" r="3.5" fill="{accent}"/>'
            f'<rect x="{lx}" y="{y_mid - 22}" width="328" height="44" rx="10" fill="rgba(11,19,40,0.85)" stroke="{accent}" stroke-width="1" stroke-opacity="0.5"/>'
            f'<text x="{lx + 14}" y="{y_mid - 3}" font-family="{MONO}" font-size="11" font-weight="700" fill="{accent}" letter-spacing="1">{title}</text>'
            f'<text x="{lx + 14}" y="{y_mid + 14}" font-family="{FONT}" font-size="11.5" fill="#CBD5E1">{desc}</text>'
        )

    # Vertical animated request/response conduits through center of stack
    for i, (dx, col, down) in enumerate([(-34, CYAN, True), (0, VIOLET, False), (34, EMERALD, True)]):
        x_p = ox + dx
        y_start, y_end = (102, 278) if down else (278, 102)
        parts.append(
            f'<line x1="{x_p}" y1="100" x2="{x_p}" y2="278" stroke="{col}" stroke-width="1.2" stroke-dasharray="3 4" opacity="0.45"/>'
            f'<circle cx="{x_p}" cy="{y_start}" r="4.5" fill="{col}" filter="url(#softGlow)">'
            f'<animate attributeName="cy" values="{y_start};{y_end}" dur="{2.4 + i * 0.4:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="{2.4 + i * 0.4:.1f}s" repeatCount="indefinite"/>'
            f'</circle>'
        )
    parts.append(f'<text x="{ox}" y="370" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{MUTED}" letter-spacing="1.4">REQUEST / RESPONSE PACKETS · SERVER-SIDE AUTH BOUNDARY</text>')
    write("architecture-3d.svg", svg_shell(W, H, "\n".join(parts), "Four-layer isometric full-stack architecture diagram"))


# ---------------------------------------------------------------------------
# 5. JALGUARD-3D: Signals → Honest Boundary → Rule Engine → Field Action
# ---------------------------------------------------------------------------
def build_jalguard():
    W, H = 1200, 350
    parts = [
        f'<text x="48" y="40" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{CYAN}" letter-spacing="2">JALGUARD · URBAN WATER RESILIENCE PIPELINE</text>',
        f'<text x="1152" y="40" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{EMERALD}">LIVE Open-Meteo + labelled SIMULATED fallback</text>',
        f'<rect x="48" y="52" width="1104" height="1" fill="url(#accentLine)" opacity="0.45"/>',
        # Dashed boundary around decision core
        f'<rect x="400" y="88" width="380" height="214" rx="16" fill="rgba(14,165,233,0.05)" stroke="rgba(34,211,238,0.45)" stroke-width="1.4" stroke-dasharray="7 5"/>',
        f'<text x="590" y="109" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="600" fill="{CYAN}" letter-spacing="1.6">TRANSPARENT RULE ENGINE v0.9 · SERVER RBAC</text>',
    ]

    inputs = [
        (114, "Open-Meteo", "live weather", "#0284C7"),
        (170, "Geo Layers", "Leaflet assets", "#2563EB"),
        (226, "Field Reports", "citizen pins", "#4F46E5"),
        (282, "SIM Fallback", "timeout-safe", "#7C3AED"),
    ]
    for i, (iy, t1, t2, col) in enumerate(inputs):
        parts.append(
            f'<rect x="64" y="{iy - 20}" width="212" height="40" rx="10" fill="#0B1328" stroke="{col}" stroke-width="1.3"/>'
            f'<text x="80" y="{iy - 2}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{TEXT}">{t1}</text>'
            f'<text x="262" y="{iy + 3}" text-anchor="end" font-family="{MONO}" font-size="10" fill="{MUTED}">{t2}</text>'
            f'<path id="jgIn{i}" d="M 276 {iy} C 335 {iy}, 365 198, 468 198" fill="none" stroke="{col}" stroke-width="1.4" opacity="0.5"/>'
            f'<circle r="4" fill="{CYAN}" filter="url(#softGlow)"><animateMotion dur="{2.8 + i * 0.35:.2f}s" repeatCount="indefinite"><mpath href="#jgIn{i}"/></animateMotion></circle>'
        )

    # Central isometric cube
    parts.append(
        f'<g>{iso_box(-52, -52, 0, 104, 104, 52, 590, 212, 0.95, top="#38BDF8", left="#0369A1", right="#1E3A8A", stroke="#E0F2FE")}'
        f'<text x="590" y="176" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="#040714">SCORE</text>'
        f'<text x="590" y="191" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#040714">FACTORS</text>'
        f'<animateTransform attributeName="transform" type="translate" values="0 0; 0 -6; 0 0" dur="4.4s" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" calcMode="spline" repeatCount="indefinite"/></g>'
        f'<text x="590" y="284" text-anchor="middle" font-family="{MONO}" font-size="10" fill="#BAE6FD">EN / हिन्दी · honest DEMO tags</text>'
    )

    outputs = [
        (140, "Risk Map", "priority layers", CYAN),
        (198, "Field Task", "evidence upload", BLUE),
        (256, "Supervisor QA", "verified closure", EMERALD),
    ]
    for i, (oy, t1, t2, col) in enumerate(outputs):
        parts.append(
            f'<path id="jgOut{i}" d="M 712 198 C 795 198, 822 {oy}, 892 {oy}" fill="none" stroke="{col}" stroke-width="1.5" opacity="0.55"/>'
            f'<circle r="4" fill="{col}" filter="url(#softGlow)"><animateMotion dur="{2.6 + i * 0.4:.2f}s" begin="0.8s" repeatCount="indefinite"><mpath href="#jgOut{i}"/></animateMotion></circle>'
            f'<rect x="892" y="{oy - 22}" width="256" height="44" rx="10" fill="#0B1328" stroke="{col}" stroke-width="1.3"/>'
            f'<text x="908" y="{oy - 2}" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{TEXT}">{t1}</text>'
            f'<text x="1132" y="{oy + 3}" text-anchor="end" font-family="{MONO}" font-size="10" fill="{MUTED}">{t2}</text>'
        )

    write("jalguard-3d.svg", svg_shell(W, H, "\n".join(parts), "JALGUARD waterlogging intervention pipeline"))


# ---------------------------------------------------------------------------
# 6. BRANDSHIELD-3D: 5-Stage Governed Pre-Publishing Pipeline
# ---------------------------------------------------------------------------
def build_brandshield():
    W, H = 1200, 340
    steps = [
        ("01", "INGEST", "Brand rules\n&amp; tokens", COBALT),
        ("02", "PRE-FLIGHT", "Text + visual\ndrift scan", "#4F46E5"),
        ("03", "CITATIONS", "Exact source\nrule findings", VIOLET),
        ("04", "REMEDIATE", "Guided fix\n&amp; re-scan", "#0284C7"),
        ("05", "AUDIT LOG", "SHA-256\nhash chain", EMERALD),
    ]
    parts = [
        f'<text x="48" y="40" font-family="{MONO}" font-size="11.5" font-weight="600" fill="#A78BFA" letter-spacing="2">BRANDSHIELD AI · PRE-PUBLISHING GOVERNANCE</text>',
        f'<text x="1152" y="40" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{MUTED}">4 role dashboards · 902 EN/हिन्दी keys</text>',
        f'<rect x="48" y="52" width="1104" height="1" fill="url(#accentLine)" opacity="0.45"/>',
        f'<path id="bsRail" d="M 140 176 L 1060 176" stroke="rgba(167,139,250,0.35)" stroke-width="2" stroke-dasharray="6 5"/>',
    ]
    for i, (num, title, sub, col) in enumerate(steps):
        cx = 140 + i * 230
        cy = 186
        parts.append(iso_box(-44, -44, 0, 88, 88, 28 + (i % 2) * 14, cx, cy, 0.92, top=shade(col, 1.18), left=shade(col, 0.72), right=shade(col, 0.44), stroke="#E0E7FF"))
        line1, line2 = sub.split("\n")
        parts.append(
            f'<text x="{cx}" y="{cy - 48 - (i % 2) * 12}" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{CYAN}">{num}</text>'
            f'<text x="{cx}" y="{cy + 78}" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="800" fill="{TEXT}" letter-spacing="1">{title}</text>'
            f'<text x="{cx}" y="{cy + 98}" text-anchor="middle" font-family="{FONT}" font-size="11" fill="{MUTED}">{line1}</text>'
            f'<text x="{cx}" y="{cy + 114}" text-anchor="middle" font-family="{FONT}" font-size="11" fill="{MUTED}">{line2}</text>'
        )
    # Scanning laser beam over Stage 02 (Pre-Flight)
    parts.append(
        f'<line x1="322" y1="115" x2="418" y2="115" stroke="{CYAN}" stroke-width="2.5" filter="url(#softGlow)">'
        f'<animate attributeName="y1" values="112;196;112" dur="3.0s" repeatCount="indefinite"/>'
        f'<animate attributeName="y2" values="112;196;112" dur="3.0s" repeatCount="indefinite"/>'
        f'</line>'
    )
    parts.append(
        f'<circle r="6" fill="{TEXT}" filter="url(#softGlow)"><animateMotion dur="5.8s" repeatCount="indefinite"><mpath href="#bsRail"/></animateMotion></circle>'
    )
    write("brandshield-3d.svg", svg_shell(W, H, "\n".join(parts), "BrandShield AI five-stage pre-publishing compliance pipeline"))


# ---------------------------------------------------------------------------
# 7. DEPLOYMENTS-3D: 6 Live Deployed Apps as Isometric Browser Windows
# ---------------------------------------------------------------------------
def build_deployments():
    W, H = 1200, 360
    apps = [
        ("JALGUARD", "jalpari-ai.vercel.app", "#0EA5E9"),
        ("BrandShield AI", "brandshield-ai-next.vercel.app", "#8B5CF6"),
        ("SafeHer", "safeher-women-safety-platform", "#F43F5E"),
        ("Aatmanirbhar Nari", "aatmanirbhar-nari-red.vercel.app", "#F59E0B"),
        ("DCGMS", "grievance-portal.vercel.app", "#3B82F6"),
        ("AquaHarvest", "aquaharvest-eight.vercel.app", "#10B981"),
    ]
    parts = [
        f'<text x="48" y="40" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{CYAN}" letter-spacing="2">LIVE DEPLOYMENTS · 6 PRODUCTION VERCEL APPS</text>',
        f'<text x="1152" y="40" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{EMERALD}">all verified HTTP 200</text>',
        f'<rect x="48" y="52" width="1104" height="1" fill="url(#accentLine)" opacity="0.45"/>',
    ]
    for i, (name, url, col) in enumerate(apps):
        col_i = i % 3
        row_i = i // 3
        x = 64 + col_i * 368
        y = 84 + row_i * 126
        parts.append(
            f'<g transform="translate({x},{y})">'
            f'<rect x="0" y="0" width="336" height="104" rx="12" fill="#0B1328" stroke="rgba(148,163,184,0.24)" stroke-width="1.2"/>'
            # Mini browser chrome
            f'<rect x="0" y="0" width="336" height="26" rx="12" fill="#111C38"/>'
            f'<rect x="0" y="14" width="336" height="12" fill="#111C38"/>'
            f'<circle cx="16" cy="13" r="3.5" fill="#EF4444" opacity="0.8"/>'
            f'<circle cx="28" cy="13" r="3.5" fill="#F59E0B" opacity="0.8"/>'
            f'<circle cx="40" cy="13" r="3.5" fill="#22C55E" opacity="0.8"/>'
            f'<circle cx="316" cy="13" r="4" fill="{EMERALD}"><animate attributeName="opacity" values="1;0.3;1" dur="{2.0 + i * 0.3:.1f}s" repeatCount="indefinite"/></circle>'
            # Content preview bar
            f'<rect x="18" y="42" width="6" height="44" rx="3" fill="{col}"/>'
            f'<text x="36" y="57" font-family="{FONT}" font-size="16" font-weight="800" fill="{TEXT}">{name}</text>'
            f'<text x="36" y="77" font-family="{MONO}" font-size="10.5" fill="{MUTED}">{url}</text>'
            # Wireframe blocks right
            f'<rect x="256" y="42" width="62" height="20" rx="5" fill="{col}" opacity="0.22" stroke="{col}" stroke-opacity="0.5"/>'
            f'<rect x="256" y="68" width="40" height="8" rx="4" fill="rgba(148,163,184,0.22)"/>'
            f'<rect x="256" y="80" width="62" height="8" rx="4" fill="rgba(148,163,184,0.14)"/>'
            # Subtle rolling shine bar
            f'<rect x="0" y="0" width="336" height="104" rx="12" fill="url(#glassShine)" opacity="0.18">'
            f'<animate attributeName="opacity" values="0.06;0.55;0.06" keyTimes="0;0.18;0.4" dur="7.2s" begin="{i * 1.2}s" repeatCount="indefinite"/>'
            f'</rect>'
            f'</g>'
        )
    write("deployments-3d.svg", svg_shell(W, H, "\n".join(parts), "Six live deployed web applications on Vercel"))


# ---------------------------------------------------------------------------
# 8. ACHIEVEMENTS-3D: Rolling Illuminated Milestone Monoliths
# ---------------------------------------------------------------------------
def build_achievements():
    W, H = 1200, 320
    milestones = [
        ("Sep 2026", "Gear UP S5", "LPU SIH Gateway", 52, "#0284C7"),
        ("Oct 2026", "Kestra #417", "PR Merged", 78, "#6D28D9"),
        ("Oct 2026", "Kestra #359", "PR Merged", 96, VIOLET),
        ("Oct 2026", "Zinnovatio 4.0", "Team Apex · CU", 68, BLUE),
        ("Nov 2026", "CodeNexus", "Rank #29/1,537", 126, CYAN),
        ("Dec 2026", "Unified Mentor", "6-mo Intern Done", 112, EMERALD),
        ("Dec 2026", "Orchestrate", "#2,076 / 4,459", 92, AMBER),
    ]
    parts = [
        f'<text x="48" y="40" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{CYAN}" letter-spacing="2">VERIFIED MILESTONE TIMELINE · 2026</text>',
        f'<rect x="48" y="52" width="1104" height="1" fill="url(#accentLine)" opacity="0.45"/>',
    ]
    for i, (date, title, sub, h, col) in enumerate(milestones):
        cx = 128 + i * 157
        cy = 228
        parts.append(
            f'<g>'
            f'{iso_box(-28, -28, 0, 56, 56, h, cx, cy, 0.85, top=shade(col, 1.25), left=shade(col, 0.78), right=shade(col, 0.48), stroke="#E2E8F0")}'
            f'<circle cx="{cx}" cy="{cy - h * 0.85 - 12}" r="4.5" fill="{col}" filter="url(#softGlow)">'
            f'<animate attributeName="opacity" values="0.25;1;0.25" keyTimes="0;0.15;0.32" dur="8.4s" begin="{i * 1.2}s" repeatCount="indefinite"/>'
            f'</circle>'
            f'<text x="{cx}" y="268" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="800" fill="{TEXT}">{title}</text>'
            f'<text x="{cx}" y="285" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{col}">{sub}</text>'
            f'<text x="{cx}" y="300" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{MUTED}">{date}</text>'
            f'</g>'
        )
    write("achievements-3d.svg", svg_shell(W, H, "\n".join(parts), "2026 verified hackathons, internship, and open source milestones"))


if __name__ == "__main__":
    build_hero()
    build_ship_loop()
    build_stack_orbit()
    build_architecture()
    build_jalguard()
    build_brandshield()
    build_deployments()
    build_achievements()
    print("All 8 isometric 3D SVGs generated cleanly.")
