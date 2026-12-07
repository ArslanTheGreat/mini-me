"""Research sources: parsing, cache, retries, query derivation, cited briefs."""

from __future__ import annotations

import contextlib
import importlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import research  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "research"
ROBLOX_FIXTURE = json.loads((FIXTURES / "roblox-sorts.json").read_text(encoding="utf-8"))
GITHUB_FIXTURE = json.loads((FIXTURES / "github-search.json").read_text(encoding="utf-8"))
SHORTS_FIXTURE = json.loads((FIXTURES / "youtube-shorts.json").read_text(encoding="utf-8"))
ROBLOX_PREFIX = "https://apis.roblox.com/explore-api/v1/get-sorts"
GITHUB_PREFIX = "https://api.github.com/search/repositories"
YOUTUBE_SEARCH_PREFIX = "https://www.googleapis.com/youtube/v3/search"
YOUTUBE_VIDEOS_PREFIX = "https://www.googleapis.com/youtube/v3/videos"
research_cli = importlib.import_module("research")


class FakeFetch:
    """Serves canned responses keyed by URL prefix; records every call."""

    def __init__(self, responses: dict[str, object]) -> None:
        self.responses = responses
        self.calls: list[tuple[str, dict[str, str]]] = []

    def __call__(self, url: str, headers: dict[str, str]) -> tuple[int, bytes]:
        self.calls.append((url, headers))
        for prefix, value in self.responses.items():
            if not url.startswith(prefix):
                continue
            if isinstance(value, list):
                value = value.pop(0) if len(value) > 1 else value[0]
            if isinstance(value, tuple):
                status, body = value
                return int(status), body if isinstance(body, bytes) else str(body).encode()
            return 200, json.dumps(value).encode("utf-8")
        raise AssertionError(f"unexpected url: {url}")


class ResearchTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.now = 1_800_000_000.0

    def client(self, fetch, **kwargs) -> research.Client:
        options = dict(
            fetch=fetch,
            cache_dir=self.base / "cache",
            sleep=lambda seconds: None,
            clock=lambda: self.now,
        )
        options.update(kwargs)
        return research.Client(**options)


class RobloxTests(ResearchTestCase):
    def test_real_payload_is_parsed_with_urls(self) -> None:
        games = research.parse_roblox_games(ROBLOX_FIXTURE)
        self.assertEqual(len(games), 10)
        first = games[0]
        self.assertIn("/games/", first.url)
        self.assertTrue(first.url.startswith("https://www.roblox.com/games/"))
        self.assertGreater(first.players, 0)

    def test_filter_sorts_are_ignored(self) -> None:
        payload = {
            "sorts": [
                {"sortId": "filters_v5", "contentType": "Filters", "games": []},
                {"sortId": "top-trending", "contentType": "Games", "games": []},
            ]
        }
        self.assertEqual(research.parse_roblox_games(payload), [])

    def test_malformed_payload_is_empty_not_a_crash(self) -> None:
        for payload in (None, {}, {"sorts": "nope"}, {"sorts": [None, 3, {"games": None}]}):
            self.assertEqual(research.parse_roblox_games(payload), [])

    def test_trends_respect_the_limit_and_genre_filter(self) -> None:
        fetch = FakeFetch({ROBLOX_PREFIX: ROBLOX_FIXTURE})
        games = research.roblox_trends(self.client(fetch), limit=3)
        self.assertEqual(len(games), 3)

        genre = next((game.genre for game in games if game.genre), None)
        if genre:
            filtered = research.roblox_trends(
                self.client(FakeFetch({ROBLOX_PREFIX: ROBLOX_FIXTURE})),
                limit=30,
                genre=genre.lower(),
            )
            self.assertTrue(all(genre.lower() in game.genre.lower() for game in filtered))

    def test_games_without_a_place_id_are_dropped(self) -> None:
        payload = {
            "sorts": [
                {
                    "sortId": "top-trending",
                    "contentType": "Games",
                    "games": [
                        {"name": "No id"},
                        {"name": "Has id", "rootPlaceId": 12, "playerCount": 5},
                    ],
                }
            ]
        }
        games = research.parse_roblox_games(payload)
        self.assertEqual([game.name for game in games], ["Has id"])


