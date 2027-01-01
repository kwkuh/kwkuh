#!/usr/bin/env python3
"""Generate dual-theme (dark + light) Open-Source visual profile SVGs for kwkuh/kwkuh."""

import html
import os

ROOT = "/Users/claude/repos/kwkuh"
OUT = os.path.join(ROOT, "assets", "cards")
os.makedirs(OUT, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def build_oss_hero(theme: str) -> str:
    dark = theme == "dark"
    bg = "#0d1117" if dark else "#fafafa"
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
    blue = "#3b82f6"
    amber = "#f59e0b"

    # Pixel dot matrix accent on right side (subtle architectural matrix)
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
            y = 40 + r * 15
            if ch == "1":
                fill = accent if (r in (0, 6) or (r == 3 and c == 3)) else (fg if dark else "#18181b")
                op = "0.92" if fill == accent else ("0.22" if dark else "0.14")
            else:
                fill = grid_col
                op = "0.45"
            dots.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2.5" fill="{fill}" opacity="{op}"/>')
    dots_svg = "\n    ".join(dots)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="190" viewBox="0 0 860 190" role="img" aria-label="Kukuh Laksana (@kwkuh) Open-Source Builder">
  <defs>
    <radialGradient id="gHero" cx="84%" cy="48%" r="48%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{"0.22" if dark else "0.10"}"/>
      <stop offset="60%" stop-color="{blue}" stop-opacity="{"0.08" if dark else "0.04"}"/>
      <stop offset="100%" stop-color="{card_bg}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cHero">
      <rect x="0.5" y="0.5" width="859" height="189" rx="16"/>
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="859" height="189" rx="16" fill="{card_bg}" stroke="{border}"/>
  <rect x="0.5" y="0.5" width="859" height="189" rx="16" fill="url(#gHero)" clip-path="url(#cHero)"/>

  <!-- Top status pills -->
  <rect x="28" y="26" width="120" height="24" rx="12" fill="{pill_bg}" stroke="{pill_border}"/>
  <circle cx="42" cy="38" r="3.5" fill="{green}"/>
  <text x="52" y="42" font-family="{MONO}" font-size="11" font-weight="600" fill="{fg}">JAKARTA, ID</text>

  <rect x="156" y="26" width="154" height="24" rx="12" fill="{pill_bg}" stroke="{pill_border}"/>
  <circle cx="170" cy="38" r="3.5" fill="{accent}"/>
  <text x="180" y="42" font-family="{MONO}" font-size="11" font-weight="600" fill="{fg}">OPEN SOURCE · MIT</text>

  <!-- Main Heading -->
  <text x="28" y="88" font-family="{FONT}" font-size="30" font-weight="700" fill="{fg}" letter-spacing="-0.6">Kukuh Laksana</text>
  <text x="242" y="88" font-family="{MONO}" font-size="16" font-weight="500" fill="{subtle}">@kwkuh</text>

  <!-- Subtitle -->
  <text x="28" y="116" font-family="{FONT}" font-size="14.5" fill="{muted}">Building open-source developer infrastructure, community registries,</text>
  <text x="28" y="136" font-family="{FONT}" font-size="14.5" fill="{muted}">self-hosted AI agent runtimes, and zero-dependency CLIs.</text>

  <!-- Tech Tags -->
  <g font-family="{MONO}" font-size="11" font-weight="500">
    <rect x="28" y="150" width="84" height="22" rx="6" fill="{node_bg}" stroke="{pill_border}"/>
    <text x="70" y="165" text-anchor="middle" fill="{fg}">.indo.dev</text>

    <rect x="120" y="150" width="96" height="22" rx="6" fill="{node_bg}" stroke="{pill_border}"/>
    <text x="168" y="165" text-anchor="middle" fill="{muted}">RDAP / DNS</text>

    <rect x="224" y="150" width="108" height="22" rx="6" fill="{node_bg}" stroke="{pill_border}"/>
    <text x="278" y="165" text-anchor="middle" fill="{muted}">MCP &amp; Agents</text>

    <rect x="340" y="150" width="114" height="22" rx="6" fill="{node_bg}" stroke="{pill_border}"/>
    <text x="397" y="165" text-anchor="middle" fill="{muted}">Self-Hosted</text>
  </g>

  <!-- Right Pixel Matrix & Label -->
  <g>
    {dots_svg}
    <rect x="668" y="150" width="142" height="22" rx="6" fill="{pill_bg}" stroke="{pill_border}"/>
    <text x="739" y="165" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{muted}">openindo / oss</text>
  </g>
</svg>
'''


def build_oss_map(theme: str) -> str:
    dark = theme == "dark"
    bg = "#121720" if dark else "#ffffff"
    box_bg = "#161d29" if dark else "#f8fafc"
    border = "#262c36" if dark else "#e4e4e7"
    fg = "#f8fafc" if dark else "#09090b"
    muted = "#94a3b8" if dark else "#52525b"
    line_col = "#334155" if dark else "#cbd5e1"
    tag_bg = "#1e293b" if dark else "#f1f5f9"

    pillars = [
        {
            "x": 24,
            "color": "#ef3340",
            "title": "Registry &amp; Domain Infra",
            "sub": "Public DNS, RDAP, WHOIS &amp; portals",
            "repos": ["openindo/openindo.com", "kwkuh/open-domain", "kwkuh/domain-whois", "kwkuh/domain-marketplace", "kwkuh/domainer"],
        },
        {
            "x": 304,
            "color": "#3b82f6",
            "title": "AI Agent Runtimes",
            "sub": "Multi-tenant &amp; MCP-native stacks",
            "repos": ["kwkuh/chathermes", "kwkuh/clawdos", "kwkuh/tanpacoding", "kwkuh/chatbot-py"],
        },
        {
            "x": 584,
            "color": "#10b981",
            "title": "Offline &amp; Zero-Dep Tools",
            "sub": "Static binaries &amp; developer CLIs",
            "repos": ["kwkuh/rattlepdf", "openindo CLI (0 deps)", "MIT Licensed", "Self-Host First"],
        },
    ]

    cards_svg = []
    for p in pillars:
        x = p["x"]
        items = []
        for idx, r in enumerate(p["repos"]):
            ry = 104 + idx * 21
            items.append(
                f'<rect x="{x + 14}" y="{ry - 12}" width="224" height="17" rx="4" fill="{tag_bg}"/>'
                f'<text x="{x + 22}" y="{ry}" font-family="{MONO}" font-size="10.5" fill="{fg}">{esc(r)}</text>'
            )
        cards_svg.append(f'''
  <g>
    <rect x="{x}" y="44" width="252" height="176" rx="12" fill="{box_bg}" stroke="{border}"/>
    <rect x="{x}" y="44" width="252" height="3.5" rx="2" fill="{p["color"]}"/>
    <circle cx="{x + 18}" cy="66" r="4" fill="{p["color"]}"/>
    <text x="{x + 28}" y="70" font-family="{FONT}" font-size="13.5" font-weight="700" fill="{fg}">{p["title"]}</text>
    <text x="{x + 14}" y="86" font-family="{FONT}" font-size="11" fill="{muted}">{p["sub"]}</text>
    {"".join(items)}
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="240" viewBox="0 0 860 240" role="img" aria-label="Open-Source Ecosystem Map">
  <rect x="0.5" y="0.5" width="859" height="239" rx="16" fill="{bg}" stroke="{border}"/>
  <text x="24" y="28" font-family="{MONO}" font-size="11" font-weight="600" fill="{muted}" letter-spacing="0.8">OPEN-SOURCE ECOSYSTEM ARCHITECTURE</text>
  <line x1="276" y1="132" x2="304" y2="132" stroke="{line_col}" stroke-width="1.5" stroke-dasharray="3 3"/>
  <line x1="556" y1="132" x2="584" y2="132" stroke="{line_col}" stroke-width="1.5" stroke-dasharray="3 3"/>
  {"".join(cards_svg)}
</svg>
'''


PROJECTS = [
    {
        "slug": "oss-openindo",
        "repo": "openindo/openindo.com",
        "badge": "FLAGSHIP · MIT",
        "accent": "#ef3340",
        "line1": "Open-source Indonesian developer registry (.indo.dev),",
        "line2": "zero-dep CLI, MCP, 259+ free tiers & 64+ ID OSS repos.",
        "lang": "TypeScript",
        "lang_color": "#3178c6",
        "meta": "Registry · CLI · MCP",
    },
    {
        "slug": "oss-chathermes",
        "repo": "kwkuh/chathermes",
        "badge": "AI AGENTS · 13★",
        "accent": "#8b5cf6",
        "line1": "Self-hosted, multi-tenant AI agent platform built on",
        "line2": "Nous Research hermes-agent with 14 tools & memory.",
        "lang": "TypeScript",
        "lang_color": "#3178c6",
        "meta": "Self-Hosted · Multi-Tenant",
    },
    {
        "slug": "oss-clawdos",
        "repo": "kwkuh/clawdos",
        "badge": "RUNTIME · OSS",
        "accent": "#3b82f6",
        "line1": "Open-source control plane and multi-tenant agent",
        "line2": "runtime for OpenClaw (Next.js, Prisma, BullMQ).",
        "lang": "TypeScript",
        "lang_color": "#3178c6",
        "meta": "Control Plane · BullMQ",
    },
    {
        "slug": "oss-open-domain",
        "repo": "kwkuh/open-domain",
        "badge": "INFRA · 4★",
        "accent": "#10b981",
        "line1": "Single-binary, zero-API-key domain, RDAP, WHOIS,",
        "line2": "DNS, email security, dev-dns & native MCP toolkit.",
        "lang": "Blood",
        "lang_color": "#ef4444",
        "meta": "Single Binary · MCP",
    },
    {
        "slug": "oss-domain-marketplace",
        "repo": "kwkuh/domain-marketplace",
        "badge": "MIT · 4★",
        "accent": "#f59e0b",
        "line1": "Self-hosted domain marketplace with zero commission,",
        "line2": "no paid APIs, built on Laravel 12 and Filament v4.",
        "lang": "PHP",
        "lang_color": "#4f5d95",
        "meta": "Laravel 12 · Zero Commission",
    },
    {
        "slug": "oss-rattlepdf",
        "repo": "kwkuh/rattlepdf",
        "badge": "OFFLINE · 459 KB",
        "accent": "#06b6d4",
        "line1": "100% offline PDF toolkit in a single static binary",
        "line2": "with formally verified redaction & sanitization.",
        "lang": "Rattle",
        "lang_color": "#06b6d4",
        "meta": "Static Binary · Verified",
    },
]


def build_project_card(p: dict, theme: str) -> str:
    dark = theme == "dark"
    bg = "#121720" if dark else "#ffffff"
    border = "#262c36" if dark else "#e4e4e7"
    fg = "#f8fafc" if dark else "#09090b"
    muted = "#94a3b8" if dark else "#52525b"
    pill_bg = "#18202c" if dark else "#f4f4f5"
    pill_border = "#2d3748" if dark else "#e4e4e7"
    accent = p["accent"]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="124" viewBox="0 0 420 124" role="img" aria-label="{esc(p["repo"])}">
  <rect x="0.5" y="0.5" width="419" height="123" rx="14" fill="{bg}" stroke="{border}"/>
  <rect x="0.5" y="16" width="3.5" height="92" rx="2" fill="{accent}"/>

  <!-- Repo Title -->
  <text x="18" y="32" font-family="{MONO}" font-size="14" font-weight="700" fill="{fg}">{esc(p["repo"])}</text>

  <!-- Right Badge -->
  <rect x="292" y="16" width="112" height="20" rx="10" fill="{pill_bg}" stroke="{pill_border}"/>
  <text x="348" y="29.5" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{accent}">{esc(p["badge"])}</text>

  <!-- Description -->
  <text x="18" y="57" font-family="{FONT}" font-size="12.5" fill="{muted}">{esc(p["line1"])}</text>
  <text x="18" y="75" font-family="{FONT}" font-size="12.5" fill="{muted}">{esc(p["line2"])}</text>

  <!-- Bottom Meta -->
  <circle cx="23" cy="102" r="4.5" fill="{p["lang_color"]}"/>
  <text x="34" y="106" font-family="{MONO}" font-size="11" fill="{fg}">{esc(p["lang"])}</text>
  <text x="402" y="106" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{muted}">{esc(p["meta"])}</text>
</svg>
'''


def main():
    for theme in ("dark", "light"):
        with open(os.path.join(OUT, f"oss-hero-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_oss_hero(theme))
        with open(os.path.join(OUT, f"oss-map-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_oss_map(theme))
        for p in PROJECTS:
            with open(os.path.join(OUT, f'{p["slug"]}-{theme}.svg'), "w", encoding="utf-8") as f:
                f.write(build_project_card(p, theme))
    print(f"Generated {2 + 2 + len(PROJECTS) * 2} dual-theme Open-Source SVGs in {OUT}")


if __name__ == "__main__":
    main()
