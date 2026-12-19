"""Pass 19 round 6: DeepWellClient refusal refresh treats a nil/non-table reply as a valid state."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_both_refusal_branches_require_a_table_state(self) -> None:
        for source in (self.beta, self.map):
            single = source[source.index("pull1.Activated:Connect"):source.index("pull10.Activated:Connect")]
            bulk = source[source.index("pull10.Activated:Connect"):source.index("summary.Activated:Connect")]
            for block in (single, bulk):
                refusal = block[block.index("if not result.ok then"):block.index('costLabel.Text = "NEED "')]
                phrase = 'if okState and type(fresh) == "table" then'
                self.assertIn(phrase, refusal)
                self.assertNotIn("if okState then", refusal)
                self.assertLess(refusal.index(phrase), refusal.index("retryRefresh()"))
                self.assertIn("applyState(fresh)", refusal)


if __name__ == "__main__":
    unittest.main()
