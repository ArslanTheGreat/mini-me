"""Per-feature, cited research for a game build.

The main research brief answers "what is the market doing?". This module answers the
narrower question the build loop actually needs: for *this* feature, what do comparable
Roblox experiences, open-source repositories and YouTube creators show?

Every row carries a URL. Design intent and acceptance checks come from the checked-in
configuration and are explicitly labelled as authored decisions, not as source claims.
A source that is missing or fails is reported as skipped; it is never filled in.

Configuration format (JSON)::

    {
      "title": "Hidden Gems — feature research",
      "features": [
        {
          "name": "Map and spawn",
          "design": "What this feature must achieve.",
          "checks": ["A player lands on the floor, not inside it."],
          "github": ["roblox mining game map"],
          "youtube": ["roblox mining game map design"],
          "roblox": ["mining simulator"]
        }
      ]
    }
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from . import research

MAX_PER_SOURCE = 8


class FeatureConfigError(research.ResearchError):
    """The checked-in feature configuration is missing or malformed."""


@dataclass(frozen=True)
class Feature:
    name: str
    design: str
    checks: tuple[str, ...]
    github: tuple[str, ...]
    youtube: tuple[str, ...]
    roblox: tuple[str, ...]


@dataclass
class FeatureEvidence:
    feature: Feature
    repos: list[research.Repo] = field(default_factory=list)
    videos: list[research.Video] = field(default_factory=list)
    games: list[research.Game] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    failed: list[str] = field(default_factory=list)

    @property
    def rows(self) -> int:
        return len(self.repos) + len(self.videos) + len(self.games)


def _strings(value: Any, *, field_name: str) -> tuple[str, ...]:
    if value is None:
        return ()
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise FeatureConfigError(f"{field_name} must be a list of strings")
    return tuple(item.strip() for item in value if item.strip())


def load_config(path: str | Path) -> tuple[str, list[Feature]]:
    """Read and validate a feature-research configuration."""
    source = Path(path)
    try:
        payload = json.loads(source.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise FeatureConfigError(f"feature config not found: {source}") from exc
    except json.JSONDecodeError as exc:
        raise FeatureConfigError(f"{source}: invalid JSON: {exc}") from exc
    if not isinstance(payload, dict):
        raise FeatureConfigError(f"{source}: top level must be an object")
    title = str(payload.get("title") or "Feature research").strip()
    rows = payload.get("features")
    if not isinstance(rows, list) or not rows:
        raise FeatureConfigError(f"{source}: features must be a non-empty list")

    features: list[Feature] = []
    seen: set[str] = set()
    for index, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            raise FeatureConfigError(f"{source}: feature {index} must be an object")
        name = str(row.get("name") or "").strip()
        if not name:
            raise FeatureConfigError(f"{source}: feature {index} has no name")
        if name.lower() in seen:
            raise FeatureConfigError(f"{source}: duplicate feature name {name!r}")
        seen.add(name.lower())
        github = _strings(row.get("github"), field_name=f"{name}.github")
        youtube = _strings(row.get("youtube"), field_name=f"{name}.youtube")
        roblox = _strings(row.get("roblox"), field_name=f"{name}.roblox")
        if not (github or youtube or roblox):
            raise FeatureConfigError(f"{source}: feature {name!r} has no research queries")
        checks = _strings(row.get("checks"), field_name=f"{name}.checks")
        features.append(
            Feature(
                name=name,
                design=str(row.get("design") or "").strip(),
                checks=checks,
                github=github,
                youtube=youtube,
                roblox=roblox,
            )
        )
    return title, features


def _dedupe(rows: list[Any], key: Any) -> list[Any]:
    seen: set[str] = set()
    output: list[Any] = []
    for row in rows:
        value = key(row)
        if value in seen:
            continue
        seen.add(value)
        output.append(row)
    return output


def collect(
    client: research.Client,
    feature: Feature,
    *,
    limit: int = MAX_PER_SOURCE,
    youtube_key: str | None = None,
    github_token: str | None = None,
    now: float | None = None,
) -> FeatureEvidence:
    """Collect all configured sources for one feature without hiding a source failure."""
    limit = max(1, min(MAX_PER_SOURCE, int(limit)))
    evidence = FeatureEvidence(feature=feature)

    if feature.github:
        try:
            evidence.repos = research.github_repos(
                client, list(feature.github), limit=limit, token=github_token
            )
        except research.ResearchError as exc:
            evidence.failed.append(f"GitHub: {exc}")
    else:
        evidence.skipped.append("GitHub: no query configured")

    if feature.roblox:
        games: list[research.Game] = []
        for query in feature.roblox:
            try:
                games.extend(research.roblox_search(client, query, limit=limit))
            except research.ResearchError as exc:
                evidence.failed.append(f"Roblox search `{query}`: {exc}")
        evidence.games = _dedupe(games, key=lambda game: game.url)[:limit]
    else:
        evidence.skipped.append("Roblox search: no query configured")

    if feature.youtube:
        if not youtube_key:
            evidence.skipped.append("YouTube: YOUTUBE_API_KEY is not set")
        else:
            videos: list[research.Video] = []
            for query in feature.youtube:
                try:
                    videos.extend(
                        research.youtube_videos(
                            client, query, key=youtube_key, limit=limit, now=now
                        )
                    )
                except research.ResearchError as exc:
                    evidence.failed.append(f"YouTube `{query}`: {exc}")
            evidence.videos = _dedupe(videos, key=lambda video: video.url)[:limit]
    else:
        evidence.skipped.append("YouTube: no query configured")

    if not evidence.repos and not evidence.games and not evidence.videos:
        evidence.skipped.append("No source returned a row for this feature")
    return evidence


def build_report(
    config_path: str | Path,
    *,
    client: research.Client,
    limit: int = MAX_PER_SOURCE,
    youtube_key: str | None = None,
    github_token: str | None = None,
    now: float | None = None,
) -> tuple[str, dict[str, Any]]:
    """Collect every feature and render one cited Markdown report."""
    title, features = load_config(config_path)
    stamp = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(now or time.time()))
    evidence = [
        collect(
            client,
            feature,
            limit=limit,
            youtube_key=youtube_key,
            github_token=github_token,
            now=now,
        )
        for feature in features
    ]

    repo_count = sum(len(row.repos) for row in evidence)
    video_count = sum(len(row.videos) for row in evidence)
    game_count = sum(len(row.games) for row in evidence)
    skipped = sum(len(row.skipped) for row in evidence)
    failed = sum(len(row.failed) for row in evidence)

    lines = [
        f"# {title}",
        "",
        f"Generated {stamp} from the checked-in feature configuration. Every source row",
        "carries the URL it came from. Design intent and acceptance checks are authored",
        "decisions for this build, not claims extracted from the sources.",
        "",
        "## Coverage",
        "",
        "| Feature | Roblox games | GitHub repos | YouTube videos | Skipped / failed |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for row in evidence:
        lines.append(
            f"| {_cell(row.feature.name)} | {len(row.games)} | {len(row.repos)} | "
            f"{len(row.videos)} | {len(row.skipped) + len(row.failed)} |"
        )
    lines += [
        "",
        f"Totals: **{game_count}** Roblox games, **{repo_count}** GitHub repositories, "
        f"**{video_count}** YouTube videos; **{skipped}** source(s) skipped, "
        f"**{failed}** source(s) failed.",
        "",
        "> A skipped or failed source is a gap in this research, not evidence of absence.",
        "",
    ]

    for index, row in enumerate(evidence, start=1):
        feature = row.feature
        lines += [
            f"## {index:02d} / {feature.name}",
            "",
            f"**Design intent (authored):** {feature.design or '_not stated in the config_'}",
            "",
        ]
        if feature.checks:
            lines += ["**Acceptance checks for the next build:**", ""]
            lines += [f"- [ ] {check}" for check in feature.checks]
            lines += [""]

        lines += ["**Roblox games with this feature**", ""]
        lines += [research.render_games(row.games) if row.games else "_No games returned._", ""]
        lines += ["**GitHub repositories to inspect**", ""]
        lines += [research.render_repos(row.repos) if row.repos else "_No repositories returned._", ""]
        lines += ["**YouTube videos to inspect**", ""]
        lines += [research.render_videos(row.videos) if row.videos else "_No videos returned._", ""]

        gaps = row.skipped + row.failed
        if gaps:
            lines += ["**Skipped / failed sources:**", ""]
            lines += [f"- {gap}" for gap in gaps]
            lines += [""]

    lines += [
        "## What this research does not prove",
        "",
        research.NOT_PROVEN,
        "- A comparable game is not a template: its code and assets are not licensed for reuse.",
        "- Feature rows describe what is visible in titles, descriptions and public metadata;",
        "  they are not a review of every mechanic or a claim that the feature is fun.",
        "",
    ]

    stats = {
        "features": len(features),
        "games": game_count,
        "repos": repo_count,
        "videos": video_count,
        "skipped": skipped,
        "failed": failed,
        "evidence_rows": game_count + repo_count + video_count,
    }
    return "\n".join(lines), stats


def _cell(value: str) -> str:
    return " ".join(str(value).split()).replace("|", "/")
