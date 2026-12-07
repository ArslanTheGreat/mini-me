"""Cited research sources for the Lead OS (plan §4.1: research before building).

Everything here is deterministic and offline-testable: each source takes an injectable
``fetch(url, headers) -> (status, bytes)``, responses are cached on disk, and every row that
reaches a brief carries the URL it came from. No model is called in this module; a source is
either evidence with a URL or it is recorded as skipped.

Sources
-------
* Roblox Discover API (no key): the sorts the Roblox home page shows, including the currently
  trending games. This is an undocumented endpoint, so parsing is defensive and the fixture in
  ``scripts/test/fixtures/research/`` is a real captured response.
* GitHub search (works unauthenticated at a low rate; ``GITHUB_TOKEN`` raises it): comparable
  open-source games and tooling.
* YouTube Data API (``YOUTUBE_API_KEY``): most-viewed recent videos for a query, and
  short-form video trends (``videoDuration=short``) with a deterministic title-pattern count
  for the video department.
* Optional ``LEAD_SEARCH_CMD``: any command template that prints
  ``[{"title", "url", "snippet"}]`` JSON, for article search through a search-capable CLI.

Short-form platforms
--------------------
YouTube Shorts is the only short-form source here, because it is the only one with an official
API that answers "what is being watched" without an approved research account.

* TikTok: the Research API (``POST https://open.tiktokapis.com/v2/research/video/query/``)
  exists but is limited to approved vetted-researcher projects that hold a client key and
  secret. There is no public trends endpoint, so ``tiktok_research`` is a documented hook that
  raises :class:`Skipped` and never invents rows.
* Instagram Reels and Facebook Reels: the Graph API only reads accounts you manage. No public
  trends endpoint exists, so nothing is collected for them.

Nothing in this module scrapes those platforms.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[2]
RESEARCH_DIR = ROOT / "research"
CACHE_DIR = RESEARCH_DIR / "cache"
USER_AGENT = "lead-agent-system-research/0.1 (local operator tool)"
DEFAULT_TTL = 24 * 60 * 60
ROBLOX_SORTS_URL = "https://apis.roblox.com/explore-api/v1/get-sorts?sessionId={session}"
ROBLOX_SEARCH_URL = "https://apis.roblox.com/search-api/omni-search"
ROBLOX_GAME_URL = "https://www.roblox.com/games/{place}"
GITHUB_SEARCH_URL = "https://api.github.com/search/repositories"
YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
YOUTUBE_VIDEOS_URL = "https://www.googleapis.com/youtube/v3/videos"
TIKTOK_RESEARCH_DOCS = "https://developers.tiktok.com/docs/en/research-api-specs-query-videos"
RETRY_STATUSES = (403, 429)
SHORTS_LOOKBACK_DAYS = 90
SHORTS_MAX_PER_CALL = 50
VIDEO_DEPARTMENT = "ai-videos"

Fetch = Callable[[str, dict[str, str]], "tuple[int, bytes]"]


class ResearchError(Exception):
    """A source could not be read; the message says which source and why."""


class SourceError(ResearchError):
    """The source answered, but not with usable data."""


class Skipped(ResearchError):
    """The source is not configured; the brief records why it was left out."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


