"""Build dynamic, animated SVG profile components from live GitHub telemetry."""

from __future__ import annotations

import collections
import datetime
import json
import os
import subprocess
import urllib.error
import urllib.request

from components import (
    render_footer,
    render_hero_banner,
    render_nav_pill,
    render_project_card,
    render_stack_marquee,
    render_telemetry_dashboard,
    render_terminal_console,
)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG_HERO = os.path.join(REPO_ROOT, "assets", "bg", "hero-bg.jpg")
BG_PANEL = os.path.join(REPO_ROOT, "assets", "bg", "panel-bg.jpg")
BG_CARD = os.path.join(REPO_ROOT, "assets", "bg", "card-bg.jpg")
DIST_DIR = os.path.join(REPO_ROOT, "assets", "dist")
DATA_PATH = os.path.join(REPO_ROOT, "assets", "data", "stats.json")

USERNAME = os.environ.get("GITHUB_USERNAME", "ajlaanayan-crypto")

FEATURED_REPOS = [
    {
        "repo": "mohammad-ayan-portfolio",
        "title": "Mohammad Ayan Portfolio",
        "badge": "PORTFOLIO",
        "badge_color": "#22D3EE",
        "stack": "Liquid Glass • Vanilla JS",
        "fallback_desc": "Interactive Liquid Glass engineering portfolio showcasing distributed systems & AI architectures.",
    },
    {
        "repo": "3d-developer-portfolio",
        "title": "3D Developer Portfolio",
        "badge": "3D WEB",
        "badge_color": "#818CF8",
        "stack": "Next.js • Spline • GSAP",
        "fallback_desc": "Interactive 3D developer showcase powered by Next.js, Framer Motion, and GSAP animations.",
    },
    {
        "repo": "sih24-isro-satquery-fullstack",
        "title": "ISRO SatQuery AI (SIH '24)",
        "badge": "HACKATHON",
        "badge_color": "#10B981",
        "stack": "Next.js • Mapbox GIS • AI",
        "fallback_desc": "Agentic vision-language GIS workspace for synchronized Optical & SAR satellite change detection.",
    },
    {
        "repo": "forge2-multi-agent-kanban",
        "title": "Forge 2 — Multi-Agent Kanban",
        "badge": "MULTI-AGENT",
        "badge_color": "#F59E0B",
        "stack": "Laravel • React • Slack",
        "fallback_desc": "Trello-style Kanban platform built autonomously via Hermes & OpenClaw multi-agent orchestration.",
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
        # 1. Fetch owned/org repos (public + private if token permits)
        repos: list[dict] = []
        page = 1
        while True:
            try:
                batch = _gh_request(
                    f"https://api.github.com/user/repos?affiliation=owner,organization_member&per_page=100&page={page}",
                    token,
                )
            except urllib.error.HTTPError:
                # Fallback to public user repos if scoped GITHUB_TOKEN lacks /user/repos access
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

        # Preserve private counts if running with a repo-only GITHUB_TOKEN in Actions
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

        # 2. GraphQL contributions & 16-week velocity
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
        # Preserve restricted-inclusive count if Actions default GITHUB_TOKEN omits private contributions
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


def write_svg(filename: str, content: str) -> None:
    os.makedirs(DIST_DIR, exist_ok=True)
    path = os.path.join(DIST_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {os.path.relpath(path, REPO_ROOT)} ({len(content):,} bytes)")


def main() -> None:
    cached = {}
    if os.path.isfile(DATA_PATH):
        with open(DATA_PATH, encoding="utf-8") as f:
            cached = json.load(f)

    stats = fetch_stats(cached)
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)

    # 1. Hero banner
    write_svg("hero-banner.svg", render_hero_banner(stats, BG_HERO))

    # 2. Modular clickable navigation & CTA pills
    nav_specs = [
        ("nav-about.svg", "About", "#22D3EE", 104, 0.0),
        ("nav-console.svg", "Console", "#818CF8", 118, 0.3),
        ("nav-projects.svg", "Projects", "#10B981", 124, 0.6),
        ("nav-stack.svg", "Stack", "#F59E0B", 104, 0.9),
        ("nav-telemetry.svg", "Telemetry", "#38BDF8", 132, 1.2),
        ("nav-connect.svg", "Connect", "#EC4899", 118, 1.5),
        ("cta-email.svg", "Email Me", "#EF4444", 128, 0.0),
        ("cta-linkedin.svg", "LinkedIn", "#0EA5E9", 128, 0.4),
        ("cta-portfolio.svg", "Portfolio", "#22D3EE", 134, 0.8),
        ("cta-repos.svg", "All Repos", "#A855F7", 134, 1.2),
    ]
    for fname, label, color, width, delay in nav_specs:
        write_svg(fname, render_nav_pill(label, color, width, delay))

    # 3. Live developer terminal console
    write_svg("terminal-console.svg", render_terminal_console(stats, BG_PANEL))

    # 4. Dual-row infinite animated tech stack marquee
    write_svg("stack-marquee.svg", render_stack_marquee(BG_PANEL))

    # 5. Four clickable animated showcase project cards
    fmeta = stats.get("featured_meta", {})
    for idx, spec in enumerate(FEATURED_REPOS):
        meta = fmeta.get(spec["repo"], {})
        card_data = {
            **spec,
            "stars": meta.get("stars", 0),
            "language": meta.get("language", "TypeScript"),
            "description": meta.get("description", spec["fallback_desc"]),
        }
        write_svg(f"card-{spec['repo']}.svg", render_project_card(card_data, BG_CARD, delay_s=idx * 0.45))

    # 6. Dynamic telemetry dashboard
    write_svg("telemetry-dashboard.svg", render_telemetry_dashboard(stats, BG_PANEL))

    # 7. Minimal animated footer
    write_svg("footer-connect.svg", render_footer(stats, BG_PANEL))


if __name__ == "__main__":
    main()