class YouTubeTests(ResearchTestCase):
    def test_missing_key_is_recorded_as_skipped(self) -> None:
        with self.assertRaises(research.Skipped) as ctx:
            research.youtube_videos(self.client(FakeFetch({})), "q", key=None)
        self.assertIn("YOUTUBE_API_KEY", ctx.exception.reason)

    def test_views_are_joined_from_the_statistics_call(self) -> None:
        search = {
            "items": [
                {"id": {"videoId": "abc"}, "snippet": {"title": "Mining game", "channelTitle": "Chan"}}
            ]
        }
        stats = {"items": [{"id": "abc", "statistics": {"viewCount": "12345"}}]}
        fetch = FakeFetch(
            {
                "https://www.googleapis.com/youtube/v3/search": search,
                "https://www.googleapis.com/youtube/v3/videos": stats,
            }
        )
        videos = research.youtube_videos(self.client(fetch), "roblox mining", key="k")
        self.assertEqual(len(videos), 1)
        self.assertEqual(videos[0].url, "https://www.youtube.com/watch?v=abc")
        self.assertEqual(videos[0].views, 12345)


class GitHubTests(ResearchTestCase):
    def test_rows_are_deduped_sorted_and_carry_the_token(self) -> None:
        fetch = FakeFetch({GITHUB_PREFIX: GITHUB_FIXTURE})
        repos = research.github_repos(
            self.client(fetch), ["a", "b"], limit=10, token="secret-token"
        )
        names = [repo.name for repo in repos]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual([repo.stars for repo in repos], sorted((r.stars for r in repos), reverse=True))
        self.assertEqual(fetch.calls[0][1].get("Authorization"), "Bearer secret-token")

    def test_limit_is_respected(self) -> None:
        fetch = FakeFetch({GITHUB_PREFIX: GITHUB_FIXTURE})
        self.assertLessEqual(len(research.github_repos(self.client(fetch), ["a"], limit=1)), 1)


class WebSearchTests(ResearchTestCase):
    def script(self, body: str) -> str:
        path = self.base / "search.py"
        path.write_text(body, encoding="utf-8")
        return f"{sys.executable} {path} {{query}}"

    def test_adapter_reads_json_rows(self) -> None:
        command = self.script(
            "import json,sys\n"
            "print(json.dumps([{'title': 'Postmortem', 'url': 'https://example.com/a',"
            " 'snippet': 'why it died'}, {'title': 'no url'}]))\n"
        )
        articles = research.web_search("roblox postmortem", command=command)
        self.assertEqual([a.url for a in articles], ["https://example.com/a"])

    def test_missing_command_is_skipped(self) -> None:
        with self.assertRaises(research.Skipped):
            research.web_search("q", command=None)

    def test_non_json_output_is_a_source_error(self) -> None:
        command = self.script("print('not json')\n")
        with self.assertRaises(research.SourceError):
            research.web_search("q", command=command)

    def test_nonzero_exit_is_a_source_error(self) -> None:
        command = self.script("import sys; sys.stderr.write('boom'); sys.exit(2)\n")
        with self.assertRaises(research.SourceError):
            research.web_search("q", command=command)


class CacheTests(ResearchTestCase):
    def test_second_call_is_served_from_cache_until_ttl_expires(self) -> None:
        fetch = FakeFetch({ROBLOX_PREFIX: ROBLOX_FIXTURE})
        client = self.client(fetch, ttl=60)
        research.roblox_trends(client, limit=2)
        research.roblox_trends(client, limit=2)
        self.assertEqual(len(fetch.calls), 1)

        self.now += 61
        research.roblox_trends(client, limit=2)
        self.assertEqual(len(fetch.calls), 2)

    def test_refresh_bypasses_a_fresh_cache(self) -> None:
        fetch = FakeFetch({ROBLOX_PREFIX: ROBLOX_FIXTURE})
        research.roblox_trends(self.client(fetch), limit=2)
        research.roblox_trends(self.client(fetch, refresh=True), limit=2)
        self.assertEqual(len(fetch.calls), 2)

    def test_no_cache_never_reads_or_writes(self) -> None:
        fetch = FakeFetch({ROBLOX_PREFIX: ROBLOX_FIXTURE})
        client = self.client(fetch, use_cache=False)
        research.roblox_trends(client, limit=2)
        research.roblox_trends(client, limit=2)
        self.assertEqual(len(fetch.calls), 2)
        self.assertFalse((self.base / "cache").exists())


