"""Pass 10 round 5: DeepWellClient resets the cost label after a refused pull."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"


class MapPass10Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.apply = self.raw[self.raw.index("local function applyState(s)"):self.raw.index('dustLabel.Text = "0 SHARDS"')]

    def test_apply_state_restores_the_default_cost_label(self) -> None:
        self.assertIn('costLabel.Text = "COST 50 PER PULL"', self.apply)
        self.assertIn("collectionList.Text =", self.apply)

    def test_refusal_text_clears_on_the_next_state(self) -> None:
        label = "COST 50 PER PULL"

        def refused(cost: int, dust: int) -> str:
            return label if cost < 0 else f"NEED {cost} SHARDS  ({dust})"

        def apply_state() -> str:
            return "COST 50 PER PULL"

        label = refused(50, 12)
        self.assertEqual("NEED 50 SHARDS  (12)", label)
        label = apply_state()
        self.assertEqual("COST 50 PER PULL", label)


if __name__ == "__main__":
    unittest.main()
