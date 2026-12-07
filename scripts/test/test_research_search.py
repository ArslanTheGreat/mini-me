"""Tests for feature-level Roblox Discover search."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import research  # noqa: E402


SEARCH_PAYLOAD = {
    "searchResults": [
        {
            "contentGroupType": "Game",
            "contents": [
                {
                    "name": "Ultimate Mining Tycoon",
                    "rootPlaceId": 18680867089,
                    "playerCount": 824,
                    "totalUpVotes": 116633,
                    "totalDownVotes": 10747,
                },
                {
                    "name": "Missing place id",
                    "playerCount": 5,
                },
            ],
        },
        {
            "contentGroupType": "User",
            "contents": [{"name": "A creator", "rootPlaceId": 1}],
        },
        {
            "contentGroupType": "Game",
            "contents": [
                {
                    "name": "Ultimate Mining Tycoon",
                    "rootPlaceId": 18680867089,
                    "playerCount": 900,
                },
                {
                    "name": "Mine a Mountain",
                    "rootPlaceId": 125927821145949,
                    "playerCount": 319,
                    "totalUpVotes": 426857,
                    "totalDownVotes": 14936,
                },
            ],
        },
    ]
}


class RobloxSearchTests(unittest.TestCase):
    def test_parse_keeps_only_games_with_a_citable_place(self) -> None:
        games = research.parse_roblox_search(SEARCH_PAYLOAD, limit=10)
        self.assertEqual(
            [game.name for game in games],
            ["Ultimate Mining Tycoon", "Mine a Mountain"],
        )
        self.assertEqual(games[0].url, "https://www.roblox.com/games/18680867089")
        self.assertEqual(games[0].players, 824)
        self.assertEqual(games[1].up, 426857)

    def test_parse_limit_is_applied_after_deduplication(self) -> None:
        games = research.parse_roblox_search(SEARCH_PAYLOAD, limit=1)
        self.assertEqual([game.name for game in games], ["Ultimate Mining Tycoon"])

    def test_search_sends_the_public_query_and_caches_by_query(self) -> None:
        calls: list[str] = []

        def fetch(url: str, _headers: dict[str, str]) -> tuple[int, bytes]:
            calls.append(url)
            return 200, json.dumps(SEARCH_PAYLOAD).encode("utf-8")

        client = research.Client(fetch=fetch, use_cache=False)
        games = research.roblox_search(client, "mining simulator", limit=2)
        self.assertEqual(len(games), 2)
        parsed = urlparse(calls[0])
        self.assertEqual(parsed.path, "/search-api/omni-search")
        self.assertEqual(parse_qs(parsed.query)["searchQuery"], ["mining simulator"])
        self.assertIn("sessionId", parse_qs(parsed.query))


if __name__ == "__main__":
    unittest.main()
