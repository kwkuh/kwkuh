#!/usr/bin/env python3
"""Generate world-class dual-theme (dark + light) true pixel-art SVGs for kwkuh/kwkuh."""
from __future__ import annotations

import base64
import html
import os

ROOT = "/Users/claude/repos/kwkuh"
LOGOS = os.path.join(ROOT, "assets", "logos")
OUT = os.path.join(ROOT, "assets", "cards")
os.makedirs(OUT, exist_ok=True)

MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"

PIXEL_FONT = {
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    " ": ["000", "000", "000", "000", "000", "000", "000"],
}


def load_logo_data_uri(filename: str) -> str:
    raw = open(os.path.join(LOGOS, filename), "rb").read()
    b64 = base64.b64encode(raw).decode("ascii")
    mime = "image/svg+xml" if filename.endswith(".svg") else "image/png"
    return f"data:{mime};base64,{b64}"


def draw_pixel_text(text: str, x0: int, y0: int, px: int, fill: str, shadow: str | None = None) -> str:
    rects = []
    cx = x0
    for ch in text.upper():
        grid = PIXEL_FONT.get(ch, PIXEL_FONT[" "])
        w = len(grid[0])
        if shadow:
            for r, row in enumerate(grid):
                for c, bit in enumerate(row):
                    if bit == "1":
                        rects.append(
                            f'<rect x="{cx + c * px + px // 2}" y="{y0 + r * px + px // 2}" '
                            f'width="{px}" height="{px}" fill="{shadow}"/>'
                        )
        for r, row in enumerate(grid):
            for c, bit in enumerate(row):
                if bit == "1":
                    rects.append(
                        f'<rect x="{cx + c * px}" y="{y0 + r * px}" '
                        f'width="{px}" height="{px}" fill="{fill}"/>'
                    )
        cx += (w + 1) * px
    return "\n    ".join(rects)


def draw_pixel_grid_sprite(grid: list[str], x0: int, y0: int, px: int, palette: dict[str, str]) -> str:
    rects = []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            col = palette.get(ch)
            if col:
                rects.append(f'<rect x="{x0 + c * px}" y="{y0 + r * px}" width="{px}" height="{px}" fill="{col}"/>')
    return "\n    ".join(rects)


def pixel_box(x: int, y: int, w: int, h: int, fill: str, border: str, shadow: str | None = None, step: int = 4) -> str:
    def poly(ox: int, oy: int) -> str:
        pts = [
            (ox + step, oy),
            (ox + w - step, oy),
            (ox + w - step, oy + step),
            (ox + w, oy + step),
            (ox + w, oy + h - step),
            (ox + w - step, oy + h - step),
            (ox + w - step, oy + h),
            (ox + step, oy + h),
            (ox + step, oy + h - step),
            (ox, oy + h - step),
            (ox, oy + step),
            (ox + step, oy + step),
        ]
        return " ".join(f"{px},{py}" for px, py in pts)

    out = []
    if shadow:
        out.append(f'<polygon points="{poly(x + step, y + step)}" fill="{shadow}"/>')
    out.append(f'<polygon points="{poly(x, y)}" fill="{fill}" stroke="{border}" stroke-width="2"/>')
    return "\n  ".join(out)


