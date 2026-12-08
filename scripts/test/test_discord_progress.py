"""Discord progress: feed validation, command parsing, replies and change announcements."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import discord_bot, discord_commands, discord_listener, journal, progress_report  # noqa: E402


def sample_feed() -> dict:
    return {
        "project": "Hidden Gems",
        "tagline": "A mining adventure across three territories.",
        "build_version": 52,
        "place_version": 60,
        "updated": "2026-12-08T03:30:00Z",
        "experience_url": "https://www.roblox.com/games/10782124458",
        "features": [
            {"title": "Verdant Wilds", "detail": "A 480 x 320-stud surface."},
            {"title": "Day and night", "detail": "A seven-minute cycle."},
        ],
        "nature": [
            {"title": "Frost Ridge", "detail": "A frozen pond and ice spires."},
            {"title": "Wayfarer's Cairn", "detail": "A five-biome lookout."},
        ],
        "checks": ["Place 62 booted with ok=true."],
        "not_proven": ["No viewport here."],
    }


class ProgressFeedTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.feed = self.base / "progress.json"
        self.boot = self.base / "Boot.luau"
        self.readme = self.base / "README.md"
        self.db = self.base / "ledger.db"
        self.md = self.base / "log.md"
        self.feed.write_text(json.dumps(sample_feed()), encoding="utf-8")
        self.boot.write_text("local BUILD_VERSION = 52\n", encoding="utf-8")
        self.readme.write_text("# Hidden Gems\n", encoding="utf-8")
        journal.init(self.db, self.md)

    def load(self) -> progress_report.Progress:
        return progress_report.load(
            self.feed, db_path=self.db, readme_path=self.readme, boot_path=self.boot
        )

    def test_the_feed_reconciles_build_and_latest_publish(self) -> None:
        journal.log_event(
            "action_executed",
            "publish -> HTTP 200, version 61",
            department="roblox",
            payload={"action": "publish", "version_number": 61},
            db_path=self.db,
            md_path=self.md,
        )
        journal.log_event(
            "action_executed",
            "publish -> HTTP 200, version 62",
            department="roblox",
            payload={
                "action": "publish",
                "version_number": 62,
                "place_file": "projects/hidden-gems/build/Hidden Gems.rbxlx",
            },
            db_path=self.db,
            md_path=self.md,
        )

        progress = self.load()

        self.assertEqual(progress.build_version, 52)
        self.assertEqual(progress.place_version, 62)
        self.assertEqual(progress.published_at[:4], "2026")
        self.assertEqual(len(progress.features), 2)
        self.assertIn("Frost Ridge", progress.nature[0].title)

    def test_boot_version_wins_over_a_stale_feed(self) -> None:
        self.boot.write_text("local BUILD_VERSION = 53\n", encoding="utf-8")
        self.assertEqual(self.load().build_version, 53)

    def test_a_failed_publish_is_not_used(self) -> None:
        journal.log_event(
            "action_failed",
            "publish failed",
            department="roblox",
            payload={"action": "publish", "version_number": 99},
            db_path=self.db,
            md_path=self.md,
        )
        self.assertEqual(self.load().place_version, 60)

    def test_a_newer_feed_place_is_not_downgraded_by_the_journal(self) -> None:
        journal.log_event(
            "action_executed",
            "publish -> HTTP 200, version 61",
            department="roblox",
            payload={
                "action": "publish",
                "version_number": 61,
                "place_file": "projects/hidden-gems/build/Hidden Gems.rbxlx",
            },
            db_path=self.db,
            md_path=self.md,
        )
        changed = sample_feed()
        changed["place_version"] = 62
        self.feed.write_text(json.dumps(changed), encoding="utf-8")

        self.assertEqual(self.load().place_version, 62)

    def test_another_projects_publish_is_not_claimed(self) -> None:
        journal.log_event(
            "action_executed",
            "publish -> HTTP 200, version 99",
            department="roblox",
            payload={
                "action": "publish",
                "version_number": 99,
                "place_file": "projects/other-game/build/Other Game.rbxlx",
            },
            db_path=self.db,
            md_path=self.md,
        )
        self.assertEqual(self.load().place_version, 60)

    def test_malformed_feed_is_refused(self) -> None:
        self.feed.write_text("{", encoding="utf-8")
        with self.assertRaises(progress_report.ProgressError):
            self.load()

    def test_render_contains_features_nature_and_checks(self) -> None:
        text = progress_report.render(self.load())

        self.assertIn("🌿 **Hidden Gems — progress report**", text)
        self.assertIn("**What is new**", text)
        self.assertIn("**Nature watch**", text)
        self.assertIn("**Checks**", text)
        self.assertIn("Verdant Wilds", text)
        self.assertIn("Frost Ridge", text)
        self.assertIn("!nature", text)

    def test_focus_nature_omits_the_feature_and_check_sections(self) -> None:
        text = progress_report.render(self.load(), "nature")

        self.assertIn("**Nature watch**", text)
        self.assertNotIn("**What is new**", text)
        self.assertNotIn("**Checks**", text)

    def test_focus_features_omits_the_nature_section(self) -> None:
        text = progress_report.render(self.load(), "features")

        self.assertIn("**What is new**", text)
        self.assertIn("**Checks**", text)
        self.assertNotIn("**Nature watch**", text)

    def test_unknown_focus_is_refused(self) -> None:
        with self.assertRaises(progress_report.ProgressError):
            progress_report.render(self.load(), "later")

    def test_digest_is_short_and_mentions_the_commands(self) -> None:
        text = progress_report.digest(self.load())

        self.assertIn("progress updated", text)
        self.assertIn("Verdant Wilds", text)
        self.assertIn("Frost Ridge", text)
        self.assertIn("!progress", text)
        self.assertLess(len(text), 1000)

    def test_digest_names_the_entry_that_changed(self) -> None:
        before = progress_report.snapshot(self.load())
        changed = sample_feed()
        changed["features"][1]["detail"] = "A seven-minute cycle with a new dusk palette."
        self.feed.write_text(json.dumps(changed), encoding="utf-8")

        text = progress_report.digest(self.load(), before)

        self.assertIn("Day and night", text)
        self.assertIn("new dusk palette", text)
        self.assertNotIn("Verdant Wilds", text)

    def test_digest_reports_a_removed_entry(self) -> None:
        before = progress_report.snapshot(self.load())
        changed = sample_feed()
        changed["features"] = changed["features"][:1]
        self.feed.write_text(json.dumps(changed), encoding="utf-8")

        text = progress_report.digest(self.load(), before)

        self.assertIn("**Removed**", text)
        self.assertIn("Day and night", text)

    def test_digest_reports_a_readme_only_change(self) -> None:
        before = progress_report.snapshot(self.load())
        self.readme.write_text("# Hidden Gems\n\nA new note with no feed entry.\n", encoding="utf-8")

        text = progress_report.digest(self.load(), before)

        self.assertIn("Project notes updated", text)
        self.assertNotIn("Verdant Wilds", text)

    def test_digest_does_not_borrow_entries_for_a_checks_only_change(self) -> None:
        before = progress_report.snapshot(self.load())
        changed = sample_feed()
        changed["checks"] = ["A new boot check passed."]
        self.feed.write_text(json.dumps(changed), encoding="utf-8")

        text = progress_report.digest(self.load(), before)

        self.assertIn("**Checks updated**", text)
        self.assertNotIn("Verdant Wilds", text)
        self.assertNotIn("Frost Ridge", text)

    def test_digest_does_not_borrow_entries_for_a_build_or_place_change(self) -> None:
        before = progress_report.snapshot(self.load())
        self.boot.write_text("local BUILD_VERSION = 53\n", encoding="utf-8")
        build_text = progress_report.digest(self.load(), before)
        self.assertIn("**Build/place updated**", build_text)
        self.assertNotIn("Verdant Wilds", build_text)

        before_place = progress_report.snapshot(self.load())
        journal.log_event(
            "action_executed",
            "publish -> HTTP 200, version 61",
            department="roblox",
            payload={
                "action": "publish",
                "version_number": 61,
                "place_file": "projects/hidden-gems/build/Hidden Gems.rbxlx",
            },
            db_path=self.db,
            md_path=self.md,
        )
        place_text = progress_report.digest(self.load(), before_place)
        self.assertIn("place **61**", place_text)
        self.assertNotIn("Frost Ridge", place_text)

    def test_signature_changes_when_the_feed_or_readme_changes(self) -> None:
        before = self.load().signature
        self.readme.write_text("# Hidden Gems\n\nA new nature note.\n", encoding="utf-8")
        after_readme = self.load().signature
        self.assertNotEqual(before, after_readme)

        changed = sample_feed()
        changed["nature"][0]["detail"] = "A frozen pond, now with a new dock."
        self.feed.write_text(json.dumps(changed), encoding="utf-8")
        self.assertNotEqual(after_readme, self.load().signature)


class CommandTests(unittest.TestCase):
    def test_prefixed_and_natural_commands(self) -> None:
        cases = {
            "!progress": "progress",
            "?status": "progress",
            "/report": "progress",
            "!features": "features",
            "!nature": "nature",
            "!help": "help",
            "progress report": "progress",
            "nature update": "nature",
            "what's the progress?": "progress",
            "how's it going": "progress",
            "what's new?": "features",
            "bot progress": "progress",
            "hey bot, nature": "nature",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                command = discord_commands.parse_command(text, bot_id="42")
                self.assertIsNotNone(command)
                self.assertEqual(command.name, expected)

    def test_a_mention_can_carry_the_command(self) -> None:
        self.assertEqual(
            discord_commands.parse_command("<@42> nature", bot_id="42").name,
            "nature",
        )
        self.assertEqual(
            discord_commands.parse_command("<@!42> progress", bot_id="42").name,
            "progress",
        )

    def test_a_mention_without_a_command_gets_help(self) -> None:
        self.assertEqual(
            discord_commands.parse_command("<@42> hello", bot_id="42").name,
            "help",
        )

    def test_ordinary_sentences_are_not_commands(self) -> None:
        for text in (
            "progress on the mine is good",
            "I like the nature here",
            "hello team",
            "!unknown",
            "<@999> progress",
        ):
            with self.subTest(text=text):
                self.assertIsNone(discord_commands.parse_command(text, bot_id="42"))

    def test_another_user_mention_does_not_steal_a_prefixed_command(self) -> None:
        self.assertEqual(
            discord_commands.parse_command("<@999> !progress", bot_id="42").name,
            "progress",
        )

    def test_bot_and_other_bot_messages_are_ignored(self) -> None:
        # A bot message is ignored before the feed is touched, even when it is missing.
        self.assertIsNone(
            discord_commands.handle_message(
                {"content": "!progress", "author": {"id": "bot", "bot": True}},
                bot_id="bot",
                feed_path="/does/not/exist",
            )
        )
        self.assertIsNone(
            discord_commands.handle_message(
                {"content": "!progress", "author": {"id": "other", "bot": True}},
                bot_id="bot",
                feed_path="/does/not/exist",
            )
        )


class _FakeClient:
    def __init__(self, rows: list[dict] | None = None) -> None:
        self.rows = list(rows or [])
        self.sent: list[tuple[str, str]] = []
        self.reads: list[tuple[str, str | None]] = []
        self.fail_sends = 0
        self._next = 10

    def me(self) -> dict:
        return {"id": "42", "username": "Lead"}

    def messages(self, channel: str, *, after: str | None = None, limit: int = 50):
        self.reads.append((channel, after))
        rows = sorted(self.rows, key=lambda row: int(row["id"]))
        if after:
            rows = [row for row in rows if int(row["id"]) > int(after)]
            return rows[:limit]
        # Discord returns newest-first when no cursor is supplied; the listener only needs
        # the latest row for its starting cursor.
        return rows[-limit:]

    def send_text(self, channel: str, text: str) -> dict:
        if self.fail_sends:
            self.fail_sends -= 1
            raise discord_bot.DiscordError("temporary Discord failure")
        self.sent.append((channel, text))
        return {"channel_id": channel, "message_ids": [f"m{len(self.sent)}"]}

    def add(self, content: str, *, message_id: int | None = None) -> dict:
        if message_id is None:
            message_id = self._next
            self._next += 1
        row = {
            "id": str(message_id),
            "content": content,
            "author": {"id": "user-1", "username": "Tester", "bot": False},
        }
        self.rows.append(row)
        return row


class ListenerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.feed = self.base / "progress.json"
        self.feed.write_text(json.dumps(sample_feed()), encoding="utf-8")
        self.state = self.base / "listen.json"
        self.db = self.base / "ledger.db"
        self.md = self.base / "log.md"
        journal.init(self.db, self.md)
        self.bot = _FakeClient(
            [
                {
                    "id": "1",
                    "content": "old message",
                    "author": {"id": "user-1", "username": "Tester", "bot": False},
                }
            ]
        )

    def run_once(self, *, post_changes: bool = False):
        return discord_listener.serve(
            self.bot,
            channel_ids=["chan"],
            once=True,
            post_changes=post_changes,
            state_path=self.state,
            feed_path=self.feed,
            db_path=self.db,
            md_path=self.md,
            log=lambda _line: None,
        )

    def test_first_read_starts_after_the_latest_message(self) -> None:
        result = self.run_once()

        self.assertEqual(result["last_ids"], {"chan": "1"})
        self.assertEqual(self.bot.sent, [])

    def test_a_new_command_is_answered_once(self) -> None:
        self.run_once()
        self.bot.add("!progress", message_id=2)

        result = self.run_once()

        self.assertEqual(result["commands"], 1)
        self.assertEqual(len(self.bot.sent), 1)
        channel, text = self.bot.sent[0]
        self.assertEqual(channel, "chan")
        self.assertIn("progress report", text)

        second = self.run_once()
        self.assertEqual(second["commands"], 0)
        self.assertEqual(len(self.bot.sent), 1)

    def test_repeated_commands_from_one_user_are_throttled(self) -> None:
        self.run_once()
        self.bot.add("!progress", message_id=2)
        self.bot.add("!nature", message_id=3)

        # A fresh CI container can have a monotonic clock below the cooldown. The first
        # answer must not be suppressed by the implicit zero default; this fake clock makes
        # the regression deterministic instead of depending on host uptime.
        with mock.patch.object(discord_listener.time, "monotonic", return_value=1.0):
            result = discord_listener.serve(
                self.bot,
                channel_ids=["chan"],
                once=True,
                state_path=self.state,
                feed_path=self.feed,
                cooldown=60,
                db_path=self.db,
                md_path=self.md,
                log=lambda _line: None,
            )

        self.assertEqual(result["commands"], 1)
        self.assertEqual(len(self.bot.sent), 1)

    def test_an_old_snapshot_migrates_without_announcing(self) -> None:
        self.state.write_text(
            json.dumps({"channels": {"chan": "1"}, "signature": "old"}),
            encoding="utf-8",
        )

        result = self.run_once(post_changes=True)

        self.assertEqual(result["announcements"], 0)
        self.assertEqual(self.bot.sent, [])
        saved = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertIn("checks", saved["feed"])
        self.assertIn("build_version", saved["feed"])

    def test_a_failed_announcement_is_retried_instead_of_lost(self) -> None:
        self.run_once(post_changes=True)
        changed = sample_feed()
        changed["features"][0]["detail"] = "A wider surface with a new trail bench."
        self.feed.write_text(json.dumps(changed), encoding="utf-8")
        self.bot.fail_sends = 1

        with self.assertRaises(discord_bot.DiscordError):
            self.run_once(post_changes=True)
        self.assertEqual(self.bot.sent, [])

        result = self.run_once(post_changes=True)
        self.assertEqual(result["announcements"], 1)
        self.assertEqual(len(self.bot.sent), 1)
        self.assertIn("new trail bench", self.bot.sent[0][1])

    def test_a_checks_only_change_is_recorded_without_posting(self) -> None:
        self.run_once(post_changes=True)
        changed = sample_feed()
        changed["checks"] = ["A new verification line."]
        self.feed.write_text(json.dumps(changed), encoding="utf-8")

        result = self.run_once(post_changes=True)

        self.assertEqual(result["announcements"], 0)
        self.assertEqual(self.bot.sent, [])

    def test_post_changes_announces_only_after_the_feed_changes(self) -> None:
        first = self.run_once(post_changes=True)
        self.assertEqual(first["announcements"], 0)

        changed = sample_feed()
        changed["nature"][0]["detail"] = "A frozen pond with a new dock."
        self.feed.write_text(json.dumps(changed), encoding="utf-8")

        second = self.run_once(post_changes=True)

        self.assertEqual(second["announcements"], 1)
        self.assertEqual(len(self.bot.sent), 1)
        self.assertIn("progress updated", self.bot.sent[0][1])
        self.assertIn("new dock", self.bot.sent[0][1])

    def test_listen_requires_a_channel(self) -> None:
        with self.assertRaises(ValueError):
            discord_listener.serve(self.bot, channel_ids=[])


class DiscordTransportTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name) / "channels.json"
        self.state.write_text(
            json.dumps({"guild": "1", "category": "2", "channels": {"roblox": "chan-1"}}),
            encoding="utf-8",
        )

    def test_messages_reads_a_channel_with_a_cursor(self) -> None:
        calls: list[tuple[str, str, dict | None]] = []

        def transport(method: str, path: str, payload: dict | None):
            calls.append((method, path, payload))
            return 200, json.dumps([{"id": "9", "content": "hi"}]).encode()

        client = discord_bot.Discord(
            "token", "guild", state_path=self.state, transport=transport
        )
        rows = client.messages("chan-1", after="8", limit=10)

        self.assertEqual(rows[0]["id"], "9")
        self.assertEqual(calls[0][0], "GET")
        self.assertIn("/channels/chan-1/messages?", calls[0][1])
        self.assertIn("after=8", calls[0][1])
        self.assertIn("limit=10", calls[0][1])

    def test_send_text_chunks_long_content(self) -> None:
        calls: list[tuple[str, str, dict | None]] = []

        def transport(method: str, path: str, payload: dict | None):
            calls.append((method, path, payload))
            return 200, json.dumps({"id": f"m{len(calls)}"}).encode()

        client = discord_bot.Discord(
            "token", "guild", state_path=self.state, transport=transport
        )
        result = client.send_text("chan-1", "\n".join("x" * 500 for _ in range(5)))

        self.assertGreater(len(result["message_ids"]), 1)
        self.assertTrue(all(len(call[2]["content"]) <= discord_bot.MESSAGE_LIMIT for call in calls))


if __name__ == "__main__":
    unittest.main()
