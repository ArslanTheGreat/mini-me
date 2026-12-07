"""Discord: channel setup, chunking, threads, alerts, rate limits, relay wiring."""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import discord as discord_cli  # noqa: E402
import overnight  # noqa: E402
from lib import discord_bot, journal  # noqa: E402

TOKEN = "tok-not-a-real-secret"
GUILD = "1234567890"
DEPARTMENTS = sorted(
    json.loads((ROOT / "config" / "shield_rules.json").read_text(encoding="utf-8"))[
        "departments"
    ]
)


class FakeTransport:
    """Records calls and answers like Discord for the endpoints we use."""

    def __init__(self, channels: list[dict] | None = None, responses: list | None = None):
        self.channels = channels or []
        self.calls: list[tuple[str, str, dict | None]] = []
        self.responses = list(responses or [])
        self.counter = 0

    def __call__(self, method: str, path: str, payload: dict | None):
        self.calls.append((method, path, payload))
        if self.responses:
            return self.responses.pop(0)
        self.counter += 1
        if method == "GET" and path.endswith("/channels"):
            return 200, json.dumps(self.channels).encode()
        if method == "POST" and path.endswith("/threads"):
            return 200, json.dumps({"id": f"thread-{self.counter}"}).encode()
        if method == "POST" and path.endswith("/messages"):
            return 200, json.dumps({"id": f"msg-{self.counter}"}).encode()
        if method == "POST" and path.endswith("/channels"):
            return 200, json.dumps({"id": f"chan-{self.counter}"}).encode()
        return 204, b""


def client(transport: FakeTransport, state: Path, **kwargs):
    return discord_bot.Discord(
        TOKEN, GUILD, state_path=state, transport=transport, **kwargs
    )


class ChunkTests(unittest.TestCase):
    def test_short_text_is_one_chunk(self) -> None:
        self.assertEqual(discord_bot.chunk("hello"), ["hello"])

    def test_empty_text_sends_nothing(self) -> None:
        self.assertEqual(discord_bot.chunk("   \n\n"), [])

    def test_chunks_respect_the_limit_and_keep_order(self) -> None:
        text = "\n".join(f"line {index:03d} " + "x" * 60 for index in range(80))
        parts = discord_bot.chunk(text, limit=400)
        self.assertGreater(len(parts), 1)
        for part in parts:
            self.assertLessEqual(len(part), 400)
        self.assertEqual("\n".join(parts).replace("\n", ""), text.replace("\n", ""))

    def test_a_fence_is_closed_and_reopened_across_a_boundary(self) -> None:
        body = "\n".join(f"row {index}" for index in range(60))
        text = f"before\n```lua\n{body}\n```\nafter"
        parts = discord_bot.chunk(text, limit=200)
        self.assertGreater(len(parts), 1)
        for part in parts:
            self.assertEqual(part.count("```") % 2, 0, part)
        joined = "\n".join(parts)
        self.assertIn("```lua", joined)
        self.assertIn("after", joined)

    def test_an_over_long_line_is_sliced_not_dropped(self) -> None:
        parts = discord_bot.chunk("y" * 500, limit=200)
        self.assertEqual("".join(parts), "y" * 500)


class SetupTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name) / "discord" / "channels.json"

    def test_setup_creates_the_category_and_every_department_channel(self) -> None:
        transport = FakeTransport()
        mapping = client(transport, self.state).setup()

        self.assertEqual(mapping["guild"], GUILD)
        self.assertEqual(sorted(mapping["channels"]), DEPARTMENTS)
        created = [payload for method, path, payload in transport.calls if method == "POST"]
        names = [payload["name"] for payload in created]
        self.assertEqual(names[0], "Lead HQ")
        self.assertEqual(sorted(names[1:]), DEPARTMENTS)
        self.assertEqual(created[0]["type"], 4)
        for payload in created[1:]:
            self.assertEqual(payload["type"], 0)
            self.assertEqual(payload["parent_id"], mapping["category"])
            self.assertIn("Lead Agent", payload["topic"])

        saved = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertEqual(saved["channels"], mapping["channels"])
        self.assertIn("updated_at", saved)

    def test_second_setup_reuses_channels_instead_of_duplicating(self) -> None:
        first = client(FakeTransport(), self.state).setup()
        existing = [
            {"id": first["category"], "name": "Lead HQ", "type": 4},
            *[
                {
                    "id": channel,
                    "name": department,
                    "type": 0,
                    "parent_id": first["category"],
                }
                for department, channel in first["channels"].items()
            ],
        ]
        transport = FakeTransport(channels=existing)
        mapping = client(transport, self.state).setup()

        self.assertEqual(mapping["channels"], first["channels"])
        self.assertFalse(
            [call for call in transport.calls if call[0] == "POST"], "created duplicates"
        )


class PostingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.state = self.base / "channels.json"
        self.state.write_text(
            json.dumps(
                {"guild": GUILD, "category": "cat", "channels": {"roblox": "chan-roblox"}}
            ),
            encoding="utf-8",
        )

    def test_post_chunks_in_order(self) -> None:
        transport = FakeTransport()
        text = "\n".join(f"event {index:03d}" + "z" * 80 for index in range(100))
        result = client(transport, self.state).post_text("roblox", text)

        sent = [
            payload["content"]
            for method, path, payload in transport.calls
            if path.endswith("/messages")
        ]
        self.assertGreater(len(sent), 1)
        self.assertTrue(all(len(part) <= 1900 for part in sent))
        self.assertTrue(all(path.endswith("/channels/chan-roblox/messages")
                            for method, path, _ in transport.calls))
        self.assertEqual(len(result["message_ids"]), len(sent))

    def test_digest_thread_is_named_for_the_work_not_the_run_id(self) -> None:
        digest = self.base / "run.md"
        digest.write_text(
            "# Overnight digest — 20261207T010000Z-demo\n\n"
            "- Department: `roblox`\n"
            "- Initiative: `initiatives/hidden-gems.md`\n\n"
            "| Task | Tier | Status |\n| --- | --- | --- |\n"
            "| t01 Write the map details | tier1 | done |\n",
            encoding="utf-8",
        )
        transport = FakeTransport()

        result = client(transport, self.state).post_digest(
            digest, department="roblox", thread=True
        )

        thread_calls = [call for call in transport.calls if call[1].endswith("/threads")]
        self.assertEqual(len(thread_calls), 1)
        self.assertRegex(
            thread_calls[0][2]["name"],
            r"^Hidden Gems — the map details · \d{2}:\d{2}:\d{2} UTC$",
        )
        self.assertEqual(thread_calls[0][2]["type"], 11)
        self.assertEqual(result["thread_id"], "thread-1")
        self.assertEqual(result["thread_name"], thread_calls[0][2]["name"])
        self.assertTrue(
            all(
                path.endswith("/channels/thread-1/messages")
                for method, path, _ in transport.calls
                if path.endswith("/messages")
            )
        )

    def test_an_explicit_thread_name_overrides_the_derived_one(self) -> None:
        digest = self.base / "run.md"
        digest.write_text("# Pipeline report — hidden-gems\n", encoding="utf-8")
        transport = FakeTransport()

        client(transport, self.state).post_digest(
            digest, department="roblox", thread=True, name="Release review"
        )

        thread_calls = [call for call in transport.calls if call[1].endswith("/threads")]
        self.assertEqual(thread_calls[0][2]["name"], "Release review")

    def test_a_name_without_a_thread_is_refused_not_ignored(self) -> None:
        digest = self.base / "run.md"
        digest.write_text("# digest\n", encoding="utf-8")
        transport = FakeTransport()

        with self.assertRaises(discord_bot.DiscordError):
            client(transport, self.state).post_digest(
                digest, department="roblox", name="Solo name"
            )

        self.assertFalse([call for call in transport.calls if call[1].endswith("/threads")])

    def test_digest_without_the_thread_flag_posts_into_the_channel(self) -> None:
        digest = self.base / "run.md"
        digest.write_text("# digest\n", encoding="utf-8")
        transport = FakeTransport()

        result = client(transport, self.state).post_digest(digest, department="roblox")

        self.assertIsNone(result["thread_id"])
        self.assertIsNone(result["thread_name"])
        self.assertFalse([call for call in transport.calls if call[1].endswith("/threads")])

    def test_open_thread_creates_one_named_thread_in_the_channel(self) -> None:
        transport = FakeTransport()

        thread_id = client(transport, self.state).open_thread(
            "roblox", "20261207T010000Z-demo"
        )

        thread_calls = [call for call in transport.calls if call[1].endswith("/threads")]
        self.assertEqual(len(thread_calls), 1)
        self.assertEqual(thread_calls[0][1], "/channels/chan-roblox/threads")
        self.assertEqual(thread_calls[0][2]["name"], "20261207T010000Z-demo")
        self.assertEqual(thread_id, "thread-1")

    def test_alert_and_text_go_into_the_given_thread(self) -> None:
        transport = FakeTransport()
        bot = client(transport, self.state)

        bot.alert("roblox", "cap hit", kind="halt", thread_id="thread-9")
        bot.post_text("roblox", "# report", thread_id="thread-9")

        paths = [path for _, path, _ in transport.calls]
        self.assertEqual(
            paths, ["/channels/thread-9/messages", "/channels/thread-9/messages"]
        )

    def test_media_is_uploaded_as_multipart_into_the_thread(self) -> None:
        frame = self.base / "01-spawn.png"
        frame.write_bytes(b"\x89PNG\r\n\x1a\n-frame")
        transport = FakeTransport()

        result = client(transport, self.state).post_media(
            "roblox", [frame], caption="spawn", thread_id="thread-9"
        )

        method, path, payload = transport.calls[0]
        self.assertEqual((method, path), ("POST", "/channels/thread-9/messages"))
        self.assertIsInstance(payload, discord_bot.Upload)
        body = payload.body.decode("utf-8", "replace")
        self.assertIn('name="content"', body)
        self.assertIn("spawn", body)
        self.assertIn('filename="01-spawn.png"', body)
        self.assertIn("image/png", body)
        self.assertEqual(result["posted"], ["01-spawn.png"])
        self.assertEqual(result["skipped"], [])

    def test_oversized_and_missing_media_are_skipped_not_fatal(self) -> None:
        frame = self.base / "big.png"
        frame.write_bytes(b"x" * 20)
        transport = FakeTransport()

        with mock.patch.object(discord_bot, "UPLOAD_LIMIT", 10):
            result = client(transport, self.state).post_media(
                "roblox",
                [frame, self.base / "gone.png"],
                caption="captures",
                thread_id="thread-9",
            )

        # Nothing is attachable, so the caption still goes out as plain text.
        self.assertEqual(len(transport.calls), 1)
        self.assertIsInstance(transport.calls[0][2], dict)
        self.assertEqual(result["posted"], [])
        self.assertEqual(len(result["skipped"]), 2)
        self.assertIn("big.png", result["skipped"][0])

    def test_alert_kinds_carry_a_prefix(self) -> None:
        transport = FakeTransport()
        client(transport, self.state).alert("roblox", "cap hit", kind="spend")
        content = [payload["content"] for _, path, payload in transport.calls][0]
        self.assertTrue(content.startswith(discord_bot.ALERT_PREFIXES["spend"]))
        self.assertIn("cap hit", content)

    def test_unknown_department_is_refused(self) -> None:
        with self.assertRaises(discord_bot.DiscordError):
            client(FakeTransport(), self.state).post_text("nope", "hi")

    def test_missing_channel_points_at_setup(self) -> None:
        transport = FakeTransport()
        with self.assertRaises(discord_bot.DiscordError) as ctx:
            client(transport, self.state).post_text("ai-videos", "hi")
        self.assertIn("setup", str(ctx.exception))


class SafetyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name) / "channels.json"

    def test_missing_credentials_raise_unless_dry_run(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            for name in (discord_bot.TOKEN_ENV, discord_bot.GUILD_ENV):
                os.environ.pop(name, None)
            with self.assertRaises(discord_bot.DiscordError):
                discord_bot.Discord(transport=FakeTransport(), state_path=self.state)
            dry = discord_bot.Discord(dry_run=True, state_path=self.state)
            self.assertEqual(dry.channel_for("roblox"), "dry-roblox")

    def test_dry_run_sends_nothing_and_plans_named_channels(self) -> None:
        transport = FakeTransport()
        dry = discord_bot.Discord(
            dry_run=True, state_path=self.state, transport=transport
        )
        mapping = dry.setup()

        self.assertEqual(transport.calls, [])
        self.assertEqual(sorted(mapping["channels"]), DEPARTMENTS)
        planned = [item["payload"]["name"] for item in dry.planned if item.get("payload")]
        self.assertIn("Lead HQ", planned)
        self.assertIn("roblox", planned)

    def test_rate_limit_is_retried_once_then_succeeds(self) -> None:
        slept: list[float] = []
        transport = FakeTransport(
            responses=[
                (429, json.dumps({"retry_after": 0.25, "message": "slow down"}).encode()),
                (200, json.dumps({"id": "chan-1"}).encode()),
            ]
        )
        client_ = discord_bot.Discord(
            TOKEN, GUILD, state_path=self.state, transport=transport, sleep=slept.append
        )
        result = client_.send("chan-1", "hello")

        self.assertEqual(result["id"], "chan-1")
        self.assertEqual(slept, [0.25])
        self.assertEqual(len(transport.calls), 2)

    def test_rate_limit_gives_up_after_the_retry_budget(self) -> None:
        transport = FakeTransport(
            responses=[(429, json.dumps({"retry_after": 0}).encode())] * 3
        )
        client_ = discord_bot.Discord(
            TOKEN,
            GUILD,
            state_path=self.state,
            transport=transport,
            sleep=lambda _: None,
            max_retries=3,
        )
        with self.assertRaises(discord_bot.DiscordError):
            client_.send("chan-1", "hello")
        self.assertEqual(len(transport.calls), 3)

    def test_errors_never_contain_the_token(self) -> None:
        transport = FakeTransport(
            responses=[(401, json.dumps({"message": "401: Unauthorized"}).encode())]
        )
        client_ = discord_bot.Discord(
            TOKEN, GUILD, state_path=self.state, transport=transport
        )
        with self.assertRaises(discord_bot.DiscordError) as ctx:
            client_.send("chan-1", "hello")
        message = str(ctx.exception)
        self.assertIn("401", message)
        self.assertIn("Unauthorized", message)
        self.assertNotIn(TOKEN, message)
        self.assertNotIn("Bot ", message)


class RelayTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.db = self.base / "ledger.db"
        self.md = self.base / "log.md"
        journal.init(self.db, self.md)
        self.digest = self.base / "digest.md"
        self.digest.write_text("# digest\n\n- status: complete\n", encoding="utf-8")

    def runner(self, discord=None):
        return overnight.Runner(
            overnight.Initiative(path="x.md", department="roblox", brief="b"),
            dry_run=True,
            notify=False,
            db_path=self.db,
            md_path=self.md,
            halt_dir=self.base / "halted",
            state_dir=self.base / "runs",
            artifact_dir=self.base / "artifacts",
            digest_dir=self.base / "digests",
            discord=discord,
        )

    def kinds(self) -> list[str]:
        return [row["kind"] for row in journal.tail(20, self.db)]

    def test_a_fake_client_posts_the_digest_into_the_run_thread(self) -> None:
        class FakeClient:
            def __init__(self) -> None:
                self.calls: list[tuple] = []

            def post_digest(self, path, *, department, thread=False, name=None):
                self.calls.append((str(path), department, thread, name))
                return {
                    "channel_id": "c",
                    "thread_id": "t-1",
                    "thread_name": "Hidden Gems — map details · 05:50:18 UTC",
                    "message_ids": ["m1"],
                }

        fake = FakeClient()
        runner = self.runner(discord=fake)
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("LEAD_DISCORD_WEBHOOK", None)
            runner._relay(self.digest)

        self.assertEqual(fake.calls[0][1:], ("roblox", True, None))
        self.assertIn("digest_relayed", self.kinds())
        conn = journal.connect(self.db)
        try:
            row = conn.execute(
                "SELECT payload FROM events WHERE kind = 'digest_relayed' ORDER BY id DESC"
            ).fetchone()
        finally:
            conn.close()
        payload = json.loads(row["payload"])
        self.assertEqual(payload["channel"], "discord")
        self.assertEqual(payload["thread_id"], "t-1")
        self.assertEqual(payload["messages"], 1)

    def test_a_discord_failure_is_journaled_and_never_raised(self) -> None:
        class BrokenClient:
            def post_digest(self, *args, **kwargs):
                raise discord_bot.DiscordError("HTTP 500")

        runner = self.runner(discord=BrokenClient())
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("LEAD_DISCORD_WEBHOOK", None)
            runner._relay(self.digest)
        self.assertIn("digest_relay_failed", self.kinds())

    def test_unconfigured_bot_stays_silent(self) -> None:
        runner = self.runner(discord=None)
        with mock.patch.dict(os.environ, {}, clear=False):
            for name in ("LEAD_DISCORD_WEBHOOK", discord_bot.TOKEN_ENV, discord_bot.GUILD_ENV):
                os.environ.pop(name, None)
            runner._relay(self.digest)
        kinds = self.kinds()
        self.assertNotIn("digest_relayed", kinds)
        self.assertNotIn("digest_relay_failed", kinds)


class CliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name) / "channels.json"

    def run_cli(self, argv: list[str]) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = discord_cli.main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_dry_run_setup_needs_no_token(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            for name in (discord_bot.TOKEN_ENV, discord_bot.GUILD_ENV):
                os.environ.pop(name, None)
            code, out, _ = self.run_cli(["--state", str(self.state), "--dry-run", "setup"])
        self.assertEqual(code, 0)
        self.assertIn("Lead HQ", out)
        self.assertIn("plan: POST", out)
        self.assertFalse(self.state.exists(), "dry run wrote local state")

    def test_post_digest_thread_name_is_derived_from_the_digest(self) -> None:
        self.state.write_text(
            json.dumps(
                {
                    "guild": GUILD,
                    "category": "cat",
                    "channels": {"roblox": "chan-roblox"},
                }
            ),
            encoding="utf-8",
        )
        digest = Path(self.tmp.name) / "digest.md"
        digest.write_text(
            "# Overnight digest — 20261207T010000Z-hidden-gems\n\n"
            "- Initiative: `initiatives/hidden-gems.md`\n\n"
            "| Task | Tier |\n| --- | --- |\n"
            "| t01 Set up the map details | tier1 |\n",
            encoding="utf-8",
        )

        with mock.patch.dict(os.environ, {}, clear=False):
            for name in (discord_bot.TOKEN_ENV, discord_bot.GUILD_ENV):
                os.environ.pop(name, None)
            code, out, err = self.run_cli(
                [
                    "--state",
                    str(self.state),
                    "--dry-run",
                    "post-digest",
                    str(digest),
                    "--department",
                    "roblox",
                    "--thread",
                ]
            )

        self.assertEqual(code, 0, err)
        self.assertRegex(out, r"\(Hidden Gems — the map details · \d{2}:\d{2}:\d{2} UTC\)")

    def test_name_without_thread_is_a_usage_error(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            self.run_cli(
                [
                    "--dry-run",
                    "post-digest",
                    "missing.md",
                    "--department",
                    "roblox",
                    "--name",
                    "Solo name",
                ]
            )

        self.assertEqual(raised.exception.code, 2)

    def test_missing_token_exits_three(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            for name in (discord_bot.TOKEN_ENV, discord_bot.GUILD_ENV):
                os.environ.pop(name, None)
            code, _, err = self.run_cli(
                ["--state", str(self.state), "post", "--department", "roblox", "--text", "hi"]
            )
        self.assertEqual(code, 3)
        self.assertIn(discord_bot.TOKEN_ENV, err)


if __name__ == "__main__":
    unittest.main()