def build_nusantara_pixel_map(x0: int, y0: int, px: int, land: str, land_hi: str, beacon_red: str, beacon_grn: str) -> str:
    map_rows = [
        "............................................",
        "..##........................................",
        "...###....................####..............",
        "....###..................######.............",
        ".....###................########............",
        "......####..............###+#####...##......",
        ".......####............####++####...###.....",
        "........####...........###G######..##.###...",
        ".........####..........##########..##..##...",
        "..........###...........########...##.......",
        "...........###...........#####.....###......",
        "............##......................##......",
        ".............R####G####.............##..####",
        "..............#####+#####G##.......###.#####",
        "..................###..##.##.#.......#######",
        ".........................#..#.##.....####G##",
        ".......................................#####",
        ".........................................###",
        "............................................",
    ]
    pal = {"#": land, "+": land_hi, "R": beacon_red, "G": beacon_grn}
    parts = [draw_pixel_grid_sprite(map_rows, x0, y0, px, pal)]
    for r, row in enumerate(map_rows):
        for c, ch in enumerate(row):
            if ch in ("R", "G"):
                col = beacon_red if ch == "R" else beacon_grn
                bx = x0 + c * px
                by = y0 + r * px
                parts.append(f'<rect x="{bx - px}" y="{by}" width="{px}" height="{px}" fill="{col}" opacity="0.35"/>')
                parts.append(f'<rect x="{bx + px}" y="{by}" width="{px}" height="{px}" fill="{col}" opacity="0.35"/>')
                parts.append(f'<rect x="{bx}" y="{by - px}" width="{px}" height="{px}" fill="{col}" opacity="0.35"/>')
                parts.append(f'<rect x="{bx}" y="{by + px}" width="{px}" height="{px}" fill="{col}" opacity="0.35"/>')
    return "\n    ".join(parts)


def build_pixel_mascot(x0: int, y0: int, px: int, dark: bool) -> str:
    sprite = [
        "......R.......",
        "......R.......",
        "....RRRRRR....",
        "...RRRRRRRR...",
        "...RWWWWWWWR..",
        "...RWDDDDDWR..",
        "...RWDCDCDWR..",
        "...RWDDDDDWR..",
        "....WWWWWWW...",
        "...RRRRRRRR...",
        "..RROOOOOORR..",
        "..RR.OOOO.RR..",
        "....WW..WW....",
        "...DDD..DDD...",
    ]
    pal = {
        "R": "#ef3340",
        "W": "#f8fafc" if dark else "#ffffff",
        "D": "#0f172a",
        "C": "#38bdf8",
        "O": "#22c55e" if dark else "#16a34a",
    }
    return draw_pixel_grid_sprite(sprite, x0, y0, px, pal)


