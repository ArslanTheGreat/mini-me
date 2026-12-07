"""Pipeline: stage chaining, a dry run that really builds, honest playtest handling."""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import pipeline  # noqa: E402
from lib import journal, roblox  # noqa: E402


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

    def test_slug_is_stable(self) -> None:
        self.assertEqual(pipeline.slugify("Hidden Gems v0.6"), "hidden-gems-v0-6")
        self.assertEqual(
            pipeline.slugify("Hidden Gems Project Report and Proposal v0.6.pdf"),
            "hidden-gems-project-report-and-proposal-v0-6-pdf",
        )


if __name__ == "__main__":
    unittest.main()
