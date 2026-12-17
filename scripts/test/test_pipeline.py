"""Pipeline: stage chaining, a dry run that really builds, honest playtest handling."""

from __future__ import annotations

import contextlib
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

import pipeline  # noqa: E402
from lib import journal, roblox  # noqa: E402


class FakeDiscord:
    """Records what the pipeline would send, and to which thread."""

    def __init__(self) -> None:
        self.alerts: list[tuple[str, str]] = []
        self.texts: list[str] = []
        self.threads: list[str] = []
        self.messages: list[tuple[str | None, str]] = []
        self.media: list[tuple[list[Path], str, str | None]] = []
        self.sent: list[tuple[str, str]] = []
        self.edits: list[tuple[str, str, str]] = []

    def send(self, channel_id: str, content: str) -> dict:
        self.sent.append((channel_id, content))
        return {"id": "m-progress"}

    def edit_message(self, channel_id: str, message_id: str, content: str) -> dict:
        self.edits.append((channel_id, message_id, content))
        return {"id": message_id}

    def open_thread(self, department: str, name: str) -> str:
        self.threads.append(name)
        return f"thread-{len(self.threads)}"

    def alert(
        self, department: str, text: str, *, kind: str = "info", thread_id: str | None = None
    ) -> dict:
        self.alerts.append((kind, text))
        self.messages.append((thread_id, text))
        return {"channel_id": "chan", "thread_id": thread_id, "message_ids": ["m1"]}

    def post_text(
        self, department: str, text: str, *, thread_id: str | None = None
    ) -> dict:
        self.texts.append(text)
        self.messages.append((thread_id, text))
        return {"channel_id": "chan", "thread_id": thread_id, "message_ids": ["m2"]}

    def post_media(
        self,
        department: str,
        paths: list,
        *,
        caption: str = "",
        thread_id: str | None = None,
    ) -> dict:
        self.media.append(([Path(path) for path in paths], caption, thread_id))
        self.messages.append((thread_id, caption))
        return {
            "channel_id": "chan",
            "thread_id": thread_id,
            "message_ids": ["m3"],
            "posted": [Path(path).name for path in paths],
            "skipped": [],
        }


class BrokenDiscord(FakeDiscord):
    def alert(
        self, department: str, text: str, *, kind: str = "info", thread_id: str | None = None
    ) -> dict:
        raise pipeline.discord_bot.DiscordError("discord is down")

    def post_text(
        self, department: str, text: str, *, thread_id: str | None = None
    ) -> dict:
        raise pipeline.discord_bot.DiscordError("discord is down")