def build_pixel_hero(theme: str) -> str:
    dark = theme == "dark"
    bg = "#090d14" if dark else "#f4f1ea"
    panel = "#101622" if dark else "#fffdf9"
    term_bg = "#0b0f17" if dark else "#18181b"
    border = "#283244" if dark else "#18181b"
    shadow = "#04060a" if dark else "#d6d1c4"
    grid_col = "#161f2e" if dark else "#e5e0d5"
    fg = "#f8fafc" if dark else "#18181b"
    muted = "#94a3b8" if dark else "#52525b"
    accent = "#ef3340"
    green = "#22c55e"
    cyan = "#38bdf8"
    amber = "#f59e0b"
    land = "#263349" if dark else "#d6d3cb"
    land_hi = "#3b4c68" if dark else "#b8b3a6"

    bg_dots = []
    for gx in range(20, 900, 24):
        for gy in range(20, 285, 24):
            bg_dots.append(f'<rect x="{gx}" y="{gy}" width="2" height="2" fill="{grid_col}"/>')

    stars = [
        (560, 64, accent), (642, 60, cyan), (796, 62, amber),
        (866, 74, green), (576, 134, fg), (858, 126, accent),
    ]
    star_svg = []
    for sx, sy, col in stars:
        star_svg.append(f'<rect x="{sx}" y="{sy}" width="4" height="4" fill="{col}" opacity="0.85"/>')
        star_svg.append(f'<rect x="{sx - 4}" y="{sy}" width="4" height="4" fill="{col}" opacity="0.3"/>')
        star_svg.append(f'<rect x="{sx + 4}" y="{sy}" width="4" height="4" fill="{col}" opacity="0.3"/>')
        star_svg.append(f'<rect x="{sx}" y="{sy - 4}" width="4" height="4" fill="{col}" opacity="0.3"/>')
        star_svg.append(f'<rect x="{sx}" y="{sy + 4}" width="4" height="4" fill="{col}" opacity="0.3"/>')

    pill1 = pixel_box(28, 22, 122, 24, panel, border, shadow, step=2)
    pill2 = pixel_box(160, 22, 198, 24, panel, border, shadow, step=2)
    title_pixels = draw_pixel_text("KWKUH", 28, 62, 6, fg, accent if dark else "#d4d0c5")
    term_box = pixel_box(28, 134, 476, 132, term_bg, border, shadow, step=4)
    map_frame = pixel_box(528, 22, 364, 244, panel, border, shadow, step=4)
    nusantara = build_nusantara_pixel_map(546, 84, 6, land, land_hi, accent, green)
    mascot = build_pixel_mascot(814, 182, 4, dark)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="296" viewBox="0 0 920 296" shape-rendering="crispEdges" role="img" aria-label="kwkuh (Kukuh) - kuh · OpenIndo &amp; indo.domains">
  <rect x="0" y="0" width="920" height="296" fill="{bg}"/>
  <rect x="2" y="2" width="916" height="292" fill="none" stroke="{border}" stroke-width="4"/>
  <rect x="8" y="8" width="904" height="280" fill="none" stroke="{grid_col}" stroke-width="2"/>

  <g opacity="0.75">
    {"".join(bg_dots)}
  </g>

  {pill1}
  <rect x="38" y="31" width="6" height="6" fill="{green}"/>
  <text x="52" y="38" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{fg}">JAKARTA, ID</text>

  {pill2}
  <rect x="170" y="31" width="6" height="6" fill="{accent}"/>
  <text x="184" y="38" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{fg}">OPEN SOURCE · INFRA</text>

  <g>
    {title_pixels}
  </g>
  <text x="228" y="84" font-family="{MONO}" font-size="14" font-weight="700" fill="{accent}">kwkuh (Kukuh) - kuh</text>
  <text x="228" y="104" font-family="{FONT}" font-size="13" font-weight="600" fill="{muted}">OpenIndo &amp; indo.domains</text>

  {term_box}
  <rect x="32" y="138" width="468" height="24" fill="#18202c"/>
  <rect x="42" y="146" width="8" height="8" fill="{accent}"/>
  <rect x="56" y="146" width="8" height="8" fill="{amber}"/>
  <rect x="70" y="146" width="8" height="8" fill="{green}"/>
  <text x="92" y="154" font-family="{MONO}" font-size="10.5" font-weight="600" fill="#94a3b8">openindo-cli: whois kwkuh</text>

  <text x="44" y="182" font-family="{MONO}" font-size="12" fill="{green}">$</text>
  <text x="58" y="182" font-family="{MONO}" font-size="12" font-weight="600" fill="#f8fafc">npx github:openindo/openindo.com whois kwkuh</text>

  <text x="44" y="204" font-family="{MONO}" font-size="11.5" fill="#64748b">oss      :</text>
  <text x="122" y="204" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{accent}">openindo/openindo.com</text>
  <text x="292" y="204" font-family="{MONO}" font-size="11" fill="#22c55e">[MIT LICENSE]</text>

  <text x="44" y="224" font-family="{MONO}" font-size="11.5" fill="#64748b">building :</text>
  <text x="122" y="224" font-family="{MONO}" font-size="11.5" fill="#e2e8f0">indo.domains (50,000+ domains · 10,000+ users)</text>

  <text x="44" y="244" font-family="{MONO}" font-size="11.5" fill="#64748b">registry :</text>
  <text x="122" y="244" font-family="{MONO}" font-size="11.5" fill="{cyan}">.indo.dev · Anycast DNS · RDAP · CLI · MCP</text>
  <rect x="436" y="234" width="7" height="12" fill="{green}"/>

  {map_frame}
  <rect x="532" y="26" width="356" height="24" fill="{grid_col}"/>
  <rect x="542" y="34" width="6" height="6" fill="{accent}"/>
  <text x="556" y="42" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{fg}">NUSANTARA REGISTRY MAP</text>
  <text x="878" y="42" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="700" fill="{green}">LIVE</text>

  <g>
    {"".join(star_svg)}
  </g>
  <g>
    {nusantara}
  </g>

  <rect x="804" y="238" width="76" height="8" fill="{grid_col}"/>
  <rect x="808" y="246" width="68" height="4" fill="{border}"/>
  <g>
    {mascot}
  </g>

  <text x="544" y="246" font-family="{MONO}" font-size="10" fill="{muted}">ID-CORE · ANYCAST EDGE</text>
  <text x="544" y="258" font-family="{MONO}" font-size="10" font-weight="700" fill="{accent}">kwkuh.indo.dev</text>