# --------------------------------------------------------------------------- transport
def fetch_http(url: str, headers: dict[str, str]) -> tuple[int, bytes]:
    """Default transport. HTTP errors come back as (status, body) so the client can retry."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **headers})
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            return int(response.status), response.read()
    except urllib.error.HTTPError as exc:
        return int(exc.code), exc.read()
    except urllib.error.URLError as exc:
        raise ResearchError(f"network error for {url}: {exc.reason}") from exc


class Client:
    """Cached JSON GETs with one bounded retry for rate limits."""

    def __init__(
        self,
        *,
        fetch: Fetch = fetch_http,
        cache_dir: str | Path | None = None,
        ttl: int = DEFAULT_TTL,
        refresh: bool = False,
        use_cache: bool = True,
        sleep: Callable[[float], None] = time.sleep,
        clock: Callable[[], float] = time.time,
    ) -> None:
        self.fetch = fetch
        self.cache_dir = Path(cache_dir or CACHE_DIR)
        self.ttl = int(ttl)
        self.refresh = refresh
        self.use_cache = use_cache
        self.sleep = sleep
        self.clock = clock

    # ------------------------------------------------------------------ cache
    def _cache_path(self, key: str) -> Path:
        digest = hashlib.sha256(key.encode("utf-8")).hexdigest()[:20]
        return self.cache_dir / f"{digest}.json"

    def _read_cache(self, key: str) -> Any | None:
        if not self.use_cache or self.refresh:
            return None
        path = self._cache_path(key)
        try:
            row = json.loads(path.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError, OSError):
            return None
        if not isinstance(row, dict) or "saved" not in row:
            return None
        if self.clock() - float(row["saved"]) > self.ttl:
            return None
        return row.get("data")

    def _write_cache(self, key: str, url: str, data: Any) -> None:
        if not self.use_cache:
            return
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        path = self._cache_path(key)
        payload = json.dumps({"saved": self.clock(), "url": url, "data": data}, indent=2)
        temporary = path.with_suffix(".tmp")
        temporary.write_text(payload + "\n", encoding="utf-8")
        temporary.replace(path)

    # ------------------------------------------------------------------- GET
    def get_json(
        self,
        url: str,
        *,
        key: str,
        headers: dict[str, str] | None = None,
        attempts: int = 2,
    ) -> Any:
        cached = self._read_cache(key)
        if cached is not None:
            return cached
        status, body = 0, b""
        for attempt in range(1, attempts + 1):
            status, body = self.fetch(url, headers or {})
            if status == 200:
                break
            if status in RETRY_STATUSES and attempt < attempts:
                self.sleep(0.5 * attempt)
                continue
            detail = body.decode("utf-8", "replace").strip()[:200]
            raise SourceError(f"HTTP {status} for {url}: {detail}")
        try:
            data = json.loads(body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise SourceError(f"source returned invalid JSON from {url}: {exc}") from exc
        self._write_cache(key, url, data)
        return data


# ---------------------------------------------------------------------------- records
@dataclass(frozen=True)
class Game:
    name: str
    url: str
    players: int
    up: int
    down: int
    genre: str


@dataclass(frozen=True)
class Repo:
    name: str
    url: str
    stars: int
    description: str
    updated: str


@dataclass(frozen=True)
class Video:
    title: str
    url: str
    channel: str
    views: int


@dataclass(frozen=True)
class ShortVideo:
    title: str
    url: str
    channel: str
    views: int
    likes: int
    published: str
    duration: int  # seconds; 0 when the source omitted contentDetails


@dataclass(frozen=True)
class Article:
    title: str
    url: str
    snippet: str


# ------------------------------------------------------------------------------ roblox
def parse_roblox_games(payload: Any, *, sort: str = "top-trending") -> list[Game]:
    """Parse a Discover sorts payload. Unknown shapes yield [] rather than raising."""
    sorts = payload.get("sorts") if isinstance(payload, dict) else None
    if not isinstance(sorts, list):
        return []
    game_sorts = [
        entry
        for entry in sorts
        if isinstance(entry, dict) and entry.get("contentType") == "Games"
    ]
    chosen = next((entry for entry in game_sorts if entry.get("sortId") == sort), None)
    if chosen is None and game_sorts:
        chosen = game_sorts[0]
    if chosen is None:
        return []

    games: list[Game] = []
    seen: set[int] = set()
    for entry in chosen.get("games") or []:
        if not isinstance(entry, dict):
            continue
        name = str(entry.get("name") or "").strip()
        # The live payload uses rootPlaceId; older captures used placeId.
        place = entry.get("rootPlaceId") or entry.get("placeId")
        if not name or not isinstance(place, int) or place in seen:
            continue
        seen.add(place)
        games.append(
            Game(
                name=name,
                url=ROBLOX_GAME_URL.format(place=place),
                players=int(entry.get("playerCount") or 0),
                up=int(entry.get("totalUpVotes") or 0),
                down=int(entry.get("totalDownVotes") or 0),
                genre=str(entry.get("genreL1") or ""),
            )
        )
    return games


def roblox_trends(
    client: Client, *, limit: int = 30, genre: str | None = None
) -> list[Game]:
    url = ROBLOX_SORTS_URL.format(session=uuid.uuid4())
    payload = client.get_json(url, key="roblox:get-sorts")
    games = parse_roblox_games(payload)
    if genre:
        needle = genre.lower()
        games = [game for game in games if needle in game.genre.lower()]
    return games[: max(0, int(limit))]


def parse_roblox_search(payload: Any, *, limit: int = 30) -> list[Game]:
    """Parse the public Discover search response into the same Game rows as trends.

    The omni-search response groups results by content type. Only ``Game`` groups are read;
    an entry without a root place id is dropped because it cannot be cited with a place URL.
    """
    groups = payload.get("searchResults") if isinstance(payload, dict) else None
    games: list[Game] = []
    seen: set[int] = set()
    for group in groups or []:
        if not isinstance(group, dict) or group.get("contentGroupType") != "Game":
            continue
        for entry in group.get("contents") or []:
            if not isinstance(entry, dict):
                continue
            name = str(entry.get("name") or "").strip()
            place = entry.get("rootPlaceId")
            if not name or not isinstance(place, int) or place in seen:
                continue
            seen.add(place)
            games.append(
                Game(
                    name=name,
                    url=ROBLOX_GAME_URL.format(place=place),
                    players=int(entry.get("playerCount") or 0),
                    up=int(entry.get("totalUpVotes") or 0),
                    down=int(entry.get("totalDownVotes") or 0),
                    genre=str(entry.get("genreL1") or ""),
                )
            )
    return games[: max(0, int(limit))]


def roblox_search(client: Client, query: str, *, limit: int = 12) -> list[Game]:
    """Public Roblox Discover search for a feature or genre, no API key required."""
    query = query.strip()
    if not query:
        return []
    params = urllib.parse.urlencode({"searchQuery": query, "sessionId": uuid.uuid4()})
    payload = client.get_json(
        f"{ROBLOX_SEARCH_URL}?{params}", key=f"roblox:search:{query}"
    )
    return parse_roblox_search(payload, limit=limit)


# ----------------------------------------------------------------------------- youtube
def youtube_videos(
    client: Client,
    query: str,
    *,
    key: str | None,
    limit: int = 12,
    published_days: int = 90,
    now: float | None = None,
) -> list[Video]:
    if not key:
        raise Skipped("YOUTUBE_API_KEY is not set")
    since = time.strftime(
        "%Y-%m-%dT%H:%M:%SZ", time.gmtime((now or client.clock()) - published_days * 86400)
    )
    limit = max(1, min(50, int(limit)))
    search = urllib.parse.urlencode(
        {
            "part": "snippet",
            "type": "video",
            "order": "viewCount",
            "maxResults": limit,
            "q": query,
            "publishedAfter": since,
            "key": key,
        }
    )
    data = client.get_json(
        f"{YOUTUBE_SEARCH_URL}?{search}", key=f"youtube:search:{query}"
    )
    items = [item for item in (data.get("items") or []) if isinstance(item, dict)]
    ids = [
        item["id"]["videoId"]
        for item in items
        if isinstance(item.get("id"), dict) and item["id"].get("videoId")
    ]
    views: dict[str, int] = {}
    if ids:
        stats_query = urllib.parse.urlencode(
            {"part": "statistics", "id": ",".join(ids[:50]), "key": key}
        )
        stats = client.get_json(
            f"{YOUTUBE_VIDEOS_URL}?{stats_query}", key=f"youtube:stats:{query}"
        )
        for row in stats.get("items") or []:
            if isinstance(row, dict) and row.get("id"):
                views[str(row["id"])] = int((row.get("statistics") or {}).get("viewCount") or 0)

    videos: list[Video] = []
    for item in items:
        identifier = (item.get("id") or {}).get("videoId") if isinstance(item.get("id"), dict) else None
        snippet = item.get("snippet") or {}
        title = str(snippet.get("title") or "").strip()
        if not identifier or not title:
            continue
        videos.append(
            Video(
                title=title,
                url=f"https://www.youtube.com/watch?v={identifier}",
                channel=str(snippet.get("channelTitle") or ""),
                views=views.get(str(identifier), 0),
            )
        )
    return videos[:limit]


# ----------------------------------------------------------------------- youtube shorts
_DURATION = re.compile(r"^P(?:(?P<days>\d+)D)?T?(?:(?P<hours>\d+)H)?(?:(?P<minutes>\d+)M)?(?:(?P<seconds>\d+)S)?$")


def _int(value: Any) -> int:
    """Counts arrive as strings; anything unexpected is zero rather than a crash."""
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return 0


def parse_iso_duration(value: str) -> int:
    """YouTube durations look like ``PT1M2S``; unknown forms are 0, not an exception."""
    match = _DURATION.match((value or "").strip())
    if not match:
        return 0
    days, hours, minutes, seconds = (int(part or 0) for part in match.groups())
    return days * 86400 + hours * 3600 + minutes * 60 + seconds


def format_duration(seconds: int) -> str:
    total = max(0, int(seconds))
    minutes, secs = divmod(total, 60)
    if minutes >= 60:
        return f"{minutes // 60}:{minutes % 60:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def parse_youtube_shorts(search_payload: Any, details_payload: Any) -> list[ShortVideo]:
    """Join ``search.list`` items with ``videos.list`` statistics and duration.

    Rows without a video id or title are dropped rather than guessed at; a missing detail row
    still yields a row with zero counts, because the video was genuinely returned by search.
    """
    details: dict[str, dict[str, Any]] = {}
    if isinstance(details_payload, dict):
        for row in details_payload.get("items") or []:
            if isinstance(row, dict) and row.get("id"):
                details[str(row["id"])] = row

    items = search_payload.get("items") if isinstance(search_payload, dict) else None
    videos: list[ShortVideo] = []
    for item in items or []:
        if not isinstance(item, dict):
            continue
        identifier = item.get("id")
        video_id = identifier.get("videoId") if isinstance(identifier, dict) else None
        snippet = item.get("snippet") or {}
        title = str(snippet.get("title") or "").strip()
        if not video_id or not title:
            continue
        extra = details.get(str(video_id)) or {}
        statistics = extra.get("statistics") or {}
        content = extra.get("contentDetails") or {}
        videos.append(
            ShortVideo(
                title=title,
                url=f"https://www.youtube.com/watch?v={video_id}",
                channel=str(snippet.get("channelTitle") or ""),
                views=_int(statistics.get("viewCount")),
                likes=_int(statistics.get("likeCount")),
                published=str(snippet.get("publishedAt") or "")[:10],
                duration=parse_iso_duration(str(content.get("duration") or "")),
            )
        )
    videos.sort(key=lambda video: (-video.views, video.title.lower()))
    return videos


def youtube_shorts(
    client: Client,
    query: str,
    *,
    key: str | None,
    limit: int = 30,
    region: str = "US",
    published_days: int = SHORTS_LOOKBACK_DAYS,
    now: float | None = None,
) -> list[ShortVideo]:
    """Most-viewed recent short videos for one query (YouTube's ``videoDuration=short``)."""
    if not key:
        raise Skipped("YOUTUBE_API_KEY is not set")
    limit = max(1, min(SHORTS_MAX_PER_CALL, int(limit)))
    since = time.strftime(
        "%Y-%m-%dT%H:%M:%SZ", time.gmtime((now or client.clock()) - published_days * 86400)
    )
    params = {
        "part": "snippet",
        "type": "video",
        "videoDuration": "short",
        "order": "viewCount",
        "maxResults": limit,
        "q": query,
        "publishedAfter": since,
        "key": key,
    }
    if region:
        params["regionCode"] = region
    search = client.get_json(
        f"{YOUTUBE_SEARCH_URL}?{urllib.parse.urlencode(params)}",
        key=f"youtube:shorts:search:{region}:{query}",
    )
    items = search.get("items") if isinstance(search, dict) else None
    ids = [
        str((item.get("id") or {}).get("videoId"))
        for item in items or []
        if isinstance(item, dict)
        and isinstance(item.get("id"), dict)
        and item["id"].get("videoId")
    ]
    details: Any = {"items": []}
    if ids:
        query_string = urllib.parse.urlencode(
            {"part": "statistics,contentDetails", "id": ",".join(ids[:50]), "key": key}
        )
        details = client.get_json(
            f"{YOUTUBE_VIDEOS_URL}?{query_string}",
            key=f"youtube:shorts:details:{region}:{query}",
        )
    return parse_youtube_shorts(search, details)[:limit]


def shorts_videos(
    client: Client,
    queries: list[str],
    *,
    key: str | None,
    limit: int = 30,
    region: str = "US",
    published_days: int = SHORTS_LOOKBACK_DAYS,
    now: float | None = None,
) -> list[ShortVideo]:
    """Run several queries, de-duplicate by URL, keep the most-viewed ``limit`` rows."""
    if not key:
        raise Skipped("YOUTUBE_API_KEY is not set")
    rows: list[ShortVideo] = []
    seen: set[str] = set()
    for query in queries:
        query = query.strip()
        if not query or len(rows) >= limit:
            continue
        for video in youtube_shorts(
            client,
            query,
            key=key,
            limit=min(SHORTS_MAX_PER_CALL, limit),
            region=region,
            published_days=published_days,
            now=now,
        ):
            if video.url in seen:
                continue
            seen.add(video.url)
            rows.append(video)
    rows.sort(key=lambda video: (-video.views, video.title.lower()))
    return rows[: max(0, int(limit))]


def tiktok_research(*_args: Any, **_kwargs: Any) -> list[ShortVideo]:
    """Documented hook. TikTok has no public trends API and this is not wired.

    The Research API needs an approved vetted-researcher project, a client key and secret,
    and a client access token; see :data:`TIKTOK_RESEARCH_DOCS`. Returning fabricated rows
    would be worse than reporting the gap, so this always raises :class:`Skipped`.
    """
    raise Skipped(
        "TikTok/Reels need approved research access (" + TIKTOK_RESEARCH_DOCS + ")"
    )


# ------------------------------------------------------------------------------ github
def github_repos(
    client: Client,
    queries: list[str],
    *,
    limit: int = 10,
    token: str | None = None,
) -> list[Repo]:
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    repos: list[Repo] = []
    seen: set[str] = set()
    for query in queries:
        query = query.strip()
        if not query:
            continue
        params = urllib.parse.urlencode(
            {"q": query, "sort": "stars", "order": "desc", "per_page": min(50, max(1, limit))}
        )
        data = client.get_json(
            f"{GITHUB_SEARCH_URL}?{params}", key=f"github:search:{query}", headers=headers
        )
        for item in data.get("items") or []:
            if not isinstance(item, dict):
                continue
            name = str(item.get("full_name") or "").strip()
            url = str(item.get("html_url") or "").strip()
            if not name or not url or name in seen:
                continue
            seen.add(name)
            repos.append(
                Repo(
                    name=name,
                    url=url,
                    stars=int(item.get("stargazers_count") or 0),
                    description=" ".join(str(item.get("description") or "").split()),
                    updated=str(item.get("updated_at") or "")[:10],
                )
            )
    repos.sort(key=lambda repo: repo.stars, reverse=True)
    return repos[: max(0, int(limit))]


# --------------------------------------------------------------------------------- web
def web_search(
    query: str, *, command: str | None, limit: int = 8, timeout: int = 180
) -> list[Article]:
    """Article search through an operator-supplied CLI that prints JSON."""
    if not command or not command.strip():
        raise Skipped("LEAD_SEARCH_CMD is not set")
    argv = [
        part.replace("{query}", query).replace("{limit}", str(max(1, int(limit))))
        for part in shlex.split(command)
    ]
    try:
        proc = subprocess.run(argv, capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError as exc:
        raise SourceError(f"LEAD_SEARCH_CMD not found: {argv[0]}") from exc
    except subprocess.TimeoutExpired as exc:
        raise SourceError(f"search command timed out after {timeout}s") from exc
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip()[:200]
        raise SourceError(f"search command exited {proc.returncode}: {detail}")
    try:
        rows = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise SourceError(f"search command did not print JSON: {exc}") from exc
    if not isinstance(rows, list):
        raise SourceError("search command must print a JSON list of articles")
    articles: list[Article] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        title = str(row.get("title") or "").strip()
        url = str(row.get("url") or "").strip()
        if not title or not url.startswith(("http://", "https://")):
            continue
        articles.append(
            Article(title=title, url=url, snippet=" ".join(str(row.get("snippet") or "").split()))
        )
    return articles[: max(0, int(limit))]


# ------------------------------------------------------------------------------ queries
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in", "into", "is",
    "it", "its", "of", "on", "or", "our", "that", "the", "their", "this", "to", "was",
    "we", "with", "will", "your", "proposal", "draft", "report", "v0", "v1",
}
MAX_QUERIES = 6


def _phrase(text: str, *, words: int = 3) -> str:
    cleaned = re.sub(r"[^a-z0-9 ]+", " ", text.lower())
    parts = [part for part in cleaned.split() if part not in STOPWORDS and len(part) > 2]
    return " ".join(parts[:words])


def derive_queries(text: str, *, limit: int = MAX_QUERIES) -> list[str]:
    """Deterministic search queries from a brief: its title first, then its headings.

    A section heading only becomes a query when it carries at least two content words; one-word
    headings like "Opportunity" or "Glance" say nothing about the game.
    """
    limit = max(1, min(MAX_QUERIES, int(limit)))
    candidates: list[str] = []

    headings = [
        re.sub(r"^#+\s*", "", line).strip()
        for line in text.splitlines()
        if re.match(r"^#{1,3}\s+\S", line)
    ]
    for index, heading in enumerate(headings):
        phrase = _phrase(heading)
        if len(phrase.split()) >= 2 or (index == 0 and len(phrase.split()) == 1):
            candidates.append(phrase)
    if not candidates:
        fallback = _phrase(text)
        if len(fallback.split()) >= 2:
            candidates.append(fallback)

    queries: list[str] = []
    for phrase in candidates:
        query = phrase if phrase.startswith("roblox") else f"roblox {phrase}"
        query = " ".join(query.split())
        if query not in queries:
            queries.append(query)
    return queries[:limit]


def tooling_queries(text: str, *, limit: int = 3) -> list[str]:
    """Tooling searches: stable ecosystem queries plus the concept's own keyword."""
    queries = [
        "roblox rojo project",
        "roblox luau game framework",
    ]
    phrase = _phrase(text, words=2)
    if phrase:
        queries.append(f"roblox {phrase} open source")
    unique: list[str] = []
    for query in queries:
        if query not in unique:
            unique.append(query)
    return unique[: max(1, limit)]


def derive_video_queries(text: str, *, limit: int = 4) -> list[str]:
    """Search queries for a short-form video brief: the concept's own words, no platform prefix.

    Game briefs are always narrowed to Roblox; a video concept is not, so nothing is prefixed
    and the title/headings speak for themselves.
    """
    limit = max(1, min(MAX_QUERIES, int(limit)))
    candidates: list[str] = []
    headings = [
        re.sub(r"^#+\s*", "", line).strip()
        for line in text.splitlines()
        if re.match(r"^#{1,3}\s+\S", line)
    ]
    for heading in headings:
        phrase = _phrase(heading)
        if len(phrase.split()) >= 2:
            candidates.append(phrase)
    if not candidates:
        fallback = _phrase(text)
        if len(fallback.split()) >= 2:
            candidates.append(fallback)
    queries: list[str] = []
    for phrase in candidates:
        if phrase and phrase not in queries:
            queries.append(phrase)
    return queries[:limit]


# ----------------------------------------------------------------------------- render
def _cell(value: str) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def _rating(game: Game) -> str:
    total = game.up + game.down
    return f"{100 * game.up / total:.1f}%" if total else "n/a"


def render_games(games: list[Game]) -> str:
    lines = [
        "| Game | Players now | Rating | Genre | Source |",
        "| --- | --- | --- | --- | --- |",
    ]
    for game in games:
        lines.append(
            f"| {_cell(game.name)} | {game.players:,} | {_rating(game)} | "
            f"{_cell(game.genre or 'n/a')} | [{game.url}]({game.url}) |"
        )
    return "\n".join(lines)


def render_repos(repos: list[Repo]) -> str:
    lines = [
        "| Repository | Stars | Updated | What it is | Source |",
        "| --- | --- | --- | --- | --- |",
    ]
    for repo in repos:
        lines.append(
            f"| {_cell(repo.name)} | {repo.stars} | {_cell(repo.updated or 'n/a')} | "
            f"{_cell(repo.description or 'no description')} | [{repo.url}]({repo.url}) |"
        )
    return "\n".join(lines)


def render_videos(videos: list[Video]) -> str:
    lines = [
        "| Video | Channel | Views | Source |",
        "| --- | --- | --- | --- |",
    ]
    for video in videos:
        lines.append(
            f"| {_cell(video.title)} | {_cell(video.channel or 'n/a')} | "
            f"{video.views:,} | [{video.url}]({video.url}) |"
        )
    return "\n".join(lines)


def render_shorts(videos: list[ShortVideo]) -> str:
    lines = [
        "| Short | Channel | Views | Likes | Published | Length | Source |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for video in videos:
        lines.append(
            f"| {_cell(video.title)} | {_cell(video.channel or 'n/a')} | {video.views:,} | "
            f"{video.likes:,} | {_cell(video.published or 'n/a')} | "
            f"{format_duration(video.duration)} | [{video.url}]({video.url}) |"
        )
    return "\n".join(lines)


#: Words that carry no topical signal in a title pattern count.
PATTERN_STOPWORDS = STOPWORDS | {
    "how", "why", "when", "what", "who", "which", "you", "your", "yours", "my", "mine",
    "our", "ours", "i", "we", "they", "them", "he", "she", "it", "its", "this", "that",
    "these", "those", "one", "two", "about", "without", "not", "no", "just", "really",
    "actually", "all", "any", "can", "could", "would", "should", "do", "does", "did",
    "get", "got", "make", "made", "new", "best",
}
LISTICLE_PATTERN = re.compile(
    r"\b(?:top\s+\d+|\d+\s+(?:things|ways|tips|tricks|hacks|facts|reasons|mistakes))\b",
    re.I,
)
TITLE_STARTS = {
    "pov": re.compile(r"^pov\b", re.I),
    "when": re.compile(r"^when\b", re.I),
    "how": re.compile(r"^how\b", re.I),
}


def _pattern_words(title: str) -> list[str]:
    words = re.findall(r"[a-z0-9']+", title.lower())
    return [
        word
        for word in words
        if len(word) > 1 and word not in PATTERN_STOPWORDS and not word.isdigit()
    ]


def title_patterns(titles: list[str]) -> dict[str, Any]:
    """Observed title counts for the fetched set. Deterministic; no model, no claims."""
    bigrams: dict[str, int] = {}
    for title in titles:
        words = _pattern_words(title)
        for left, right in zip(words, words[1:]):
            phrase = f"{left} {right}"
            bigrams[phrase] = bigrams.get(phrase, 0) + 1
    repeated = sorted(
        ((phrase, count) for phrase, count in bigrams.items() if count >= 2),
        key=lambda row: (-row[1], row[0]),
    )[:8]
    return {
        "titles": len(titles),
        "questions": sum(1 for title in titles if "?" in title),
        "listicles": sum(1 for title in titles if LISTICLE_PATTERN.search(title)),
        "starts": {
            name: sum(1 for title in titles if pattern.match(title.strip()))
            for name, pattern in TITLE_STARTS.items()
        },
        "bigrams": repeated,
    }


def render_title_patterns(patterns: dict[str, Any]) -> str:
    if not patterns.get("titles"):
        return "_No titles to analyse._"
    starts = patterns.get("starts") or {}
    lines = [
        f"Counts over the {patterns['titles']} fetched titles. They describe this sample; they "
        "do not rank what works.",
        "",
        "| Cue | Titles |",
        "| --- | --- |",
        f"| Question in the title | {patterns['questions']} |",
        f"| Starts with \"POV\" | {starts.get('pov', 0)} |",
        f"| Starts with \"When\" | {starts.get('when', 0)} |",
        f"| Starts with \"How\" | {starts.get('how', 0)} |",
        f"| Listicle (top N / N things) | {patterns['listicles']} |",
    ]
    repeated = patterns.get("bigrams") or []
    if repeated:
        lines += ["", "| Repeated phrase | Titles containing it |", "| --- | --- |"]
        lines += [f"| {_cell(phrase)} | {count} |" for phrase, count in repeated]
    else:
        lines += ["", "_No phrase appears in two or more titles._"]
    return "\n".join(lines)


def render_articles(articles: list[Article]) -> str:
    lines = [
        "| Article | Excerpt | Source |",
        "| --- | --- | --- |",
    ]
    for article in articles:
        lines.append(
            f"| {_cell(article.title)} | {_cell(article.snippet[:200] or 'n/a')} | "
            f"[{article.url}]({article.url}) |"
        )
    return "\n".join(lines)


SHORTS_NOT_PROVEN = """\
- View counts are YouTube's public counter at fetch time. They are not retention, watch
  time, or evidence that a format will work for this concept.
- `videoDuration=short` is YouTube's filter, not a guarantee that a video surfaces as a
  Short everywhere.
- TikTok, Instagram Reels and Facebook Reels have no public trend API without approved
  research access, so no rows for them are collected or invented here.
- Title counts describe the fetched sample only; they are not a ranking of hooks.
- Nothing here scrapes a platform; every row has a URL you can open."""


NOT_PROVEN = """\
- Player counts are a single snapshot of the Roblox Discover endpoint, not retention or revenue.
- A game appearing in a Discover sort means Roblox surfaced it today; it does not explain why.
- GitHub stars measure attention, not quality, licensing safety or fitness for this concept.
- Reading a repository is not permission to copy its code or assets; licence and originality
  still apply (see the department playbook Hard Rules).
- Nothing here is a model summary: rows without a source URL are dropped, and a source that
  failed is listed under "Skipped" rather than filled in."""


# ------------------------------------------------------------------------------ brief
def build_brief(
    initiative_path: str | Path,
    *,
    client: Client,
    limit: int = 30,
    youtube_key: str | None = None,
    github_token: str | None = None,
    search_cmd: str | None = None,
    department: str | None = None,
    region: str = "US",
    shorts_limit: int = 30,
    now: float | None = None,
) -> tuple[str, dict[str, Any]]:
    """Collect evidence for an initiative and render a cited Markdown brief.

    ``department="ai-videos"`` switches the brief to short-form video: YouTube Shorts plus the
    title-pattern counts, with the game sources left out because they do not describe this
    department's market.
    """
    path = Path(initiative_path)
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise ResearchError(f"initiative not found: {path}") from exc

    video_department = (department or "").strip().lower() == VIDEO_DEPARTMENT
    queries = derive_video_queries(text) if video_department else derive_queries(text)
    if not queries:
        raise ResearchError(f"{path}: no research queries could be derived from the brief")

    skips: list[str] = []
    games: list[Game] = []
    repos: list[Repo] = []
    tooling: list[Repo] = []
    videos: list[Video] = []
    shorts: list[ShortVideo] = []

    if video_department:
        # Game trends and game tooling say nothing about short-form video, so they are not
        # collected here; the brief states that instead of padding it.
        try:
            shorts = shorts_videos(
                client, queries, key=youtube_key, limit=shorts_limit, region=region, now=now
            )
        except Skipped as exc:
            skips.append(f"short-form video (YouTube Shorts): {exc.reason}")
        except ResearchError as exc:
            skips.append(f"short-form video (YouTube Shorts): {exc}")
        try:
            tiktok_research()
        except Skipped as exc:
            skips.append(f"tiktok: {exc.reason}")
    else:
        try:
            games = roblox_trends(client, limit=limit)
        except ResearchError as exc:
            skips.append(f"roblox trends: {exc}")

        try:
            repos = github_repos(client, queries, limit=min(12, max(3, limit // 3)),
                                 token=github_token)
        except ResearchError as exc:
            skips.append(f"github comparable games: {exc}")

        try:
            tooling = github_repos(client, tooling_queries(text), limit=8, token=github_token)
        except ResearchError as exc:
            skips.append(f"github tooling: {exc}")

        try:
            videos = youtube_videos(client, queries[0], key=youtube_key, limit=10, now=now)
        except Skipped as exc:
            skips.append(f"youtube: {exc.reason}")
        except ResearchError as exc:
            skips.append(f"youtube: {exc}")

    articles: list[Article] = []
    try:
        articles = web_search(queries[0], command=search_cmd, limit=6)
    except Skipped as exc:
        skips.append(f"web search: {exc.reason}")
    except ResearchError as exc:
        skips.append(f"web search: {exc}")

    if not (games or repos or tooling or videos or articles or shorts):
        raise ResearchError(
            "no source returned evidence; " + ("; ".join(skips) if skips else "all sources empty")
        )

    stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now or client.clock()))
    lines = [
        f"# Research brief — {path.stem}",
        "",
        f"- Initiative: `{path}`",
        f"- Generated: {stamp}",
        f"- Queries: {', '.join(f'`{query}`' for query in queries)}",
    ]
    if video_department:
        lines.append(f"- Region: `{region}` · window: last {SHORTS_LOOKBACK_DAYS} days")
    lines += [
        "",
        "Every row below carries the URL it came from. Rows without a source are excluded.",
        "",
    ]

    if video_department:
        lines += [
            "## Short-form video trends",
            "",
            render_shorts(shorts) if shorts else "_No short-form rows were collected._",
            "",
            "### What repeats in these titles",
            "",
            render_title_patterns(title_patterns([video.title for video in shorts])),
            "",
            "_Roblox and game-tooling sources are not collected for this department: they do "
            "not describe short-form video._",
            "",
            "## Articles (web)",
            "",
            render_articles(articles) if articles else "_No article rows were collected._",
            "",
            "## What this does not prove",
            "",
            SHORTS_NOT_PROVEN,
        ]
    else:
        lines += [
            "## Trending on Roblox now",
            "",
            render_games(games) if games else "_No trend rows were collected._",
            "",
            "## Comparable open-source projects (GitHub)",
            "",
            render_repos(repos) if repos else "_No repository rows were collected._",
            "",
            "## Tooling (GitHub)",
            "",
            render_repos(tooling) if tooling else "_No tooling rows were collected._",
            "",
            "## Videos (YouTube)",
            "",
            render_videos(videos) if videos else "_No video rows were collected._",
            "",
            "## Articles (web)",
            "",
            render_articles(articles) if articles else "_No article rows were collected._",
            "",
            "## What this does not prove",
            "",
            NOT_PROVEN,
        ]
    lines += [
        "",
        "## Skipped sources",
        "",
        "\n".join(f"- {item}" for item in skips) if skips else "- none",
        "",
        "## Sources",
        "",
    ]
    for game in games:
        lines.append(f"- [{game.name}]({game.url}) — Roblox Discover, trending snapshot")
    for repo in repos + tooling:
        lines.append(f"- [{repo.name}]({repo.url}) — GitHub repository")
    for video in videos:
        lines.append(f"- [{video.title}]({video.url}) — YouTube video")
    for short in shorts:
        lines.append(f"- [{short.title}]({short.url}) — YouTube short")
    for article in articles:
        lines.append(f"- [{article.title}]({article.url}) — article")

    stats = {
        "department": department,
        "queries": queries,
        "games": len(games),
        "repos": len(repos),
        "tooling": len(tooling),
        "videos": len(videos),
        "shorts": len(shorts),
        "articles": len(articles),
        "skipped": skips,
    }
    return "\n".join(lines) + "\n", stats


def env_client(**overrides: Any) -> Client:
    """Client with the environment's cache settings, for the CLI."""
    kwargs: dict[str, Any] = {"cache_dir": os.environ.get("LEAD_RESEARCH_CACHE") or CACHE_DIR}
    kwargs.update(overrides)
    return Client(**kwargs)
