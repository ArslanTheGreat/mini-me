"""Thread naming: what a thread is called and where a digest relay gets its name."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import threads  # noqa: E402


class DigestNameTests(unittest.TestCase):
    def test_pipeline_report_falls_back_to_the_heading(self) -> None:
        text = (
            "# Pipeline report — hidden-gems\n\n"
            "- Department: `roblox`\n"
            "- Status: **complete**\n"
        )

        name = threads.digest_thread_name(text, stamp="05:50:18")

        self.assertEqual(name, "Hidden Gems · 05:50:18 UTC")

    def test_overnight_digest_takes_the_first_task_as_topic(self) -> None:
        text = (
            "# Overnight digest — 20261207T010000Z-hidden-gems\n\n"
            "- Department: `roblox`\n"
            "- Initiative: `/home/me/state/pipeline/hidden-gems/hidden-gems.md`\n\n"
            "| Task | Tier | Status | Attempts |\n| --- | --- | --- | --- |\n"
            "| t01 Write the map details | tier1 | done | 1 |\n"
            "| t02 Draft the release notes | tier1 | done | 1 |\n"
        )

        name = threads.digest_thread_name(text, stamp="05:50:18")

        self.assertEqual(name, "Hidden Gems — the map details · 05:50:18 UTC")

    def test_a_windows_initiative_path_names_the_thread(self) -> None:
        text = (
            "# Overnight digest — 20261207T010000Z-hidden-gems\n\n"
            "- Initiative: `C:\\work\\proposals\\hidden-gems.md`\n"
        )

        name = threads.digest_thread_name(text, stamp="05:50:18")

        self.assertEqual(name, "Hidden Gems · 05:50:18 UTC")

    def test_a_generic_initiative_stem_falls_back_to_the_heading(self) -> None:
        text = (
            "# Overnight digest — 20261207T010000Z-hidden-gems\n\n"
            "- Initiative: `state/pipeline/hidden-gems/initiative.md`\n"
        )

        name = threads.digest_thread_name(text, stamp="05:50:18")

        self.assertEqual(name, "Hidden Gems · 05:50:18 UTC")

    def test_a_digest_with_no_identifying_text_still_gets_a_name(self) -> None:
        self.assertEqual(
            threads.digest_thread_name("# digest\n", stamp="05:50:18"),
            "Digest · 05:50:18 UTC",
        )
        self.assertEqual(threads.digest_thread_name("", stamp="05:50:18"), "Pipeline · 05:50:18 UTC")


class ThreadNameTests(unittest.TestCase):
    def test_name_carries_the_topic_and_a_second_resolution_stamp(self) -> None:
        self.assertEqual(
            threads.thread_name("Hidden Gems", "map details", stamp="05:50:18"),
            "Hidden Gems — map details · 05:50:18 UTC",
        )
        self.assertEqual(
            threads.thread_name("Hidden Gems", None, stamp="05:50:19"),
            "Hidden Gems · 05:50:19 UTC",
        )

    def test_a_long_title_keeps_the_stamp_that_keeps_runs_apart(self) -> None:
        name = threads.thread_name("X" * 120, stamp="05:50:18")
        later = threads.thread_name("X" * 120, stamp="05:50:19")

        self.assertEqual(len(name), 100)
        self.assertTrue(name.endswith("X… · 05:50:18 UTC"), name)
        self.assertNotEqual(name, later)

    def test_a_long_title_and_topic_still_fit_with_the_stamp(self) -> None:
        name = threads.thread_name("Hidden Gems " * 4, "onboarding notes " * 4, stamp="05:50:18")

        self.assertLessEqual(len(name), 100)
        self.assertTrue(name.endswith(" · 05:50:18 UTC"), name)

    def test_a_pipeline_report_topic_line_is_used_as_written(self) -> None:
        text = (
            "# Pipeline report — hidden-gems\n\n"
            "- Thread topic: test notes\n"
        )

        name = threads.digest_thread_name(text, stamp="05:50:18")

        self.assertEqual(name, "Hidden Gems — test notes · 05:50:18 UTC")
        self.assertEqual(
            name, threads.thread_name("Hidden Gems", "test notes", stamp="05:50:18")
        )

    def test_a_pipeline_report_topic_line_beats_the_task_table(self) -> None:
        text = (
            "# Pipeline report — hidden-gems\n\n"
            "- Thread topic: the onboarding notes for the mining loop\n\n"
            "| Task | Tier | Status |\n| --- | --- | --- |\n"
            "| t01 Draft the release notes | tier1 | done |\n"
        )

        name = threads.digest_thread_name(text, stamp="05:50:18")

        self.assertEqual(
            name, "Hidden Gems — the onboarding notes for the mining loop · 05:50:18 UTC"
        )

    def test_short_topic_strips_the_leading_verb(self) -> None:
        self.assertEqual(threads.short_topic("Write the map details"), "the map details")
        self.assertEqual(threads.short_topic("Set up the map details"), "the map details")
        self.assertEqual(threads.short_topic("Run the playtest"), "Run the playtest")
        self.assertEqual(threads.short_topic(""), "run")

    def test_an_empty_title_still_gets_a_name(self) -> None:
        self.assertEqual(threads.thread_name("", None, stamp="05:50:18"), "run · 05:50:18 UTC")

    def test_hyphenated_and_underscored_slugs_title_the_same_way(self) -> None:
        self.assertEqual(threads.title_from_slug("hidden-gems"), "Hidden Gems")
        self.assertEqual(threads.title_from_slug("hidden_gems"), "Hidden Gems")

    def test_clean_thread_name_is_what_discord_keeps(self) -> None:
        self.assertEqual(threads.clean_thread_name("  Two   spaces  "), "Two spaces")
        self.assertEqual(len(threads.clean_thread_name("x" * 130)), 100)
        self.assertEqual(threads.clean_thread_name(""), "run")


if __name__ == "__main__":
    unittest.main()
