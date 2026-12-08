#!/usr/bin/env python3
"""Research CLI — cited evidence for a game concept before anything is built.

Examples
--------
    python3 scripts/research.py trends --limit 30 --out research/trends.md
    python3 scripts/research.py github --query "roblox mining game" --limit 10
    python3 scripts/research.py brief --initiative initiatives/hidden-gems.md \\
        --out research/hidden-gems.md
    python3 scripts/research.py shorts --query "ai video tools" --limit 30 \\
        --out research/shorts.md
    python3 scripts/research.py brief --initiative initiatives/ai-slop.md \\
        --department ai-videos --out research/ai-slop.md

Sources: Roblox Discover (no key), GitHub (works unauthenticated, `GITHUB_TOKEN` raises the
rate limit), YouTube through the optional open-source yt-dlp metadata search (no key) with the
MIT-licensed daily GitHub trending snapshot as fallback — that snapshot is trending-only, not
a general query index, so yt-dlp is needed for arbitrary no-key query search — and optional article search
through `LEAD_SEARCH_CMD`. A `YOUTUBE_API_KEY` is optional and only switches YouTube to the live
Data API. Missing optional sources are recorded as skipped, never filled in. yt-dlp is an
unofficial public-metadata reader, not the official API; it never downloads video or audio.
TikTok and Reels have no public trend API without approved research access and are never
scraped.

Exit codes: 0 evidence written, 2 usage/config error, 3 every source failed.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import env, feature_research, research  # noqa: E402

EXIT_OK = 0
EXIT_CONFIG = 2
EXIT_NO_EVIDENCE = 3


def youtube_key() -> str | None:
    return os.environ.get("YOUTUBE_API_KEY", "").strip() or None


def client_for(args: argparse.Namespace) -> research.Client:
    return research.Client(
        cache_dir=args.cache_dir or research.CACHE_DIR,
        ttl=args.ttl,
        refresh=args.refresh,
        use_cache=not args.no_cache,
    )


def emit(markdown: str, out: str | None, summary: str) -> int:
    if out:
        target = Path(out).expanduser()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(markdown, encoding="utf-8")
        print(f"{summary}")
        print(f"written: {target}")
    else:
        print(markdown, end="" if markdown.endswith("\n") else "\n")
        print(f"\n{summary}", file=sys.stderr)
    return EXIT_OK


def cmd_trends(args: argparse.Namespace) -> int:
    client = client_for(args)
    try:
        games = research.roblox_trends(client, limit=args.limit, genre=args.genre)
    except research.ResearchError as exc:
        print(f"roblox trends failed: {exc}", file=sys.stderr)
        return EXIT_NO_EVIDENCE

    sections = [
        "# Roblox trends",
        "",
        f"Source: Roblox Discover `top-trending` (snapshot). Limit {args.limit}"
        + (f", genre filter `{args.genre}`" if args.genre else "")
        + ".",
        "",
        research.render_games(games) if games else "_No games matched._",
        "",
    ]

    videos: list[research.Video] = []
    if not args.no_youtube:
        try:
            videos = research.youtube_videos(
                client,
                "roblox trending games",
                key=youtube_key(),
                limit=10,
            )
        except research.ResearchError as exc:
            sections += [f"_YouTube skipped: {exc}_", ""]
    if videos:
        route = (
            "YouTube Data API (last 90 days)"
            if youtube_key()
            else "yt-dlp search or GitHub trending snapshot; no recency guarantee"
        )
        sections += [
            "## Most-viewed videos in this fetch",
            "",
            f"_YouTube route: {route}. The GitHub snapshot is trending-only, not a query index._",
            "",
            research.render_videos(videos),
            "",
        ]

    sections += [
        "## What this does not prove",
        "",
        research.NOT_PROVEN,
        "",
    ]
    summary = f"{len(games)} games" + (f", {len(videos)} videos" if videos else "")
    return emit("\n".join(sections), args.out, summary)


def cmd_github(args: argparse.Namespace) -> int:
    client = client_for(args)
    try:
        repos = research.github_repos(
            client,
            list(args.query),
            limit=args.limit,
            token=os.environ.get("GITHUB_TOKEN"),
        )
    except research.ResearchError as exc:
        print(f"github search failed: {exc}", file=sys.stderr)
        return EXIT_NO_EVIDENCE

    markdown = "\n".join(
        [
            "# GitHub search",
            "",
            "Queries: " + ", ".join(f"`{query}`" for query in args.query),
            "",
            research.render_repos(repos) if repos else "_No repositories matched._",
            "",
        ]
    )
    return emit(markdown, args.out, f"{len(repos)} repositories")


def cmd_shorts(args: argparse.Namespace) -> int:
    key = youtube_key()
    client = client_for(args)
    queries = [query for query in args.query if query.strip()]
    try:
        videos = research.shorts_videos(
            client, queries, key=key, limit=args.limit, region=args.region
        )
    except research.ResearchError as exc:
        print(f"shorts failed: {exc}", file=sys.stderr)
        return EXIT_NO_EVIDENCE
    if not videos:
        print("no short videos returned; not writing an empty brief", file=sys.stderr)
        return EXIT_NO_EVIDENCE

    patterns = research.title_patterns([video.title for video in videos])
    source = (
        "Source: YouTube Data API `videoDuration=short`, most-viewed, last "
        f"{research.SHORTS_LOOKBACK_DAYS} days, region `{args.region}`. Limit {args.limit}."
        if key
        else "Source: optional yt-dlp public search (no API key; "
        f"{research.YTDLP_REPO_URL}), falling back to the MIT-licensed GitHub daily "
        f"YouTube trending snapshot ({research.GITHUB_YOUTUBE_URL}), region hint `{args.region}`. "
        "No API key is needed; yt-dlp reads public metadata only and never downloads a video. "
        "The public search has no region filter and the fallback is a 7-day trending snapshot "
        "that is not a general query index; no recency guarantee is claimed."
    )
    sections = [
        "# Short-form video trends",
        "",
        source,
        "Queries: " + ", ".join(f"`{query}`" for query in queries),
        "",
        research.render_shorts(videos),
        "",
        "## What repeats in these titles",
        "",
        research.render_title_patterns(patterns),
        "",
        "## What this does not prove",
        "",
        research.SHORTS_NOT_PROVEN,
        "",
        f"TikTok/Reels are not scraped; see {research.TIKTOK_RESEARCH_DOCS}.",
        "",
    ]
    plural = "y" if len(queries) == 1 else "ies"
    return emit("\n".join(sections), args.out, f"{len(videos)} shorts across {len(queries)} quer{plural}")


def cmd_features(args: argparse.Namespace) -> int:
    key = None if args.no_youtube else youtube_key()
    try:
        markdown, stats = feature_research.build_report(
            args.config,
            client=client_for(args),
            limit=args.limit,
            youtube_key=key,
            github_token=os.environ.get("GITHUB_TOKEN"),
        )
    except research.ResearchError as exc:
        print(f"feature research failed: {exc}", file=sys.stderr)
        return EXIT_CONFIG

    out = args.out or str(
        research.RESEARCH_DIR / "features" / f"{Path(args.config).stem}.md"
    )
    summary = (
        f"{stats['features']} features: {stats['games']} games, {stats['repos']} repos, "
        f"{stats['videos']} videos ({stats['skipped']} skipped, {stats['failed']} failed)"
    )
    target = Path(out).expanduser()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(markdown, encoding="utf-8")
    print(summary)
    print(f"written: {target}")
    return EXIT_OK if stats["evidence_rows"] else EXIT_NO_EVIDENCE


def cmd_brief(args: argparse.Namespace) -> int:
    client = client_for(args)
    initiative = Path(args.initiative).expanduser()
    api_key = None if args.no_youtube else youtube_key()
    search_cmd = None if args.no_web else os.environ.get("LEAD_SEARCH_CMD")
    department = args.department
    if not department and args.kind:
        department = "ai-videos" if args.kind == "video" else "roblox"
    try:
        markdown, stats = research.build_brief(
            initiative,
            client=client,
            limit=args.limit,
            youtube_key=api_key,
            github_token=os.environ.get("GITHUB_TOKEN"),
            search_cmd=search_cmd,
            department=department,
            region=args.region,
            shorts_limit=args.shorts_limit,
        )
    except research.ResearchError as exc:
        print(f"research brief failed: {exc}", file=sys.stderr)
        return EXIT_NO_EVIDENCE

    out = args.out or str(research.RESEARCH_DIR / f"{initiative.stem}.md")
    summary = (
        f"{stats['games']} games, {stats['repos']} repos, {stats['tooling']} tooling, "
        f"{stats['videos']} videos, {stats['articles']} articles"
    )
    if stats.get("shorts"):
        summary += f", {stats['shorts']} shorts"
    if stats["skipped"]:
        summary += f" ({len(stats['skipped'])} source(s) skipped)"
    return emit(markdown, out, summary)


def add_cache_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--out", help="write Markdown here instead of stdout")
    parser.add_argument("--refresh", action="store_true", help="ignore cached responses")
    parser.add_argument("--no-cache", action="store_true", help="do not read or write the cache")
    parser.add_argument("--cache-dir", help="override the response cache directory")
    parser.add_argument("--ttl", type=int, default=research.DEFAULT_TTL, help="cache TTL seconds")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="research", description="Collected, cited evidence for a game concept"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    trends = sub.add_parser("trends", help="Roblox's current trending games")
    trends.add_argument("--limit", type=int, default=30)
    trends.add_argument("--genre", help="case-insensitive genre filter, e.g. mining")
    trends.add_argument("--no-youtube", action="store_true", help="skip the video table")
    add_cache_flags(trends)
    trends.set_defaults(func=cmd_trends)

    github = sub.add_parser("github", help="search GitHub repositories")
    github.add_argument("--query", action="append", required=True, help="repeatable")
    github.add_argument("--limit", type=int, default=10)
    add_cache_flags(github)
    github.set_defaults(func=cmd_github)

    features = sub.add_parser(
        "features", help="per-functionality evidence from Roblox, GitHub and YouTube"
    )
    features.add_argument("--config", required=True, help="feature research JSON")
    features.add_argument("--limit", type=int, default=5)
    features.add_argument("--no-youtube", action="store_true", help="record YouTube as skipped")
    add_cache_flags(features)
    features.set_defaults(func=cmd_features)

    brief = sub.add_parser("brief", help="full evidence brief for an initiative")
    brief.add_argument("--initiative", required=True)
    brief.add_argument("--limit", type=int, default=30)
    brief.add_argument("--no-youtube", action="store_true")
    brief.add_argument("--no-web", action="store_true", help="skip LEAD_SEARCH_CMD")
    brief.add_argument("--department", help="department, e.g. ai-videos (switches to short-form)")
    brief.add_argument("--kind", choices=("video", "game"), help="shorthand for --department")
    brief.add_argument("--region", default="US", help="Shorts region code")
    brief.add_argument("--shorts-limit", type=int, default=30)
    add_cache_flags(brief)
    brief.set_defaults(func=cmd_brief)

    shorts = sub.add_parser("shorts", help="trending YouTube Shorts with title-pattern counts")
    shorts.add_argument("--query", action="append", required=True, help="repeatable")
    shorts.add_argument("--limit", type=int, default=30)
    shorts.add_argument("--region", default="US")
    add_cache_flags(shorts)
    shorts.set_defaults(func=cmd_shorts)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.func(args))
    except research.ResearchError as exc:
        print(f"research: {exc}", file=sys.stderr)
        return EXIT_NO_EVIDENCE
    except OSError as exc:
        print(f"research: {exc}", file=sys.stderr)
        return EXIT_CONFIG


if __name__ == "__main__":
    env.load()
    raise SystemExit(main())
