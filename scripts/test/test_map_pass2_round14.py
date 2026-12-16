"""Map-wide pass 2 round 14: Claim builds its plots before restoring saved owners."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"


class MapPass2Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Claim.start()"):]
        self.restore = self.raw[self.raw.index("function Claim.restorePlots()"):self.raw.index("function Claim.claim(")]

    def test_restore_runs_after_plots_are_built(self) -> None:
        build_at = self.start.index("for index, spot in ipairs(spots) do")
        restore_at = self.start.index("Claim.restorePlots()")
        self.assertLess(build_at, restore_at, "restorePlots must see the built plot table")
        self.assertIn("buildPlot(index, spot)", self.start[build_at:restore_at])
        self.assertIn("plots = {}", self.start)
        self.assertIn("byPlayer = {}", self.start)
        self.assertLess(restore_at, self.start.index("Players.PlayerAdded:Connect"))

    def test_restored_owner_lands_on_a_built_plot(self) -> None:
        def run(order: str) -> tuple[list[dict], int]:
            plots: list[dict] = []
            saved = {2: {"owner": 101, "name": "Ana", "last": 1000}}
            if order == "old":
                restored = count_restore(plots, saved)
                plots.extend({"index": i, "owner": None, "ownerName": None, "pending": 0} for i in range(1, 7))
                return plots, restored
            plots.extend({"index": i, "owner": None, "ownerName": None, "pending": 0} for i in range(1, 7))
            return plots, count_restore(plots, saved)

        def count_restore(plots, saved) -> int:
            count = 0
            for plot in plots:
                data = saved.get(plot["index"])
                if data and data.get("owner"):
                    plot["owner"] = data["owner"]
                    plot["ownerName"] = data["name"]
                    count += 1
            return count

        old_plots, old_count = run("old")
        self.assertEqual(0, old_count, "old order restored before any plot existed")
        self.assertTrue(all(p["owner"] is None for p in old_plots))
        new_plots, new_count = run("new")
        self.assertEqual(1, new_count)
        self.assertEqual(101, new_plots[1]["owner"])
        self.assertEqual("Ana", new_plots[1]["ownerName"])

    def test_restore_still_reads_each_plot_from_store(self) -> None:
        self.assertIn('store:GetAsync("plot_" .. plot.index)', self.restore)
        self.assertIn("plot.owner = saved.owner", self.restore)
        self.assertIn("plot.ownerName = saved.name", self.restore)
        self.assertIn("lastSeen[saved.owner] = saved.last or os.time()", self.restore)


if __name__ == "__main__":
    unittest.main()