class RetryTests(ResearchTestCase):
    def test_rate_limit_retries_once_then_succeeds(self) -> None:
        fetch = FakeFetch({ROBLOX_PREFIX: [(429, b"slow down"), ROBLOX_FIXTURE]})
        games = research.roblox_trends(self.client(fetch), limit=2)
        self.assertEqual(len(games), 2)
        self.assertEqual(len(fetch.calls), 2)

    def test_rate_limit_twice_is_a_source_error(self) -> None:
        fetch = FakeFetch({ROBLOX_PREFIX: [(429, b"slow down"), (429, b"still slow")]})
        with self.assertRaises(research.SourceError) as ctx:
            research.roblox_trends(self.client(fetch), limit=2)
        self.assertIn("429", str(ctx.exception))

    def test_forbidden_is_a_source_error(self) -> None:
        fetch = FakeFetch({ROBLOX_PREFIX: [(403, b"no"), (403, b"no")]})
        with self.assertRaises(research.SourceError):
            research.roblox_trends(self.client(fetch), limit=2)

    def test_invalid_json_is_a_source_error(self) -> None:
        fetch = FakeFetch({ROBLOX_PREFIX: (200, b"<html>")})
        with self.assertRaises(research.SourceError):
            research.roblox_trends(self.client(fetch), limit=2)


class QueryTests(unittest.TestCase):
    TEXT = """# Hidden Gems
## The core loop
Mine, collect, discover.
## Characters and Captains
Rare captains lead teams.
### Level-gated map progression
"""

    def test_queries_are_deterministic_deduped_and_prefixed(self) -> None:
        first = research.derive_queries(self.TEXT)
        second = research.derive_queries(self.TEXT)
        self.assertEqual(first, second)
        self.assertEqual(len(first), len(set(first)))
        self.assertLessEqual(len(first), research.MAX_QUERIES)
        self.assertTrue(all(query.startswith("roblox") for query in first))
        self.assertIn("roblox core loop", first)

    def test_single_word_headings_are_not_queries(self) -> None:
        queries = research.derive_queries(
            "# Hidden Gems\n## Opportunity\n## Glance\n## Core loop design\n"
        )
        self.assertNotIn("roblox opportunity", queries)
        self.assertNotIn("roblox glance", queries)
        self.assertIn("roblox core loop design", queries)

    def test_tooling_queries_include_ecosystem_and_concept(self) -> None:
        queries = research.tooling_queries(self.TEXT)
        self.assertIn("roblox rojo project", queries)
        self.assertTrue(any("open source" in query for query in queries))


