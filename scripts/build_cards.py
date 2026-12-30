#!/usr/bin/env python3
"""Generate dual-theme (light + dark) hero banner and 2-column brand cards for kwkuh/kwkuh."""

import base64
import html
import os
import re

ROOT = "/Users/claude/repos/kwkuh"
LOGOS = os.path.join(ROOT, "assets", "logos")
OUT = os.path.join(ROOT, "assets", "cards")
os.makedirs(OUT, exist_ok=True)

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def load_logo_as_data_uri(filename: str) -> str:
    path = os.path.join(LOGOS, filename)
    raw = open(path, "rb").read()
    b64 = base64.b64encode(raw).decode("ascii")
    if filename.endswith(".svg"):
        return f"data:image/svg+xml;base64,{b64}"
    return f"data:image/png;base64,{b64}"


def build_hero(theme: str) -> str:
    dark = theme == "dark"
    bg = "#0d1117" if dark else "#ffffff"
    card_bg = "#12151c" if dark else "#fafafa"
    border = "#272c36" if dark else "#e4e4e7"
    title_fg = "#f8fafc" if dark else "#09090b"
    sub_fg = "#a1a1aa" if dark else "#52525b"
    pill_bg = "#1e222d" if dark else "#f4f4f5"
    pill_border = "#323846" if dark else "#e4e4e7"
    pill_fg = "#e4e4e7" if dark else "#27272a"
    glow_op = "0.22" if dark else "0.10"
    logo_uri = load_logo_as_data_uri("ai-co-id.svg")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="172" viewBox="0 0 860 172" role="img" aria-label="CTO at Ai.co.id">
  <defs>
    <radialGradient id="heroGlow" cx="10%" cy="15%" r="65%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="{glow_op}"/>
      <stop offset="55%" stop-color="#6366f1" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{card_bg}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="heroClip">
      <rect x="0.5" y="0.5" width="859" height="171" rx="18"/>
    </clipPath>
    <clipPath id="heroLogoClip">
      <rect x="32" y="42" width="84" height="84" rx="20"/>
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="859" height="171" rx="18" fill="{card_bg}" stroke="{border}"/>
  <rect x="0.5" y="0.5" width="859" height="171" rx="18" fill="url(#heroGlow)" clip-path="url(#heroClip)"/>

  <!-- Official Ai.co.id Brand Mark -->
  <rect x="31" y="41" width="86" height="86" rx="21" fill="none" stroke="{border}" stroke-width="1.5"/>
  <image href="{logo_uri}" x="32" y="42" width="84" height="84" clip-path="url(#heroLogoClip)"/>

  <!-- Role Badge -->
  <rect x="140" y="34" width="118" height="24" rx="12" fill="{pill_bg}" stroke="{pill_border}"/>
  <circle cx="154" cy="46" r="3.5" fill="#22c55e"/>
  <text x="164" y="50" font-family="{MONO}" font-size="11" font-weight="600" fill="{pill_fg}">JAKARTA, ID</text>

  <!-- Main Headline -->
  <text x="140" y="96" font-family="{FONT}" font-size="34" font-weight="800" letter-spacing="-0.8" fill="{title_fg}">CTO @ Ai.co.id</text>

  <!-- Subline -->
  <text x="140" y="124" font-family="{FONT}" font-size="15.5" font-weight="500" fill="{sub_fg}">Kukuh Laksana  ·  Building AI products, domain infrastructure, and open-source tools.</text>

  <!-- Right subtle domain tag -->
  <rect x="742" y="34" width="88" height="26" rx="13" fill="{pill_bg}" stroke="{pill_border}"/>
  <text x="786" y="51" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="600" fill="{pill_fg}">ai.co.id</text>
