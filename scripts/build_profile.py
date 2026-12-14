"""Build dual-theme (light & dark) animated SVG profile components from live GitHub & game data."""

from __future__ import annotations

import collections
import datetime
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

from components import (
    render_abstract_constellation,
    render_cta_button,
    render_footer,
    render_game_banner,
    render_game_cell,
    render_game_reset,
    render_hero_banner,
    render_nav_tab,
    render_project_card,
    render_stack_marquee,
    render_telemetry_dashboard,
    render_terminal_console,
    render_trophies,
)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG_DIR = os.path.join(REPO_ROOT, "assets", "bg")
DIST_DIR = os.path.join(REPO_ROOT, "assets", "dist")
DATA_PATH = os.path.join(REPO_ROOT, "assets", "data", "stats.json")
GAME_STATE_PATH = os.path.join(REPO_ROOT, "assets", "data", "game_state.json")

USERNAME = os.environ.get("GITHUB_USERNAME", "ajlaanayan-crypto")

FEATURED_REPOS = [
    {
        "repo": "sih26-isro-satquery-fullstack",
        "title": "ISRO SatQuery AI (SIH '26)",
        "index_tag": "01 / SATELLITE AI",
        "stack": "Next.js · Mapbox GIS · Python",
        "icons": ["typescript", "nextdotjs", "mapbox", "python"],
        "fallback_desc": "Agentic vision-language GIS workspace for synchronized Optical & SAR satellite change detection.",
    },
    {
        "repo": "forge2-multi-agent-kanban",
        "title": "Forge 2 — Multi-Agent Kanban",
        "index_tag": "02 / MULTI-AGENT",
        "stack": "Laravel · React · Vite",
        "icons": ["php", "laravel", "react", "vite"],
        "fallback_desc": "Trello-style Kanban platform built autonomously via Hermes & OpenClaw multi-agent orchestration.",
    },
    {
        "repo": "krishi-ai",
        "title": "Krishi AI — Agri Intelligence",
        "index_tag": "03 / AGRI-AI",
        "stack": "FastAPI · Python · Vite",
        "icons": ["vuedotjs", "fastapi", "python", "vite"],
        "fallback_desc": "Agri-AI platform for crop disease detection, soil analytics, and yield forecasting.",
    },
    {
        "repo": "retailx-pos",
        "title": "RetailX POS",
        "index_tag": "04 / FINTECH POS",
        "stack": "Next.js · React · Tailwind",
        "icons": ["nextdotjs", "typescript", "react", "tailwindcss"],
        "fallback_desc": "Modern retail point of sale (POS), barcode inventory, and invoicing web application built with Next.js.",
    },
    {
        "repo": "nexus-multiplayer",
        "title": "Nexus Multiplayer",
        "index_tag": "05 / REAL-TIME",
        "stack": "Next.js · Socket.IO · Firebase",
        "icons": ["typescript", "nextdotjs", "firebase", "nodedotjs"],
        "fallback_desc": "Real-time multiplayer interactive 3D gaming lobby and synchronization engine.",
    },
    {
        "repo": "shieldbrowser-website",
        "title": "ShieldBrowser — Product Portal",
        "index_tag": "06 / MACOS WEB",
        "stack": "CSS · Vanilla JS · Privacy",
        "icons": ["apple", "html5", "css", "javascript"],
        "fallback_desc": "Official product web portal for ShieldBrowser — macOS hardware screen-share invisible privacy browser.",
    },
]


