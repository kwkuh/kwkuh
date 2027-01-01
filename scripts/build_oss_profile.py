#!/usr/bin/env python3
"""Generate dual-theme (dark + light) OpenIndo-focused visual profile SVGs for kwkuh/kwkuh."""

import os

ROOT = "/Users/claude/repos/kwkuh"
OUT = os.path.join(ROOT, "assets", "cards")
os.makedirs(OUT, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def build_oss_hero(theme: str) -> str:
    dark = theme == "dark"
    card_bg = "#121720" if dark else "#ffffff"
    border = "#262c36" if dark else "#e4e4e7"
    fg = "#f8fafc" if dark else "#09090b"
    muted = "#94a3b8" if dark else "#52525b"
    subtle = "#64748b" if dark else "#71717a"
    pill_bg = "#18202c" if dark else "#f4f4f5"
    pill_border = "#2d3748" if dark else "#e4e4e7"
    grid_col = "#1e293b" if dark else "#e4e4e7"
    node_bg = "#161d29" if dark else "#f8fafc"
    accent = "#ef3340"
    green = "#22c55e"

    # Pixel-LED OpenIndo emblem matrix on right side
    dots = []
    pattern = [
        "0011100",
        "0110110",
        "1100011",
        "1101011",
        "1100011",
        "0110110",
        "0011100",
    ]
    for r, row in enumerate(pattern):
        for c, ch in enumerate(row):
            x = 678 + c * 18
            y = 38 + r * 15
            if ch == "1":
                fill = accent if (r == 3 and c == 3) or r in (0, 6) else (fg if dark else "#18181b")
                op = "0.95" if fill == accent else ("0.24" if dark else "0.14")
            else:
                fill = grid_col
                op = "0.45"
            dots.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2.5" fill="{fill}" opacity="{op}"/>')
    dots_svg = "\n    ".join(dots)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="190" viewBox="0 0 860 190" role="img" aria-label="Kukuh Laksana (@kwkuh) Creator of OpenIndo">
  <defs>
    <radialGradient id="gHero" cx="84%" cy="48%" r="48%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{"0.24" if dark else "0.11"}"/>
      <stop offset="100%" stop-color="{card_bg}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cHero">
      <rect x="0.5" y="0.5" width="859" height="189" rx="16"/>
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="859" height="189" rx="16" fill="{card_bg}" stroke="{border}"/>
  <rect x="0.5" y="0.5" width="859" height="189" rx="16" fill="url(#gHero)" clip-path="url(#cHero)"/>

  <!-- Top Pills -->
  <rect x="28" y="26" width="120" height="24" rx="12" fill="{pill_bg}" stroke="{pill_border}"/>
  <circle cx="42" cy="38" r="3.5" fill="{green}"/>
  <text x="52" y="42" font-family="{MONO}" font-size="11" font-weight="600" fill="{fg}">JAKARTA, ID</text>

  <rect x="156" y="26" width="194" height="24" rx="12" fill="{pill_bg}" stroke="{pill_border}"/>
  <circle cx="170" cy="38" r="3.5" fill="{accent}"/>
  <text x="180" y="42" font-family="{MONO}" font-size="11" font-weight="600" fill="{fg}">MAINTAINER · OPENINDO</text>

  <!-- Heading -->
  <text x="28" y="88" font-family="{FONT}" font-size="30" font-weight="700" fill="{fg}" letter-spacing="-0.6">Kukuh Laksana</text>
  <text x="242" y="88" font-family="{MONO}" font-size="16" font-weight="500" fill="{subtle}">@kwkuh</text>

  <!-- Subtitle -->
  <text x="28" y="116" font-family="{FONT}" font-size="14.5" fill="{muted}">Building OpenIndo: open-source developer infrastructure,</text>
  <text x="28" y="136" font-family="{FONT}" font-size="14.5" fill="{muted}">the .indo.dev community registry, zero-dep CLI &amp; AI-agent MCP.</text>

  <!-- Tags -->
  <g font-family="{MONO}" font-size="11" font-weight="500">
    <rect x="28" y="150" width="84" height="22" rx="6" fill="{node_bg}" stroke="{pill_border}"/>
    <text x="70" y="165" text-anchor="middle" fill="{fg}">.indo.dev</text>

    <rect x="120" y="150" width="102" height="22" rx="6" fill="{node_bg}" stroke="{pill_border}"/>
    <text x="171" y="165" text-anchor="middle" fill="{muted}">RDAP / WHOIS</text>

    <rect x="230" y="150" width="104" height="22" rx="6" fill="{node_bg}" stroke="{pill_border}"/>
    <text x="282" y="165" text-anchor="middle" fill="{muted}">Zero-Dep CLI</text>

    <rect x="342" y="150" width="104" height="22" rx="6" fill="{node_bg}" stroke="{pill_border}"/>
    <text x="394" y="165" text-anchor="middle" fill="{muted}">MCP &amp; Agents</text>
  </g>

  <!-- Right Pixel Matrix -->
  <g>
    {dots_svg}
    <rect x="668" y="150" width="142" height="22" rx="6" fill="{pill_bg}" stroke="{pill_border}"/>
    <text x="739" y="165" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{muted}">openindo.com</text>
  </g>
</svg>
'''


def build_openindo_arch(theme: str) -> str:
    dark = theme == "dark"
    bg = "#121720" if dark else "#ffffff"
    box_bg = "#161d29" if dark else "#f8fafc"
    border = "#262c36" if dark else "#e4e4e7"
    fg = "#f8fafc" if dark else "#09090b"
    muted = "#94a3b8" if dark else "#52525b"
    tag_bg = "#1e293b" if dark else "#f1f5f9"

    modules = [
        {
            "x": 24, "y": 50, "color": "#ef3340",
            "title": ".indo.dev Registry",
            "sub": "Community developer domain extension",
            "items": ["Free 5+ chars (GitHub Star)", "Anycast DNS &amp; 9 Presets", "Custom NS · RDAP / WHOIS"],
        },
        {
            "x": 440, "y": 50, "color": "#3b82f6",
            "title": "Zero-Dep CLI &amp; MCP",
            "sub": "AI-agent &amp; sandbox-native workflow",
            "items": ["npx github:openindo/openindo.com", "Claude · Codex · Cursor · Antigravity", "llms.txt · skills.md · OpenAPI"],
        },
        {
            "x": 24, "y": 192, "color": "#10b981",
            "title": "Open Developer Indexes",
            "sub": "Git-verified community directories",
            "items": ["259+ Free-Tier Services (/free)", "64+ Indonesian OSS Repos", "Automated Freshness Auditor"],
        },
        {
            "x": 440, "y": 192, "color": "#f59e0b",
            "title": "Nusantara Community",
            "sub": "Open identity for Indonesian builders",
            "items": ["88+ Cities Developer Wall (/wall)", "Realtime .indo.dev Explore", "Auto-Synced DOMAINS.md Bot"],
        },
    ]

    cards = []
    for m in modules:
        x, y = m["x"], m["y"]
        rows = []
        for idx, it in enumerate(m["items"]):
            iy = y + 66 + idx * 21
            rows.append(
                f'<rect x="{x + 14}" y="{iy - 12}" width="368" height="17" rx="4" fill="{tag_bg}"/>'
                f'<text x="{x + 22}" y="{iy}" font-family="{MONO}" font-size="10.5" fill="{fg}">{it}</text>'
            )
        cards.append(f'''
  <g>
    <rect x="{x}" y="{y}" width="396" height="126" rx="12" fill="{box_bg}" stroke="{border}"/>
    <rect x="{x}" y="{y}" width="396" height="3.5" rx="2" fill="{m["color"]}"/>
    <circle cx="{x + 18}" cy="{y + 22}" r="4" fill="{m["color"]}"/>
    <text x="{x + 28}" y="{y + 26}" font-family="{FONT}" font-size="14" font-weight="700" fill="{fg}">{m["title"]}</text>
    <text x="{x + 14}" y="{y + 43}" font-family="{FONT}" font-size="11.5" fill="{muted}">{m["sub"]}</text>
    {"".join(rows)}
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="338" viewBox="0 0 860 338" role="img" aria-label="OpenIndo Open-Source Architecture">
  <rect x="0.5" y="0.5" width="859" height="337" rx="16" fill="{bg}" stroke="{border}"/>
  <text x="24" y="30" font-family="{MONO}" font-size="11" font-weight="600" fill="{muted}" letter-spacing="0.8">OPENINDO/OPENINDO.COM · OPEN-SOURCE ARCHITECTURE</text>
  <text x="836" y="30" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="600" fill="#ef3340">MIT LICENSE</text>
  {"".join(cards)}
</svg>
'''


def main():
    for theme in ("dark", "light"):
        with open(os.path.join(OUT, f"oss-hero-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_oss_hero(theme))
        with open(os.path.join(OUT, f"oss-openindo-arch-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_openindo_arch(theme))
    print("Generated 4 OpenIndo-focused dual-theme SVGs.")


if __name__ == "__main__":
    main()