class BriefTests(ResearchTestCase):
    def brief(self, **kwargs):
        initiative = self.base / "init.md"
        initiative.write_text(QueryTests.TEXT, encoding="utf-8")
        fetch = FakeFetch({ROBLOX_PREFIX: ROBLOX_FIXTURE, GITHUB_PREFIX: GITHUB_FIXTURE})
        markdown, stats = research.build_brief(
            initiative, client=self.client(fetch), limit=5, youtube_key=None, search_cmd=None
        )
        return markdown, stats

    def test_every_evidence_row_carries_a_url(self) -> None:
        markdown, stats = self.brief()
        self.assertGreater(stats["games"], 0)
        self.assertGreater(stats["repos"], 0)
        headers = ("| Game ", "| Repository ", "| Video ", "| Article ")
        for line in markdown.splitlines():
            if not line.startswith("| ") or line.startswith("| ---") or line.startswith(headers):
                continue
            self.assertIn("](http", line, f"row without a source: {line}")

    def test_skipped_sources_are_named_not_filled_in(self) -> None:
        markdown, stats = self.brief()
        self.assertTrue(any("youtube" in item for item in stats["skipped"]))
        self.assertIn("## Skipped sources", markdown)
        self.assertIn("What this does not prove", markdown)

    def test_no_evidence_at_all_is_an_error(self) -> None:
        initiative = self.base / "init.md"
        initiative.write_text(QueryTests.TEXT, encoding="utf-8")

        def failing(url: str, headers: dict[str, str]):
            return 500, b"down"

        with self.assertRaises(research.ResearchError):
            research.build_brief(initiative, client=self.client(failing), limit=2)

    def test_missing_initiative_is_an_error(self) -> None:
        with self.assertRaises(research.ResearchError):
            research.build_brief(
                self.base / "nope.md", client=self.client(FakeFetch({}))
            )


class ShortsTests(ResearchTestCase):
    def fetch(self) -> FakeFetch:
        return FakeFetch(
            {
                YOUTUBE_SEARCH_PREFIX: SHORTS_FIXTURE["search"],
                YOUTUBE_VIDEOS_PREFIX: SHORTS_FIXTURE["videos"],
            }
        )

    def test_join_carries_urls_counts_and_duration(self) -> None:
        videos = research.youtube_shorts(self.client(self.fetch()), "ai video", key="k")
        self.assertEqual(len(videos), 6)
        first = videos[0]
        self.assertEqual(first.url, "https://www.youtube.com/watch?v=sh0rt001")
        self.assertEqual(first.views, 1_200_000)
        self.assertEqual(first.likes, 90_000)
        self.assertEqual(first.duration, 32)
        self.assertEqual(first.published, "2026-11-20")
        self.assertTrue(
            all(video.url.startswith("https://www.youtube.com/watch?v=") for video in videos)
        )
        self.assertEqual(
            [video.views for video in videos], sorted((v.views for v in videos), reverse=True)
        )

    def test_missing_key_is_skipped(self) -> None:
        with self.assertRaises(research.Skipped) as ctx:
            research.youtube_shorts(self.client(FakeFetch({})), "q", key=None)
        self.assertIn("YOUTUBE_API_KEY", ctx.exception.reason)

    def test_search_asks_for_short_videos_in_the_region(self) -> None:
        fetch = self.fetch()
        research.youtube_shorts(
            self.client(fetch), "ai video", key="k", region="GB", limit=5
        )
        url = fetch.calls[0][0]
        self.assertIn("videoDuration=short", url)
        self.assertIn("order=viewCount", url)
        self.assertIn("regionCode=GB", url)
        self.assertIn("maxResults=5", url)
        self.assertIn("publishedAfter=", url)

    def test_limit_is_respected(self) -> None:
        videos = research.youtube_shorts(self.client(self.fetch()), "ai video", key="k", limit=2)
        self.assertEqual(len(videos), 2)

    def test_row_without_a_detail_record_still_has_a_url(self) -> None:
        search = {"items": [{"id": {"videoId": "only"}, "snippet": {"title": "Lonely"}}]}
        videos = research.parse_youtube_shorts(search, {"items": []})
        self.assertEqual(len(videos), 1)
        self.assertEqual(videos[0].views, 0)
        self.assertEqual(videos[0].duration, 0)
        self.assertEqual(videos[0].url, "https://www.youtube.com/watch?v=only")

    def test_rows_without_id_or_title_are_dropped(self) -> None:
        search = {
            "items": [
                {"snippet": {"title": "no id"}},
                {"id": {"videoId": "x"}, "snippet": {"title": "  "}},
                {"id": {"videoId": "keep"}, "snippet": {"title": "Keep me"}},
            ]
        }
        videos = research.parse_youtube_shorts(search, {"items": []})
        self.assertEqual([video.title for video in videos], ["Keep me"])

    def test_multi_query_results_are_deduplicated(self) -> None:
        videos = research.shorts_videos(
            self.client(self.fetch()), ["q1", "q2"], key="k", limit=10
        )
        self.assertEqual(len(videos), 6)

    def test_durations_parse_and_render(self) -> None:
        self.assertEqual(research.parse_iso_duration("PT45S"), 45)
        self.assertEqual(research.parse_iso_duration("PT1M2S"), 62)
        self.assertEqual(research.parse_iso_duration("PT1H2M3S"), 3723)
        self.assertEqual(research.parse_iso_duration(""), 0)
        self.assertEqual(research.parse_iso_duration("nonsense"), 0)
        self.assertEqual(research.format_duration(62), "1:02")
        self.assertEqual(research.format_duration(3723), "1:02:03")