def _get_token() -> str | None:
    for var in ("PROFILE_STATS_TOKEN", "GH_TOKEN", "GITHUB_TOKEN"):
        if os.environ.get(var):
            return os.environ[var]
    try:
        return subprocess.check_output(
            ["gh", "auth", "token", "--user", USERNAME],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
    except Exception:
        return None


def _gh_request(url: str, token: str | None, payload: dict | None = None) -> dict | list:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-builder",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _compute_streak(weeks: list[dict]) -> int:
    best = 0
    curr = 0
    for wk in weeks:
        for day in wk.get("contributionDays", []):
            if day.get("contributionCount", 0) > 0:
                curr += 1
                best = max(best, curr)
            else:
                curr = 0
    return best


def fetch_stats(cached: dict) -> dict:
    """Fetch live telemetry from GitHub API and merge safely with cached stats."""
    token = _get_token()
    stats = dict(cached)
    stats["updated_date"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    if not token:
        return stats

    try:
        repos: list[dict] = []
        page = 1
        while True:
            try:
                batch = _gh_request(
                    f"https://api.github.com/user/repos?affiliation=owner,organization_member&per_page=100&page={page}",
                    token,
                )
            except urllib.error.HTTPError:
                batch = _gh_request(
                    f"https://api.github.com/users/{USERNAME}/repos?type=owner&per_page=100&page={page}",
                    token,
                )
            if not batch:
                break
            repos.extend(batch)
            if len(batch) < 100:
                break
            page += 1

        non_forks = [r for r in repos if not r.get("fork")]
        pub_count = sum(1 for r in non_forks if not r.get("private"))
        priv_count = sum(1 for r in non_forks if r.get("private"))

        if priv_count == 0 and cached.get("private_repos", 0) > 0:
            priv_count = cached["private_repos"]

        stats["public_repos"] = pub_count
        stats["private_repos"] = priv_count
        stats["total_repos"] = pub_count + priv_count

        if non_forks:
            latest = max(non_forks, key=lambda r: r.get("pushed_at") or "")
            stats["latest_repo"] = latest.get("name", stats.get("latest_repo", USERNAME))

        lang_counts = collections.Counter(r["language"] for r in non_forks if r.get("language"))
        if lang_counts and (priv_count == sum(1 for r in non_forks if r.get("private")) or not cached.get("languages")):
            stats["languages"] = [{"name": k, "count": v} for k, v in lang_counts.most_common(8)]

        repo_map = {r["name"]: r for r in repos}
        featured_meta = {}
        for item in FEATURED_REPOS:
            rname = item["repo"]
            meta = repo_map.get(rname)
            if not meta:
                try:
                    meta = _gh_request(f"https://api.github.com/repos/{USERNAME}/{rname}", token)
                except Exception:
                    meta = {}
            featured_meta[rname] = {
                "stars": meta.get("stargazers_count", 0),
                "language": meta.get("language") or "TypeScript",
                "description": item["fallback_desc"],
            }
        stats["featured_meta"] = featured_meta

        gql = """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              totalCommitContributions
              restrictedContributionsCount
              totalPullRequestContributions
              contributionCalendar {
                totalContributions
                weeks {
                  contributionDays {
                    contributionCount
                  }
                }
              }
            }
          }
        }
        """
        gql_res = _gh_request(
            "https://api.github.com/graphql",
            token,
            payload={"query": gql, "variables": {"login": USERNAME}},
        )
        cc = gql_res["data"]["user"]["contributionsCollection"]
        cal = cc["contributionCalendar"]
        weeks = cal.get("weeks", [])
        yearly = cal.get("totalContributions", 0)
        if cc.get("restrictedContributionsCount", 0) == 0 and cached.get("yearly_contributions", 0) > yearly:
            yearly = cached["yearly_contributions"]

        stats["yearly_contributions"] = yearly
        stats["total_prs"] = cc.get("totalPullRequestContributions", stats.get("total_prs", 4))
        stats["longest_streak"] = max(_compute_streak(weeks), stats.get("longest_streak", 0))
        weekly = [sum(d.get("contributionCount", 0) for d in w.get("contributionDays", [])) for w in weeks[-16:]]
        if any(weekly):
            stats["weekly_totals"] = weekly
    except Exception as exc:
        print(f"Warning: live GitHub fetch partial/skipped ({exc}); using cached telemetry.")

    return stats


def write_svg(theme: str, filename: str, content: str) -> None:
    out_dir = os.path.join(DIST_DIR, theme)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {os.path.relpath(path, REPO_ROOT)} ({len(content):,} bytes)")


def build_theme(theme: str, stats: dict, game_state: dict) -> None:
    """Render every modular SVG component for a single theme ('light' or 'dark')."""
    bg_hero = os.path.join(BG_DIR, f"hero-{theme}.jpg")
    bg_panel = os.path.join(BG_DIR, f"panel-{theme}.jpg")
    bg_card = os.path.join(BG_DIR, f"card-{theme}.jpg")
    bg_abs = os.path.join(BG_DIR, f"abstract-{theme}.jpg")
    bg_cell = os.path.join(BG_DIR, f"cell-{theme}.jpg")

    write_svg(theme, "hero-banner.svg", render_hero_banner(stats, bg_hero, theme=theme))

    nav_specs = [
        ("nav-about.svg", "About", 84, 0.0),
        ("nav-console.svg", "Console", 96, 0.3),
        ("nav-trophies.svg", "Honors", 90, 0.5),
        ("nav-arcade.svg", "Arcade", 90, 0.7),
        ("nav-projects.svg", "Work", 78, 0.9),
        ("nav-stack.svg", "Stack", 84, 1.1),
        ("nav-telemetry.svg", "Telemetry", 108, 1.3),
        ("nav-connect.svg", "Connect", 96, 1.5),
    ]
    for fname, label, width, delay in nav_specs:
        write_svg(theme, fname, render_nav_tab(label, theme=theme, width=width, delay_s=delay))

    cta_specs = [
        ("cta-email.svg", "Email Me", "gmail", 128, 0.0),
        ("cta-linkedin.svg", "LinkedIn", "linkedin", 128, 0.4),
        ("cta-portfolio.svg", "Portfolio", "vercel", 130, 0.8),
        ("cta-repos.svg", "All Repos", "github", 132, 1.2),
    ]
    for fname, label, icon_key, width, delay in cta_specs:
        write_svg(theme, fname, render_cta_button(label, icon_key, theme=theme, width=width, delay_s=delay))

    write_svg(theme, "terminal-console.svg", render_terminal_console(stats, bg_panel, theme=theme))
    write_svg(theme, "trophies.svg", render_trophies(stats, bg_abs, theme=theme))
    write_svg(theme, "abstract-constellation.svg", render_abstract_constellation(bg_abs, theme=theme))
    write_svg(theme, "stack-marquee.svg", render_stack_marquee(bg_panel, theme=theme))

    # Playable Tic-Tac-Toe Arena
    write_svg(theme, "game-banner.svg", render_game_banner(game_state, bg_abs, theme=theme))
    write_svg(theme, "game-reset.svg", render_game_reset(theme=theme))
    board = game_state.get("board", [""] * 9)
    win_line = set(game_state.get("win_line", []))
    for idx in range(9):
        write_svg(
            theme,
            f"game-cell-{idx}.svg",
            render_game_cell(idx, board[idx], idx in win_line, bg_cell, theme=theme),
        )

    fmeta = stats.get("featured_meta", {})
    for idx, spec in enumerate(FEATURED_REPOS):
        meta = fmeta.get(spec["repo"], {})
        card_data = {
            **spec,
            "stars": meta.get("stars", 0),
            "language": meta.get("language", "TypeScript"),
            "description": meta.get("description", spec["fallback_desc"]),
        }
        write_svg(
            theme,
            f"card-{spec['repo']}.svg",
            render_project_card(card_data, bg_card, theme=theme, delay_s=idx * 0.45),
        )

    write_svg(theme, "telemetry-dashboard.svg", render_telemetry_dashboard(stats, bg_panel, theme=theme))
    write_svg(theme, "footer-connect.svg", render_footer(stats, bg_panel, theme=theme))


def main() -> None:
    svg_only = "--svg-only" in sys.argv
    cached = {}
    if os.path.isfile(DATA_PATH):
        with open(DATA_PATH, encoding="utf-8") as f:
            cached = json.load(f)

    stats = cached if svg_only and cached else fetch_stats(cached)
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)

    if os.path.isfile(GAME_STATE_PATH):
        with open(GAME_STATE_PATH, encoding="utf-8") as f:
            game_state = json.load(f)
    else:
        game_state = {
            "board": [""] * 9,
            "status": "playing",
            "win_line": [],
            "scores": {"X": 0, "O": 0, "draws": 0},
            "last_player": "Open Board",
            "move_count": 0,
        }
        with open(GAME_STATE_PATH, "w", encoding="utf-8") as f:
            json.dump(game_state, f, indent=2)

    for theme in ("light", "dark"):
        build_theme(theme, stats, game_state)


if __name__ == "__main__":
    main()
