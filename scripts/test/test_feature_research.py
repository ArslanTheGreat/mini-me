"""Tests for per-feature research: citations, source gaps, and report structure."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import feature_research, research  # noqa: E402


GITHUB_TRENDING_PREFIX = "https://raw.githubusercontent.com/sheb1lmsp/youtube-trending-analytics/"
GITHUB_TRENDING_CSV = (
    "video_id,country,fetched_at,published_at,title,localized_title,channel_title,"
    "channel_id,category_id,category_name,tags,tag_count,thumbnail,default_language,"
    "audio_language,is_live,duration,duration_raw,definition,caption_available,"
    "licensed_content,embeddable,made_for_kids,views,likes,comments\n"
    "roblox00001,US,2026-12-07T08:00:00Z,2026-12-06T12:00:00Z,"
    "Roblox mining map design secrets,Roblox mining map design secrets,BlockWorks,"
    "UCblockworks,20,Gaming,\"roblox, mining, map design, tutorial\",4,"
    "https://i.ytimg.com/vi/roblox00001/hqdefault.jpg,en,en,False,58,PT58S,hd,"
    "False,True,False,False,900000,50000,700\n"
)

GITHUB_PAYLOAD = {
    "items": [
        {
            "full_name": "example/roblox-mining",
            "html_url": "https://github.com/example/roblox-mining",
            "stargazers_count": 120,
            "description": "An open-source mining system for Roblox.",
            "updated_at": "2026-11-01T00:00:00Z",
        }
    ]
}
ROBLOX_PAYLOAD = {
    "searchResults": [
        {
            "contentGroupType": "Game",
            "contents": [
                {
                    "name": "Mining Test",
                    "rootPlaceId": 123,
                    "playerCount": 40,
                    "totalUpVotes": 80,
                    "totalDownVotes": 2,
                }
            ],
        }
    ]
}
YOUTUBE_SEARCH = {
    "items": [
        {
            "id": {"videoId": "vid1"},
            "snippet": {"title": "How to make a mining map", "channelTitle": "Creator"},
        }
    ]
}
YOUTUBE_STATS = {"items": [{"id": "vid1", "statistics": {"viewCount": "1200"}}]}


def config(path: Path, *, youtube: bool = True) -> Path:
    payload = {
        "title": "Test features",
        "features": [
            {
                "name": "Map and spawn",
                "design": "A readable ring around a safe spawn.",
                "checks": ["The player lands on the floor."],
                "github": ["roblox mining map"],
                "youtube": ["roblox mining map design"] if youtube else [],
                "roblox": ["mining simulator"],
            },
            {
                "name": "Pickaxe",
                "design": "One server-owned pickaxe.",
                "checks": ["Mining without it awards nothing."],
                "github": ["roblox pickaxe"],
                "youtube": [],
                "roblox": ["mining simulator"],
            },
        ],
    }
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


class FeatureResearchTests(unittest.TestCase):
    def setUp(self) -> None:
        # Unit tests must not call a yt-dlp that happens to be installed on the host.
        self.ytdlp = mock.patch.object(feature_research.research, "ytdlp_command", return_value=None)
        self.ytdlp.start()
        self.addCleanup(self.ytdlp.stop)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def client(self, *, fail_github: bool = False) -> research.Client:
        calls: list[str] = []

        def fetch(url: str, _headers: dict[str, str]) -> tuple[int, bytes]:
            calls.append(url)
            if "api.github.com" in url:
                if fail_github:
                    return 500, b"github is down"
                return 200, json.dumps(GITHUB_PAYLOAD).encode()
            if "search-api/omni-search" in url:
                return 200, json.dumps(ROBLOX_PAYLOAD).encode()
            if "googleapis.com/youtube/v3/search" in url:
                return 200, json.dumps(YOUTUBE_SEARCH).encode()
            if "googleapis.com/youtube/v3/videos" in url:
                return 200, json.dumps(YOUTUBE_STATS).encode()
            if url.startswith(GITHUB_TRENDING_PREFIX):
                return 200, GITHUB_TRENDING_CSV.encode()
            return 404, b"unexpected"

        client = research.Client(fetch=fetch, use_cache=False)
        client.calls = calls  # type: ignore[attr-defined]
        return client

    def test_report_contains_every_source_and_the_authored_checks(self) -> None:
        path = config(self.dir / "features.json")
        client = self.client()
        markdown, stats = feature_research.build_report(
            path, client=client, limit=3, youtube_key="test", now=1_700_000_000
        )
        self.assertEqual(stats["features"], 2)
        self.assertEqual(stats["repos"], 2)
        self.assertEqual(stats["games"], 2)
        self.assertEqual(stats["videos"], 1)
        self.assertIn("https://github.com/example/roblox-mining", markdown)
        self.assertIn("https://www.roblox.com/games/123", markdown)
        self.assertIn("https://www.youtube.com/watch?v=vid1", markdown)
        self.assertIn("Design intent (authored):", markdown)
        self.assertIn("The player lands on the floor.", markdown)
        self.assertIn("## 01 / Map and spawn", markdown)
        # The second feature has no YouTube query, and that gap is stated.
        self.assertIn("YouTube: no query configured", markdown)

    def test_a_missing_youtube_key_uses_the_github_dataset(self) -> None:
        path = config(self.dir / "features.json")
        markdown, stats = feature_research.build_report(
            path, client=self.client(), limit=2, youtube_key=None
        )
        self.assertEqual(stats["videos"], 1)
        self.assertIn("https://www.youtube.com/watch?v=roblox00001", markdown)
        self.assertIn("YouTube videos to inspect", markdown)
        self.assertNotIn("YOUTUBE_API_KEY is not set", markdown)

    def test_one_failed_source_does_not_hide_the_others(self) -> None:
        path = config(self.dir / "features.json")
        client = self.client(fail_github=True)
        markdown, stats = feature_research.build_report(
            path, client=client, limit=2, youtube_key="test"
        )
        self.assertEqual(stats["repos"], 0)
        self.assertEqual(stats["games"], 2)
        self.assertIn("GitHub: HTTP 500", markdown)
        self.assertNotIn("roblox-mining", markdown)
        self.assertIn("https://www.roblox.com/games/123", markdown)

    def test_config_requires_a_name_and_at_least_one_query(self) -> None:
        path = self.dir / "bad.json"
        path.write_text(json.dumps({"features": [{"name": "", "github": ["x"]}]}), encoding="utf-8")
        with self.assertRaises(feature_research.FeatureConfigError):
            feature_research.load_config(path)

        path.write_text(json.dumps({"features": [{"name": "Map"}]}), encoding="utf-8")
        with self.assertRaises(feature_research.FeatureConfigError):
            feature_research.load_config(path)

    def test_youtube_query_uses_the_search_endpoint(self) -> None:
        path = config(self.dir / "features.json")
        client = self.client()
        feature_research.build_report(path, client=client, limit=2, youtube_key="test")
        youtube_calls = [url for url in client.calls if "youtube/v3/search" in url]  # type: ignore[attr-defined]
        self.assertEqual(len(youtube_calls), 1)
        self.assertEqual(parse_qs(urlparse(youtube_calls[0]).query)["q"], ["roblox mining map design"])


if __name__ == "__main__":
    unittest.main()
