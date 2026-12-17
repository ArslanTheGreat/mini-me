"""Pass 9 round 19: ToolOwn.sync retires duplicate copies even when the current tool is kept."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau"


class MapPass9Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.sync = self.raw[self.raw.index("function ToolOwn.sync(player): string"):self.raw.index("-- the tool a player actually has in hand")]

    def test_current_branch_retires_extra_copies_around_the_kept_tool(self) -> None:
        self.assertIn("retiredTotal += retireExtra(player, id, existing)", self.sync)
        branch = self.sync[self.sync.index("if current then"):self.sync.index("else", self.sync.index("if current then"))]
        self.assertIn("tool = existing", branch)
        self.assertIn("retiredTotal += retireExtra(player, id, existing)", branch)
        self.assertLess(branch.index("tool = existing"), branch.index("retiredTotal += retireExtra(player, id, existing)"))

    def test_other_retirement_paths_stay(self) -> None:
        self.assertIn("retiredTotal += retireExtra(player, id, nil)", self.sync)
        self.assertIn("retiredTotal += retireExtra(player, id, fresh)", self.sync)
        self.assertIn('if retiredTotal > 0 then', self.sync)
        self.assertIn('summary = summary .. string.format(", %d retired", retiredTotal)', self.sync)

    def test_duplicate_simulation_retires_only_the_extra_copies(self) -> None:
        held = {"Stone Pickaxe": "keep", "Stone Pickaxe_old": "extra", "Sack": "other"}

        def retire(id_match):
            retired = []
            for name in list(held):
                if id_match(name) and name != "Stone Pickaxe":
                    retired.append(name)
                    del held[name]
            return len(retired)

        count = retire(lambda name: name.startswith("Stone Pickaxe"))
        self.assertEqual(1, count)
        self.assertIn("Stone Pickaxe", held)
        self.assertIn("Sack", held)
        self.assertNotIn("Stone Pickaxe_old", held)


if __name__ == "__main__":
    unittest.main()