class ShortsCacheTests(ResearchTestCase):
    def test_second_call_is_served_from_cache(self) -> None:
        fetch = FakeFetch(
            {
                YOUTUBE_SEARCH_PREFIX: SHORTS_FIXTURE["search"],
                YOUTUBE_VIDEOS_PREFIX: SHORTS_FIXTURE["videos"],
            }
        )
        client = self.client(fetch, ttl=60)
        research.youtube_shorts(client, "ai video", key="k")
        research.youtube_shorts(client, "ai video", key="k")
        # one search + one detail call on the first pass, nothing on the second
        self.assertEqual(len(fetch.calls), 2)

    def test_refresh_bypasses_the_shorts_cache(self) -> None:
        fetch = FakeFetch(
            {
                YOUTUBE_SEARCH_PREFIX: SHORTS_FIXTURE["search"],
                YOUTUBE_VIDEOS_PREFIX: SHORTS_FIXTURE["videos"],
            }
        )
        research.youtube_shorts(self.client(fetch), "ai video", key="k")
        research.youtube_shorts(self.client(fetch, refresh=True), "ai video", key="k")
        self.assertEqual(len(fetch.calls), 4)


class TitlePatternTests(ResearchTestCase):
    TITLES = [video["snippet"]["title"] for video in SHORTS_FIXTURE["search"]["items"]]

    def test_counts_over_the_fixture(self) -> None:
        patterns = research.title_patterns(self.TITLES)
        self.assertEqual(patterns["titles"], 6)
        self.assertEqual(patterns["questions"], 1)
        self.assertEqual(patterns["listicles"], 2)
        self.assertEqual(patterns["starts"], {"pov": 1, "when": 0, "how": 1})
        self.assertEqual(patterns["bigrams"], [("ai video", 5)])

    def test_empty_set_is_not_a_crash(self) -> None:
        patterns = research.title_patterns([])
        self.assertEqual(patterns["titles"], 0)
        self.assertEqual(patterns["bigrams"], [])
        self.assertIn("No titles", research.render_title_patterns(patterns))

    def test_rendering_is_deterministic_and_labelled_as_a_sample(self) -> None:
        first = research.render_title_patterns(research.title_patterns(self.TITLES))
        second = research.render_title_patterns(research.title_patterns(self.TITLES))
        self.assertEqual(first, second)
        self.assertIn("do not rank what works", first)


