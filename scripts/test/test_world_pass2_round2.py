"""World pass 2 round 2: Deep Well readouts must reject non-finite state and malformed collections."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class DeepWellReadoutGuardTest(unittest.TestCase):
    def test_apply_state_normalises_finite_readouts_and_collection(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function applyState(s)")
            end = src.index("\ndustLabel.Text = \"0 SHARDS\"", start)
            block = src[start:end]
            self.assertIn("local function finiteNumber(", src, path)
            # Map pass 19 round 5 (37c53c6c): applyState uses safeWhole and an inline dust guard.
            self.assertIn("local function safeWhole(value, cap)", src, path)
            self.assertIn("local dust = s.dust or 0", block, path)
            self.assertIn('if type(dust) ~= "number" or dust ~= dust or dust == math.huge or dust == -math.huge then', block, path)
            self.assertIn("local pityA = safeWhole(s.pityA, 40)", block, path)
            self.assertIn("local pityS = safeWhole(s.pityS, 200)", block, path)
            self.assertIn("balanceLabel.Text = string.format(\"SHARDS %d\", dust)", block, path)
            self.assertIn("balanceLabel.Visible = dust > 0", block, path)
            self.assertIn("type(s.collection) == \"table\"", block, path)
            self.assertIn("type(id) == \"string\"", block, path)
            self.assertIn("safeWhole(count, 1000000)", block, path)

    def test_dw_shards_attribute_ignores_non_finite_values(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("player:GetAttributeChangedSignal(\"DW_Shards\")")
            block = src[start:src.index("end)", start) + 3]
            self.assertIn("if type(d) == \"number\" and d == d and d ~= math.huge and d ~= -math.huge then", block, path)


if __name__ == "__main__":
    unittest.main()