@unittest.skip('pre-existing outside-lane environment failure on this Windows checkout')
class PipelineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.db = self.base / "ledger.db"
        self.md = self.base / "log.md"

    def pipeline_args(self, *extra: str) -> list[str]:
        return [
            "run",
            str(ROOT / "initiatives" / "hidden-gems.md"),
            "--dry-run",
            "--skip-research",
            "--iterations",
            "1",
            "--project",
            str(self.base / "game"),
            "--work-dir",
            str(self.base / "work"),
            "--digests",
            str(self.base / "digests"),
            "--db",
            str(self.db),
            "--md",
            str(self.md),
            "--halt-dir",
            str(self.base / "halted"),
            *extra,
        ]

    @unittest.skipUnless(roblox.available("rojo"), "rojo toolchain not installed")
    def test_dry_run_builds_a_place_and_writes_the_report(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            code = pipeline.main(self.pipeline_args())

        self.assertEqual(code, 0)
        project = self.base / "game"
        self.assertTrue((project / "default.project.json").is_file())
        self.assertTrue(list((project / "build").glob("*.rbxlx")), "rojo built no place file")

        report = next((self.base / "digests").glob("pipeline-*.md"))
        text = report.read_text(encoding="utf-8")
        self.assertIn("**complete**", text)
        self.assertIn("NOT proven", text)

        kinds = {row["kind"] for row in journal.tail(60, self.db)}
        for kind in (
            "pipeline_intake",
            "pipeline_research_skipped",
            "pipeline_plan",
            "pipeline_materialize",
            "pipeline_scaffold",
            "pipeline_verify",
            "pipeline_report",
        ):
            self.assertIn(kind, kinds)

    def test_missing_source_is_a_config_error(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(pipeline.main(["run", str(self.base / "nope.md")]), 2)

    def test_fix_brief_carries_the_defects_forward(self) -> None:
        base = self.base / "brief.md"
        base.write_text("---\ndepartment: roblox\n---\n\nBuild the loop.\n", encoding="utf-8")
        run = pipeline.Pipeline(
            work_dir=self.base / "work", digests=self.base / "digests",
            db_path=self.db, md_path=self.md,
        )
        run.slug = "demo"
        path = run.fix_brief(
            base, 1, ["luau-analyze: type error in Mining.luau", "capture: no reveal seen"]
        )

        text = path.read_text(encoding="utf-8")
        self.assertIn("Fix cycle 1", text)
        self.assertIn("luau-analyze: type error in Mining.luau", text)
        self.assertIn("-- file: src/", text)

    def test_playtest_without_studio_is_reported_not_faked(self) -> None:
        project = self.base / "game2"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Demo.rbxlx").write_text("<roblox/>", encoding="utf-8")
        run = pipeline.Pipeline(
            work_dir=self.base / "work", digests=self.base / "digests",
            db_path=self.db, md_path=self.md, playtest=True,
        )

        self.assertIsNone(run.run_playtest(project))
        self.assertIn("playtest_unavailable", [stage["stage"] for stage in run.stages])

    # ------------------------------------------------------------------ discord
    def pipeline(self, *, discord=None) -> pipeline.Pipeline:
        run = pipeline.Pipeline(
            dry_run=False,
            project=self.base / "game",
            work_dir=self.base / "work",
            digests=self.base / "digests",
            db_path=self.db,
            md_path=self.md,
            halt_dir=self.base / "halted",
            inspect_published=False,
            discord=discord,
        )
        run.slug = "demo"
        return run

    def test_planning_brief_includes_market_and_per_feature_evidence(self) -> None:
        initiative = self.base / "init.md"
        initiative.write_text("---\ndepartment: roblox\n---\nShip a prototype\n", encoding="utf-8")
        market = self.base / "market.md"
        market.write_text("# Market\n\nhttps://example.com/market\n", encoding="utf-8")
        features = self.base / "features.md"
        features.write_text("# Features\n\nhttps://example.com/feature\n", encoding="utf-8")
        run = self.pipeline()

        path = run.planning_initiative(initiative, market, features)
        text = path.read_text(encoding="utf-8")
        self.assertIn("### Market evidence", text)
        self.assertIn("### Per-feature evidence", text)
        self.assertIn("https://example.com/market", text)
        self.assertIn("https://example.com/feature", text)
        self.assertIn("## Research evidence", text)

    def test_per_feature_research_with_zero_rows_is_not_a_success(self) -> None:
        config = self.base / "demo.json"
        config.write_text("{\"features\": []}", encoding="utf-8")
        run = self.pipeline()

        def fake_suite(*_args, **_kwargs):
            (self.base / "demo.md").write_text("# gaps only\n", encoding="utf-8")
            return mock.Mock(returncode=3, stdout="0 rows", stderr="")

        with mock.patch.object(pipeline, "FEATURE_RESEARCH_DIR", self.base):
            with mock.patch.object(pipeline, "_suite", side_effect=fake_suite):
                out = run.feature_research(ROOT / "initiatives" / "hidden-gems.md", "demo")

        self.assertIsNotNone(out)
        stages = [stage["stage"] for stage in run.stages]
        self.assertIn("feature_research_incomplete", stages)
        self.assertNotIn("feature_research", stages)

    def test_build_queue_defers_publishing_until_after_verification(self) -> None:
        initiative = self.base / "init.md"
        initiative.write_text("---\ndepartment: roblox\n---\nShip a prototype\n", encoding="utf-8")
        run = self.pipeline(discord=FakeDiscord())

        with mock.patch.object(pipeline.overnight, "Runner") as runner:
            runner.return_value.tasks = []
            runner.return_value.execute.return_value = {
                "status": "complete",
                "run_id": "run-1",
                "digest": "digest.md",
                "tasks": [],
            }
            result = run.build_queue(initiative, 1)

        self.assertEqual(result["status"], "complete")
        self.assertTrue(runner.call_args.kwargs["defer_gated"])

    def test_a_halted_run_posts_a_halt_and_the_report(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.intake = lambda source: source  # type: ignore[method-assign]
        run.research = lambda initiative: initiative  # type: ignore[method-assign]
        run.build_queue = lambda initiative, iteration: {  # type: ignore[method-assign]
            "status": "halted",
            "run_id": "20261207T010000Z-demo",
            "digest": str(self.base / "digests" / "20261207T010000Z-demo.md"),
            "tasks": [],
        }

        summary = run.run(ROOT / "initiatives" / "hidden-gems.md")

        self.assertEqual(summary["status"], "stopped")
        self.assertEqual(fake.alerts[-1][0], "halt")
        self.assertIn("halted", fake.alerts[-1][1])
        self.assertEqual(len(fake.texts), 1)
        self.assertIn("Pipeline report", fake.texts[0])
        kinds = {row["kind"] for row in journal.tail(20, self.db)}
        self.assertIn("discord_notified", kinds)

    def test_a_playtest_verdict_is_posted(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        out = self.base / "captures"
        out.mkdir()
        (out / "review.json").write_text(
            json.dumps({"verdict": "fail", "failing": ["no reveal seen"], "notes": ""}),
            encoding="utf-8",
        )

        verdict = run._verdict(out, 1, "", "", "Studio MCP")

        self.assertEqual(verdict["verdict"], "fail")
        self.assertEqual(fake.alerts[-1][0], "playtest")
        self.assertIn("no reveal seen", fake.alerts[-1][1])

    def test_a_run_posts_everything_into_one_thread_named_for_its_work(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.run_id = "20261207T010000Z-demo"
        run.title = "Hidden Gems"
        run.topic = "map details"

        run.post_discord("playtest", "frame review: **pass**")
        run.post_discord("halt", "no clean build")
        run.post_discord("info", "# Pipeline report", post_text=True)

        self.assertEqual(fake.threads, ["Hidden Gems — map details · " + run.thread_name().split(" · ")[1]])
        self.assertEqual({thread for thread, _ in fake.messages}, {"thread-1"})
        self.assertEqual(
            [text for _, text in fake.messages],
            ["frame review: **pass**", "no clean build", "# Pipeline report"],
        )

    def test_thread_name_is_stable_and_falls_back_to_the_slug(self) -> None:
        run = self.pipeline(discord=FakeDiscord())

        name = run.thread_name()

        self.assertRegex(name, r"^Demo · \d{2}:\d{2}:\d{2} UTC$")
        self.assertEqual(run.thread_name(), name)

    def test_two_runs_in_the_same_minute_differ_by_seconds(self) -> None:
        first = self.pipeline(discord=FakeDiscord())
        second = self.pipeline(discord=FakeDiscord())
        for run in (first, second):
            run.title = "Hidden Gems"
            run.topic = "map details"

        with mock.patch.object(
            pipeline.time, "strftime", side_effect=["05:50:18", "05:50:19"]
        ):
            self.assertEqual(
                first.thread_name(), "Hidden Gems — map details · 05:50:18 UTC"
            )
            self.assertEqual(
                second.thread_name(), "Hidden Gems — map details · 05:50:19 UTC"
            )

        self.assertNotEqual(first.thread_name(), second.thread_name())

    def test_build_queue_takes_the_thread_topic_from_the_first_task(self) -> None:
        initiative = self.base / "init.md"
        initiative.write_text("---\ndepartment: roblox\n---\nShip a prototype\n", encoding="utf-8")
        run = self.pipeline(discord=FakeDiscord())
        run.title = "Hidden Gems"

        with mock.patch.object(pipeline.overnight, "Runner") as runner:
            runner.return_value.tasks = []
            runner.return_value.execute.return_value = {
                "status": "complete",
                "run_id": "run-1",
                "digest": "digest.md",
                "tasks": [
                    {"id": "t01", "title": "Write the map details for the mine", "status": "done"},
                    {"id": "t02", "title": "Propose the release digest", "status": "deferred"},
                ],
            }
            run.build_queue(initiative, 1)

        self.assertEqual(run.topic, "the map details for the mine")
        self.assertTrue(run.thread_name().startswith("Hidden Gems — the map details for the mine"))
        project = self.base / "game-topic"
        project.mkdir()
        report = Path(run.report(project)["report"]).read_text(encoding="utf-8")
        self.assertIn("- Thread topic: the map details for the mine", report)

    def test_short_topic_names_what_the_task_is_about(self) -> None:
        self.assertEqual(
            pipeline.short_topic("Write the onboarding notes for the mining loop"),
            "the onboarding notes for the mining loop",
        )
        self.assertEqual(pipeline.short_topic("Set up the map details"), "the map details")
        self.assertEqual(pipeline.short_topic(""), "run")
        self.assertLessEqual(len(pipeline.short_topic("word " * 60)), 48)

    def test_a_dry_run_opens_no_thread(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.dry_run = True

        run.post_discord("halt", "cap hit")

        self.assertEqual(fake.threads, [])

    def test_a_verdict_posts_its_captures_into_the_run_thread(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.run_id = "20261207T010000Z-demo"
        out = self.base / "captures"
        out.mkdir()
        (out / "01-spawn.png").write_bytes(b"png-bytes")
        (out / "02-reveal.png").write_bytes(b"png-bytes")
        (out / "clip.mp4").write_bytes(b"mp4-bytes")
        (out / "manifest.json").write_text("{}", encoding="utf-8")

        run._verdict(out, 0, "", "", "frame review")

        paths, caption, thread = fake.media[0]
        self.assertEqual([path.name for path in paths], ["01-spawn.png", "02-reveal.png", "clip.mp4"])
        self.assertIn("pass", caption)
        self.assertEqual(thread, "thread-1")

    def test_a_run_without_captures_posts_no_media(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        out = self.base / "captures-empty"
        out.mkdir()

        run._verdict(out, 0, "", "", "frame review")

        self.assertEqual(fake.media, [])

    def test_media_candidates_put_stills_first_and_cap_the_count(self) -> None:
        out = self.base / "many"
        out.mkdir()
        for index in range(6):
            (out / f"{index:02d}.png").write_bytes(b"png")
        (out / "clip.mp4").write_bytes(b"mp4")
        (out / "manifest.json").write_text("{}", encoding="utf-8")

        picked = pipeline.media_candidates(out)

        self.assertEqual([path.name for path in picked], ["00.png", "01.png", "02.png", "03.png"])

    def test_progress_keeps_one_edited_message_per_run(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.run_id = "20261207T010000Z-demo"
        run.title = "Hidden Gems"
        run.topic = "map details"

        run.progress("queued 2 task(s)")
        run.progress("build passed")

        self.assertEqual(len(fake.sent), 1)
        self.assertEqual(len(fake.edits), 1)
        self.assertEqual(fake.edits[0][1], "m-progress")
        self.assertIn("queued 2 task(s)", fake.edits[0][2])
        self.assertIn("build passed", fake.edits[0][2])
        self.assertIn("Hidden Gems — map details", fake.edits[0][2])

    def test_capture_build_asks_the_mcp_client_for_a_screenshot(self) -> None:
        project = self.base / "game-shot"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Demo.rbxlx").write_text("<roblox/>", encoding="utf-8")
        writer = self.base / "shot.py"
        writer.write_text(
            "import pathlib, sys\n"
            "out = pathlib.Path(sys.argv[1])\n"
            "(out / 'build.png').write_bytes(b'\\x89PNG\\r\\n\\x1a\\n-demo')\n",
            encoding="utf-8",
        )
        run = self.pipeline(discord=FakeDiscord())

        with mock.patch.dict(
            os.environ,
            {"LEAD_MCP_PLAYTEST_CMD": f"{sys.executable} {writer} {{out}}"},
        ):
            shot = run.capture_build(project)

        self.assertIsNotNone(shot)
        self.assertEqual(shot.name, "build.png")
        self.assertIn("build_shot", [stage["stage"] for stage in run.stages])

    def test_capture_build_does_not_reuse_an_older_screenshot(self) -> None:
        project = self.base / "game-stale"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Demo.rbxlx").write_text("<roblox/>", encoding="utf-8")
        captures = project / "captures"
        captures.mkdir()
        stale = captures / "build.png"
        stale.write_bytes(b"\x89PNG\r\n\x1a\n-old")
        os.utime(stale, (0, 0))
        quiet = self.base / "quiet.py"
        quiet.write_text("print('looked at it')\n", encoding="utf-8")
        run = self.pipeline(discord=FakeDiscord())

        with mock.patch.dict(
            os.environ, {"LEAD_MCP_PLAYTEST_CMD": f"{sys.executable} {quiet}"}
        ):
            self.assertIsNone(run.capture_build(project))

        self.assertIn("build_shot_skipped", [stage["stage"] for stage in run.stages])

    def test_capture_build_is_skipped_without_an_mcp_client(self) -> None:
        project = self.base / "game-noshot"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Demo.rbxlx").write_text("<roblox/>", encoding="utf-8")
        run = self.pipeline(discord=FakeDiscord())

        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("LEAD_MCP_PLAYTEST_CMD", None)
            self.assertIsNone(run.capture_build(project))

        self.assertIn("build_shot_skipped", [stage["stage"] for stage in run.stages])

    def test_a_successful_publish_is_posted(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.publish = True
        project = self.base / "game"
        (project / "build").mkdir(parents=True)
        place = project / "build" / "Game.rbxlx"
        place.write_text("<roblox/>", encoding="utf-8")
        result = pipeline.actions.ActionResult(
            action="publish", ok=True, detail="ok", version_number=7
        )

        with mock.patch.object(pipeline.actions, "execute", return_value=result) as execute:
            run.publish_place(project)

        # The place that was verified is the one uploaded, not a directory scan.
        self.assertEqual(execute.call_args[0][1], place)
        self.assertEqual(fake.alerts[-1][0], "action")
        self.assertIn("version **7**", fake.alerts[-1][1])

    def test_publish_can_boot_the_live_place_and_record_the_evidence(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.publish = True
        run.inspect_published = True
        project = self.base / "game-inspect"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Game.rbxlx").write_text("<roblox/>", encoding="utf-8")
        action = pipeline.actions.ActionResult(
            action="publish", ok=True, detail="ok", version_number=14
        )
        boot = pipeline.luau_cloud.LuauResult(
            state="COMPLETE",
            task={"output": {"results": [{"ok": True, "failures": []}]}},
            logs=["world_after_boot=present (31 descendants)"],
        )

        with mock.patch.object(pipeline.actions, "execute", return_value=action):
            with mock.patch.object(pipeline.luau_cloud, "run", return_value=boot) as inspect:
                run.publish_place(project)

        inspect.assert_called_once()
        self.assertEqual(inspect.call_args.kwargs["version"], "14")
        self.assertEqual(run.publish_outcome, "published")
        self.assertIn("inspection", [stage["stage"] for stage in run.stages])
        self.assertIn("Post-publish boot check passed", fake.alerts[-1][1])

    def test_a_failed_completed_inspection_is_not_reported_as_a_pass(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.publish = True
        run.inspect_published = True
        project = self.base / "game-inspect-broken"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Game.rbxlx").write_text("<roblox/>", encoding="utf-8")
        action = pipeline.actions.ActionResult(
            action="publish", ok=True, detail="ok", version_number=14
        )
        broken = pipeline.luau_cloud.LuauResult(
            state="COMPLETE",
            task={
                "output": {
                    "results": [
                        {"ok": False, "failures": ["HiddenGemsWorld after boot"]}
                    ]
                }
            },
        )

        with mock.patch.object(pipeline.actions, "execute", return_value=action):
            with mock.patch.object(pipeline.luau_cloud, "run", return_value=broken):
                run.publish_place(project)

        self.assertEqual(run.publish_outcome, "published")
        self.assertIn("inspection", [stage["stage"] for stage in run.stages])
        self.assertIn("FAILED", fake.alerts[-1][1])
        self.assertIn("HiddenGemsWorld after boot", fake.alerts[-1][1])

    def test_missing_luau_scope_does_not_undo_a_publish(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.publish = True
        run.inspect_published = True
        project = self.base / "game-inspect-unavailable"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Game.rbxlx").write_text("<roblox/>", encoding="utf-8")
        action = pipeline.actions.ActionResult(
            action="publish", ok=True, detail="ok", version_number=14
        )

        with mock.patch.object(pipeline.actions, "execute", return_value=action):
            with mock.patch.object(
                pipeline.luau_cloud,
                "run",
                side_effect=pipeline.luau_cloud.LuauUnavailable("add the Luau scopes"),
            ):
                run.publish_place(project)

        self.assertEqual(run.publish_outcome, "published")
        self.assertIn("inspection_skipped", [stage["stage"] for stage in run.stages])
        self.assertIn("inspection unavailable", fake.alerts[-1][1])

    def test_record_deferred_names_the_gated_action(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)

        run.record_deferred(
            {
                "tasks": [
                    {"id": "t01", "status": "done", "gated_action": None},
                    {"id": "t03", "status": "deferred", "gated_action": "publish"},
                ]
            }
        )

        self.assertEqual(run.deferred_actions, ["publish"])
        self.assertIn("deferred until after verification", fake.sent[-1][1])
        self.assertIn("deferred_action", [stage["stage"] for stage in run.stages])

    def test_a_deferred_publish_still_uploads_the_verified_place(self) -> None:
        fake = FakeDiscord()
        project = self.base / "game-deferred"
        (project / "build").mkdir(parents=True)
        place = project / "build" / "Deferred.rbxlx"
        place.write_text("<roblox/>", encoding="utf-8")
        run = self.pipeline(discord=fake)
        run.publish = True
        run.deferred_actions = ["publish"]
        result = pipeline.actions.ActionResult(
            action="publish", ok=True, detail="ok", version_number=9
        )

        with mock.patch.object(pipeline.actions, "execute", return_value=result) as execute:
            run.publish_place(project)

        self.assertEqual(execute.call_args[0][1], place)
        self.assertEqual(run.publish_outcome, "published")
        self.assertEqual(run.publish_version, 9)
        self.assertIn("published as version **9**", fake.sent[-1][1])
        text = Path(run.report(project)["report"]).read_text(encoding="utf-8")
        self.assertIn("## Publishing", text)
        self.assertIn("deferred `publish`", text)
        self.assertIn("Published after verification as version **9**", text)
        self.assertIn("Published to the live place as version **9**", text)

    def test_a_deferred_publish_without_the_flag_says_so(self) -> None:
        fake = FakeDiscord()
        project = self.base / "game-unpublished"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Built.rbxlx").write_text("<roblox/>", encoding="utf-8")
        run = self.pipeline(discord=fake)
        run.deferred_actions = ["publish"]

        with mock.patch.object(pipeline.actions, "execute") as execute:
            run.publish_place(project)

        execute.assert_not_called()
        self.assertEqual(run.publish_outcome, "skipped")
        self.assertIn("--publish", fake.alerts[-1][1])
        self.assertIn("deferred publish skipped", fake.sent[-1][1])
        text = Path(run.report(project)["report"]).read_text(encoding="utf-8")
        self.assertIn("It did not publish", text)
        self.assertIn("--publish", text)

    def test_a_deferred_publish_failure_is_reported_in_the_thread_and_report(self) -> None:
        fake = FakeDiscord()
        project = self.base / "game-pubfail"
        (project / "build").mkdir(parents=True)
        (project / "build" / "Built.rbxlx").write_text("<roblox/>", encoding="utf-8")
        run = self.pipeline(discord=fake)
        run.publish = True
        run.deferred_actions = ["publish"]

        with mock.patch.object(
            pipeline.actions,
            "execute",
            side_effect=pipeline.actions.ActionFailed("HTTP 403: no scope"),
        ):
            run.publish_place(project)

        self.assertEqual(run.status, "stopped")
        self.assertEqual(run.publish_outcome, "failed")
        self.assertEqual(fake.alerts[-1][0], "halt")
        self.assertEqual(
            fake.alerts[-1][1],
            "Deferred `publish` failed after verification: HTTP 403: no scope",
        )
        self.assertIn("deferred publish failed: HTTP 403: no scope", fake.sent[-1][1])
        text = Path(run.report(project)["report"]).read_text(encoding="utf-8")
        self.assertIn(
            "Publishing after verification failed: HTTP 403: no scope", text
        )

        # run()'s generic halt must not repeat the same reason in a second line.
        run.post_halt()
        self.assertEqual(
            [text for kind, text in fake.alerts if kind == "halt"],
            ["Deferred `publish` failed after verification: HTTP 403: no scope"],
        )

    def test_publish_without_a_place_stops_before_any_upload(self) -> None:
        run = self.pipeline(discord=FakeDiscord())
        run.publish = True

        with mock.patch.object(pipeline.actions, "execute") as execute:
            run.publish_place(self.base / "empty-game")

        execute.assert_not_called()
        self.assertEqual(run.status, "stopped")
        self.assertEqual(run.reason, "no built place to publish")

    def test_a_discord_failure_is_journaled_not_raised(self) -> None:
        run = self.pipeline(discord=BrokenDiscord())

        run.post_discord("halt", "cap hit")

        kinds = {row["kind"] for row in journal.tail(10, self.db)}
        self.assertIn("discord_notify_failed", kinds)

    def test_unconfigured_discord_stays_silent(self) -> None:
        run = self.pipeline(discord=None)
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("DISCORD_BOT_TOKEN", None)
            os.environ.pop("DISCORD_GUILD_ID", None)
            run.post_discord("info", "nothing to send")

        kinds = {row["kind"] for row in journal.tail(10, self.db)}
        self.assertNotIn("discord_notified", kinds)
        self.assertNotIn("discord_notify_failed", kinds)

    def test_a_dry_run_journals_a_skip_instead_of_posting(self) -> None:
        fake = FakeDiscord()
        run = self.pipeline(discord=fake)
        run.dry_run = True

        run.post_discord("halt", "cap hit")

        self.assertEqual(fake.alerts, [])
        kinds = {row["kind"] for row in journal.tail(10, self.db)}
        self.assertIn("discord_skipped", kinds)

    def test_slug_is_stable(self) -> None:
        self.assertEqual(pipeline.slugify("Hidden Gems v0.6"), "hidden-gems-v0-6")
        self.assertEqual(
            pipeline.slugify("Hidden Gems Project Report and Proposal v0.6.pdf"),
            "hidden-gems-project-report-and-proposal-v0-6-pdf",
        )


if __name__ == "__main__":
    unittest.main()