class ShortsCliTests(ResearchTestCase):
    class StubClient:
        def get_json(self, url, *, key, headers=None, attempts=2):
            return SHORTS_FIXTURE["search"] if "/search" in url else SHORTS_FIXTURE["videos"]

        def clock(self) -> float:
            return 1_800_000_000.0

    def test_missing_key_exits_three_without_writing(self) -> None:
        out = self.base / "shorts.md"
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("YOUTUBE_API_KEY", None)
            with contextlib.redirect_stderr(io.StringIO()) as err:
                code = research_cli.main(
                    ["shorts", "--query", "ai video", "--out", str(out)]
                )
        self.assertEqual(code, 3)
        self.assertIn("YOUTUBE_API_KEY", err.getvalue())
        self.assertFalse(out.exists())

    def test_writes_a_cited_brief(self) -> None:
        out = self.base / "shorts.md"
        with mock.patch.dict(os.environ, {"YOUTUBE_API_KEY": "test-key"}):
            with mock.patch.object(research, "Client", lambda **kwargs: self.StubClient()):
                with contextlib.redirect_stdout(io.StringIO()):
                    code = research_cli.main(
                        ["shorts", "--query", "ai video", "--out", str(out)]
                    )
        self.assertEqual(code, 0)
        text = out.read_text(encoding="utf-8")
        self.assertIn("# Short-form video trends", text)
        self.assertIn("https://www.youtube.com/watch?v=sh0rt001", text)
        self.assertIn("What repeats in these titles", text)
        self.assertIn("TikTok", text)

    def test_no_rows_is_an_error_not_an_empty_brief(self) -> None:
        out = self.base / "shorts.md"

        class Empty:
            def get_json(self, url, *, key, headers=None, attempts=2):
                return {"items": []}

            def clock(self) -> float:
                return 1_800_000_000.0

        with mock.patch.dict(os.environ, {"YOUTUBE_API_KEY": "test-key"}):
            with mock.patch.object(research, "Client", lambda **kwargs: Empty()):
                with contextlib.redirect_stderr(io.StringIO()) as err:
                    code = research_cli.main(
                        ["shorts", "--query", "ai video", "--out", str(out)]
                    )
        self.assertEqual(code, 3)
        self.assertIn("not writing an empty brief", err.getvalue())
        self.assertFalse(out.exists())


class VideoBriefTests(ResearchTestCase):
    TEXT = """# AI slop shorts
## Hooks that stop the scroll
## Editing workflow
"""

    def initiative(self) -> Path:
        path = self.base / "ai-slop.md"
        path.write_text(self.TEXT, encoding="utf-8")
        return path

    def fetch(self) -> FakeFetch:
        return FakeFetch(
            {
                YOUTUBE_SEARCH_PREFIX: SHORTS_FIXTURE["search"],
                YOUTUBE_VIDEOS_PREFIX: SHORTS_FIXTURE["videos"],
            }
        )

    def test_video_brief_has_shorts_and_leaves_game_sources_out(self) -> None:
        markdown, stats = research.build_brief(
            self.initiative(),
            client=self.client(self.fetch()),
            department="ai-videos",
            youtube_key="k",
            limit=5,
        )
        self.assertGreater(stats["shorts"], 0)
        self.assertEqual(stats["games"], 0)
        self.assertEqual(stats["repos"], 0)
        self.assertIn("## Short-form video trends", markdown)
        self.assertIn("### What repeats in these titles", markdown)
        self.assertNotIn("## Trending on Roblox now", markdown)
        self.assertTrue(any("tiktok" in item.lower() for item in stats["skipped"]))
        evidence_rows = [
            line
            for line in markdown.splitlines()
            if line.startswith("| ") and "youtube.com/watch" in line
        ]
        self.assertEqual(len(evidence_rows), 6)
        for line in evidence_rows:
            self.assertIn("](http", line, f"row without a source: {line}")

    def test_video_brief_without_a_key_fails_with_the_reason(self) -> None:
        with self.assertRaises(research.ResearchError) as ctx:
            research.build_brief(
                self.initiative(),
                client=self.client(FakeFetch({})),
                department="ai-videos",
                youtube_key=None,
                search_cmd=None,
                limit=5,
            )
        self.assertIn("YOUTUBE_API_KEY", str(ctx.exception))

    def test_game_brief_is_unchanged_by_the_video_path(self) -> None:
        initiative = self.base / "game.md"
        initiative.write_text(QueryTests.TEXT, encoding="utf-8")
        fetch = FakeFetch({ROBLOX_PREFIX: ROBLOX_FIXTURE, GITHUB_PREFIX: GITHUB_FIXTURE})
        markdown, stats = research.build_brief(initiative, client=self.client(fetch), limit=5)
        self.assertNotIn("Short-form video trends", markdown)
        self.assertGreater(stats["games"], 0)
        self.assertEqual(stats["shorts"], 0)


if __name__ == "__main__":
    unittest.main()