</svg>
'''


def build_building_card(
    theme: str,
    title: str,
    tag: str,
    accent: str,
    logo_file: str,
    logo_bg: str,
    line1: str,
    line2: str,
    stat1: str,
    stat2: str,
) -> str:
    dark = theme == "dark"
    bg = "#090d14" if dark else "#f4f1ea"
    panel = "#101622" if dark else "#fffdf9"
    border = "#283244" if dark else "#18181b"
    shadow = "#04060a" if dark else "#d6d1c4"
    chip_bg = "#161f2e" if dark else "#ece7dc"
    fg = "#f8fafc" if dark else "#18181b"
    muted = "#94a3b8" if dark else "#52525b"
    logo_uri = load_logo_data_uri(logo_file)

    card = pixel_box(4, 4, 440, 146, panel, border, shadow, step=4)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="452" height="158" viewBox="0 0 452 158" role="img" aria-label="{html.escape(title)}">
  <rect x="0" y="0" width="452" height="158" fill="{bg}"/>
  <g shape-rendering="crispEdges">
    {card}
    <rect x="8" y="6" width="432" height="4" fill="{accent}"/>
    <rect x="20" y="22" width="48" height="48" fill="{logo_bg}" stroke="{border}" stroke-width="2"/>
  </g>
  <!-- Official Colored Logo -->
  <image href="{logo_uri}" x="26" y="28" width="36" height="36" preserveAspectRatio="xMidYMid meet"/>

  <!-- Title & Tag -->
  <text x="80" y="42" font-family="{FONT}" font-size="18" font-weight="700" fill="{fg}">{html.escape(title)}</text>
  <rect x="80" y="50" width="154" height="18" fill="{chip_bg}" shape-rendering="crispEdges"/>
  <text x="88" y="62.5" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{accent}">{html.escape(tag)}</text>

  <!-- Description -->
  <text x="20" y="92" font-family="{FONT}" font-size="12.5" fill="{muted}">{html.escape(line1)}</text>
  <text x="20" y="109" font-family="{FONT}" font-size="12.5" fill="{muted}">{html.escape(line2)}</text>

  <!-- Pixel Stat Chips -->
  <g shape-rendering="crispEdges">
    <rect x="20" y="121" width="184" height="20" fill="{chip_bg}" stroke="{border}" stroke-width="1"/>
    <rect x="212" y="121" width="218" height="20" fill="{chip_bg}" stroke="{border}" stroke-width="1"/>
  </g>
  <text x="30" y="135" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{fg}">{html.escape(stat1)}</text>
  <text x="222" y="135" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{accent}">{html.escape(stat2)}</text>
</svg>
'''


