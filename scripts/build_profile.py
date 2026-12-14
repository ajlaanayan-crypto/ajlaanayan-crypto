"""Build unified dual-theme (light & dark) animated profile SVGs from live GitHub data."""

from __future__ import annotations

import collections
import datetime
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

from components import render_profile_monolith

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST_DIR = os.path.join(REPO_ROOT, "assets", "dist")
DATA_PATH = os.path.join(REPO_ROOT, "assets", "data", "stats.json")

USERNAME = os.environ.get("GITHUB_USERNAME", "ajlaanayan-crypto")

FEATURED_REPOS = [
    {
        "repo": "sih26-isro-satquery-fullstack",
        "title": "ISRO SatQuery AI (SIH '26)",
        "domain": "SATELLITE AI",
        "stack": "Next.js · Mapbox GIS · Python",
        "icons": ["typescript", "nextdotjs", "mapbox", "python"],
        "fallback_desc": "Dual-panel Mapbox GIS & vision-language workflow for Optical + SAR change detection.",
    },
    {
        "repo": "forge2-multi-agent-kanban",
        "title": "Forge 2 — Multi-Agent Kanban",
        "domain": "MULTI-AGENT",
        "stack": "Laravel · React · Vite",
        "icons": ["php", "laravel", "react", "vite"],
        "fallback_desc": "Autonomous Kanban platform orchestrated by Hermes & OpenClaw agents in Laravel + React.",
    },
    {
        "repo": "krishi-ai",
        "title": "Krishi AI",
        "domain": "AGRI-AI",
        "stack": "FastAPI · Python · Vite",
        "icons": ["vuedotjs", "fastapi", "python", "vite"],
        "fallback_desc": "Crop disease diagnostics, soil telemetry, and yield insights built with Vue & FastAPI.",
    },
    {
        "repo": "retailx-pos",
        "title": "RetailX POS",
        "domain": "FINTECH POS",
        "stack": "Next.js · React · Tailwind",
        "icons": ["nextdotjs", "typescript", "react", "tailwindcss"],
        "fallback_desc": "Next.js retail point-of-sale system with barcode inventory and instant invoicing.",
    },
    {
        "repo": "nexus-multiplayer",
        "title": "Nexus Multiplayer",
        "domain": "REAL-TIME",
        "stack": "Next.js · Socket.IO · Firebase",
        "icons": ["typescript", "nextdotjs", "firebase", "nodedotjs"],
        "fallback_desc": "Real-time multiplayer chess & 3D gaming lobby powered by Socket.IO and Firebase.",
    },
    {
        "repo": "shieldbrowser-website",
        "title": "ShieldBrowser Portal",
        "domain": "MACOS PRIVACY",
        "stack": "CSS · Vanilla JS · Privacy",
        "icons": ["apple", "html5", "css", "javascript"],
        "fallback_desc": "Product portal for ShieldBrowser — macOS browser engineered for screen-share privacy.",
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
    """Fetch live telemetry from GitHub REST + GraphQL API and merge safely with cache."""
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

    fmeta = stats.get("featured_meta", {})
    featured = []
    for spec in FEATURED_REPOS:
        meta = fmeta.get(spec["repo"], {})
        featured.append({
            **spec,
            "stars": meta.get("stars", 0),
            "language": meta.get("language", "TypeScript"),
            "description": spec["fallback_desc"],
        })

    for theme in ("light", "dark"):
        svg = render_profile_monolith(stats, featured, theme=theme)
        write_svg(theme, "profile.svg", svg)


if __name__ == "__main__":
    main()