</svg>
'''


CARDS = [
    {
        "slug": "mosyen",
        "name": "Mosyen",
        "domain": "mosyen.com",
        "url": "https://mosyen.com",
        "logo": "mosyen.svg",
        "accent": "#9f2a3b",
        "accent_light": "#7B1E2B",
        "line1": "Turn one sentence into a narrated motion",
        "line2": "video with AI voiceover, captions &amp; mix.",
    },
    {
        "slug": "indo-domains",
        "name": "indo.domains",
        "domain": "indo.domains",
        "url": "https://indo.domains",
        "logo": "indo-domains.png",
        "accent": "#22c55e",
        "accent_light": "#15803d",
        "line1": "Indonesian domain registrar built for AI",
        "line2": "agents, with native MCP and API access.",
    },
    {
        "slug": "pabrikvideo",
        "name": "Pabrik Video",
        "domain": "pabrikvideo.com",
        "url": "https://pabrikvideo.com",
        "logo": "pabrikvideo.svg",
        "accent": "#3b82f6",
        "accent_light": "#1447e6",
        "line1": "AI video production platform for faceless",
        "line2": "short-form content and automated pipelines.",
    },
    {
        "slug": "pulaudomain",
        "name": "pulaudomain",
        "domain": "pulaudomain.com",
        "url": "https://pulaudomain.com",
        "logo": "pulaudomain.svg",
        "accent": "#14b8a6",
        "accent_light": "#0d9488",
        "line1": "Curated marketplace for Indonesian domains",
        "line2": "with instant checkout and safe transfer.",
    },
    {
        "slug": "kula",
        "name": "Kula",
        "domain": "kula.co.id",
        "url": "https://kula.co.id",
        "logo": "kula.svg",
        "accent": "#a1a1aa",
        "accent_light": "#27272a",
        "line1": "Home of the independent web and AI",
        "line2": "products we build and operate daily.",
    },
    {
        "slug": "computer-bot",
        "name": "computer.bot",
        "domain": "computer.bot",
        "url": "https://computer.bot",
        "logo": "computer-bot.png",
        "accent": "#38bdf8",
        "accent_light": "#0284c7",
        "line1": "Personal AI computer and autonomous",
        "line2": "agent workspace for everyday tasks.",
    },
    {
        "slug": "wafast",
        "name": "wafast",
        "domain": "wafa.st",
        "url": "https://wafa.st",
        "logo": "wafast.svg",
        "accent": "#22c55e",
        "accent_light": "#16a34a",
        "line1": "Multi-device WhatsApp gateway, shared team",
        "line2": "inbox, multi-LLM routing &amp; REST/MCP API.",
    },
    {
        "slug": "openindo",
        "name": "OpenIndo",
        "domain": "openindo.com",
        "url": "https://openindo.com",
        "logo": "openindo.svg",
        "accent": "#f43f5e",
        "accent_light": "#e11d2e",
        "line1": "Community directory of free tiers, credits,",
        "line2": "open tools, and developer map for Indonesia.",
    },
    {
        "slug": "open-domain",
        "name": "OpenDomain",
        "domain": "open-domain.com",
        "url": "https://open-domain.com",
        "logo": "open-domain.svg",
        "accent": "#a78bfa",
        "accent_light": "#5b21b6",
        "line1": "Single-binary domain, RDAP, WHOIS, DNS,",
        "line2": "dev-dns, and native MCP toolkit.",
    },
    {
        "slug": "a-i-sh",
        "name": "a-i.sh",
        "domain": "a-i.sh",
        "url": "https://a-i.sh",
        "logo": "a-i-sh.svg",
        "accent": "#2dd4bf",
        "accent_light": "#0f766e",
        "line1": "Twin AI subdomain registry with instant",
        "line2": "Cloudflare DNS provisioning and MCP.",
    },
    {
        "slug": "chathermes",
        "name": "ChatHermes",
        "domain": "chathermes.com",
        "url": "https://chathermes.com",
        "logo": "chathermes.png",
        "accent": "#e4e4e7",
        "accent_light": "#18181b",
        "line1": "Open-source, self-hosted, multi-tenant AI",
        "line2": "agent SaaS platform on hermes-agent.",
    },
    {
        "slug": "claudecodemotion",
        "name": "Claude Code Motion",
        "domain": "claudecodemotion.com",
        "url": "https://claudecodemotion.com",
        "logo": "claudecodemotion.png",
        "accent": "#e07a5f",
        "accent_light": "#c2563a",
        "line1": "Code-driven motion graphics and short-film",
        "line2": "toolkit built for AI coding agents.",
    },
]


def build_card(c: dict, theme: str) -> str:
    dark = theme == "dark"
    card_bg = "#12151c" if dark else "#ffffff"
    border = "#262b36" if dark else "#e4e4e7"
    title_fg = "#f8fafc" if dark else "#09090b"
    desc_fg = "#a1a1aa" if dark else "#52525b"
    accent = c["accent"] if dark else c["accent_light"]
    pill_bg = "#1c202a" if dark else "#f4f4f5"
    glow_op = "0.18" if dark else "0.09"
    logo_uri = load_logo_as_data_uri(c["logo"])
    logo_frame = "#262b36" if dark else "#e4e4e7"
    # Give chathermes & computer-bot a subtle light/dark backdrop so transparent edges pop
    logo_bg = "#ffffff" if c["slug"] in ("chathermes", "computer-bot") else "none"
    cid = c["slug"].replace("-", "")
    arrow_fg = "#52525b" if dark else "#a1a1aa"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="128" viewBox="0 0 420 128" role="img" aria-label="{html.escape(c['name'])}">
  <defs>
    <radialGradient id="g_{cid}" cx="12%" cy="20%" r="72%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{card_bg}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="c_{cid}">
      <rect x="0.5" y="0.5" width="419" height="127" rx="16"/>
    </clipPath>
    <clipPath id="l_{cid}">
      <rect x="18" y="32" width="64" height="64" rx="16"/>
    </clipPath>
  </defs>

  <rect x="0.5" y="0.5" width="419" height="127" rx="16" fill="{card_bg}" stroke="{border}"/>
  <rect x="0.5" y="0.5" width="419" height="127" rx="16" fill="url(#g_{cid})" clip-path="url(#c_{cid})"/>
  <rect x="0.5" y="26" width="3.5" height="76" rx="2" fill="{accent}"/>

  <!-- Large Official Brand Logo (64x64) -->
  <rect x="17.5" y="31.5" width="65" height="65" rx="16.5" fill="{logo_bg}" stroke="{logo_frame}"/>
  <image href="{logo_uri}" x="18" y="32" width="64" height="64" clip-path="url(#l_{cid})"/>

  <!-- Top-right subtle link arrow -->
  <path d="M394 24h8v8M402 24l-9 9" fill="none" stroke="{arrow_fg}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Brand Name -->
  <text x="98" y="42" font-family="{FONT}" font-size="18.5" font-weight="750" letter-spacing="-0.3" fill="{title_fg}">{html.escape(c['name'])}</text>

  <!-- Domain URL in Brand Accent -->
  <text x="98" y="60" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{accent}">{html.escape(c['domain'])}</text>

  <!-- Crisp 2-line Description -->
  <text x="98" y="83" font-family="{FONT}" font-size="12.6" fill="{desc_fg}">{c['line1']}</text>
  <text x="98" y="101" font-family="{FONT}" font-size="12.6" fill="{desc_fg}">{c['line2']}</text>
</svg>
'''


def main():
    for theme in ("dark", "light"):
        with open(os.path.join(OUT, f"hero-{theme}.svg"), "w") as f:
            f.write(build_hero(theme))
        for c in CARDS:
            with open(os.path.join(OUT, f"{c['slug']}-{theme}.svg"), "w") as f:
                f.write(build_card(c, theme))
    print(f"Generated 2 hero SVGs + {len(CARDS) * 2} brand card SVGs in {OUT}")


if __name__ == "__main__":
    main()