def build_pixel_arch(theme: str) -> str:
    dark = theme == "dark"
    bg = "#090d14" if dark else "#f4f1ea"
    panel = "#101622" if dark else "#fffdf9"
    border = "#283244" if dark else "#18181b"
    shadow = "#04060a" if dark else "#d6d1c4"
    grid_col = "#161f2e" if dark else "#e5e0d5"
    chip_bg = "#161f2e" if dark else "#ece7dc"
    fg = "#f8fafc" if dark else "#18181b"
    muted = "#94a3b8" if dark else "#52525b"
    trace = "#334155" if dark else "#a8a29e"

    icon_globe = [
        "..BBBB..", ".BWWWWB.", "BWBBWWWB", "BWWWWBWB",
        "BWBWWWWB", "BWWWBBWB", ".BWWWWB.", "..BBBB..",
    ]
    icon_term = [
        "BBBBBBBB", "B......B", "B.G....B", "B..G...B",
        "B.G.CC.B", "B......B", "B......B", "BBBBBBBB",
    ]
    icon_books = [
        ".BBBBBB.", ".BWWWWB.", ".BGGGGB.", ".BWWWWB.",
        ".BGGGGB.", ".BWWWWB.", ".BBBBBB.", "........",
    ]
    icon_wall = [
        "...AA...", "..AAAA..", ".AAWWAA.", ".AAWWAA.",
        "..AAAA..", "...AA...", "..BBBB..", ".BBBBBB.",
    ]

    modules = [
        {
            "x": 24, "y": 54, "color": "#ef3340", "icon": icon_globe,
            "pal": {"B": "#ef3340", "W": "#fca5a5" if dark else "#fee2e2"},
            "title": ".INDO.DEV REGISTRY",
            "line1": "Free 5+ chars (GitHub Star)",
            "line2": "Anycast DNS · 9 Presets · Custom NS",
            "line3": "Public RDAP / WHOIS · Pixel Park",
        },
        {
            "x": 516, "y": 54, "color": "#38bdf8", "icon": icon_term,
            "pal": {"B": "#38bdf8", "G": "#22c55e", "C": "#f8fafc" if dark else "#0f172a"},
            "title": "ZERO-DEP CLI &amp; MCP",
            "line1": "npx github:openindo/openindo.com",
            "line2": "Claude · Codex · Cursor · Antigravity",
            "line3": "llms.txt · skills.md · OpenAPI 3.1",
        },
        {
            "x": 24, "y": 200, "color": "#22c55e", "icon": icon_books,
            "pal": {"B": "#22c55e", "W": "#f8fafc" if dark else "#ffffff", "G": "#15803d"},
            "title": "OPEN DIRECTORIES",
            "line1": "259+ Free-Tier Services (/free)",
            "line2": "64+ Indonesian OSS Repos",
            "line3": "Git-Verified · Freshness CI Auditor",
        },
        {
            "x": 516, "y": 200, "color": "#f59e0b", "icon": icon_wall,
            "pal": {"A": "#f59e0b", "W": "#fef3c7", "B": "#64748b"},
            "title": "NUSANTARA COMMUNITY",
            "line1": "88+ Cities Developer Wall (/wall)",
            "line2": "Realtime .indo.dev Explore",
            "line3": "Auto-Synced DOMAINS.md Bot",
        },
    ]

    mod_svg = []
    for m in modules:
        x, y = m["x"], m["y"]
        mod_svg.append(pixel_box(x, y, 380, 122, panel, border, shadow, step=4))
        mod_svg.append(f'<rect x="{x + 4}" y="{y + 2}" width="372" height="4" fill="{m["color"]}"/>')
        mod_svg.append(f'<rect x="{x + 16}" y="{y + 18}" width="36" height="36" fill="{chip_bg}" stroke="{border}" stroke-width="2"/>')
        mod_svg.append(draw_pixel_grid_sprite(m["icon"], x + 22, y + 24, 3, m["pal"]))
        mod_svg.append(f'<text x="{x + 64}" y="{y + 34}" font-family="{MONO}" font-size="13" font-weight="700" fill="{fg}">{m["title"]}</text>')
        mod_svg.append(f'<text x="{x + 64}" y="{y + 50}" font-family="{MONO}" font-size="10.5" fill="{m["color"]}">● ACTIVE MODULE</text>')
        mod_svg.append(f'<rect x="{x + 16}" y="{y + 64}" width="348" height="16" fill="{chip_bg}"/>')
        mod_svg.append(f'<text x="{x + 24}" y="{y + 76}" font-family="{MONO}" font-size="10.5" fill="{fg}">&gt; {m["line1"]}</text>')
        mod_svg.append(f'<text x="{x + 24}" y="{y + 96}" font-family="{MONO}" font-size="10.5" fill="{muted}">· {m["line2"]}</text>')
        mod_svg.append(f'<text x="{x + 24}" y="{y + 112}" font-family="{MONO}" font-size="10.5" fill="{muted}">· {m["line3"]}</text>')

    hub = pixel_box(420, 146, 80, 76, "#ef3340", border, shadow, step=4)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="346" viewBox="0 0 920 346" shape-rendering="crispEdges" role="img" aria-label="OpenIndo Open-Source Pixel Blueprint">
  <rect x="0" y="0" width="920" height="346" fill="{bg}"/>
  <rect x="2" y="2" width="916" height="342" fill="none" stroke="{border}" stroke-width="4"/>

  <rect x="4" y="4" width="912" height="32" fill="{grid_col}"/>
  <rect x="18" y="16" width="8" height="8" fill="#ef3340"/>
  <rect x="32" y="16" width="8" height="8" fill="#f59e0b"/>
  <rect x="46" y="16" width="8" height="8" fill="#22c55e"/>
  <text x="68" y="24" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{fg}">OPENINDO/OPENINDO.COM // PIXEL ARCHITECTURE BLUEPRINT</text>
  <text x="900" y="24" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="700" fill="#ef3340">[ MIT · ZERO-DEP ]</text>

  <g stroke="{trace}" stroke-width="4" fill="none">
    <path d="M 404 114 L 444 114 L 444 146"/>
    <path d="M 516 114 L 476 114 L 476 146"/>
    <path d="M 404 260 L 444 260 L 444 222"/>
    <path d="M 516 260 L 476 260 L 476 222"/>
  </g>
  <rect x="441" y="111" width="6" height="6" fill="#ef3340"/>
  <rect x="473" y="111" width="6" height="6" fill="#38bdf8"/>
  <rect x="441" y="257" width="6" height="6" fill="#22c55e"/>
  <rect x="473" y="257" width="6" height="6" fill="#f59e0b"/>

  {"".join(mod_svg)}

  {hub}
  <text x="460" y="176" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="800" fill="#ffffff">OPEN</text>
  <text x="460" y="192" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="800" fill="#ffffff">INDO</text>
  <text x="460" y="208" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="#fee2e2">CORE v2</text>
</svg>
'''


def main():
    for theme in ("dark", "light"):
        with open(os.path.join(OUT, f"oss-hero-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_pixel_hero(theme))
        with open(os.path.join(OUT, f"oss-openindo-arch-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_pixel_arch(theme))
        with open(os.path.join(OUT, f"oss-card-openindo-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_building_card(
                theme=theme,
                title="OpenIndo",
                tag="OPEN SOURCE · MIT",
                accent="#ef3340",
                logo_file="openindo-favicon.svg",
                logo_bg="#ffffff",
                line1="Open-source Indonesian developer registry (.indo.dev),",
                line2="zero-dep CLI, MCP, 259+ free tiers & 88+ cities wall.",
                stat1="852+ .indo.dev",
                stat2="openindo/openindo.com",
            ))
        with open(os.path.join(OUT, f"oss-card-indodomains-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(build_building_card(
                theme=theme,
                title="indo.domains",
                tag="DOMAIN INFRA · API/MCP",
                accent="#2563eb" if theme == "light" else "#38bdf8",
                logo_file="indo-domains.png",
                logo_bg="#ffffff",
                line1="Indonesian domain platform & founding registrar",
                line2="built for developers, automation, and AI agents.",
                stat1="50,000+ domains",
                stat2="10,000+ users",
            ))
    print("Generated 8 dual-theme pixel SVGs with official logos.")


if __name__ == "__main__":
    main()
