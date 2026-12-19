"""Pass 19 round 5: DeepWellClient.applyState still sends raw dust, pity and collection values to labels."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_apply_state_uses_sanitized_values_everywhere(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function safeWhole(value, cap)", source)
            apply = source[source.index("local function applyState(s)"):source.index('dustLabel.Text = "0 SHARDS"')]
            for phrase in (
                "local dust = s.dust or 0",
                'if type(dust) ~= "number" or dust ~= dust or dust == math.huge or dust == -math.huge then',
                "dust = math.floor(dust)",
                "shownDust = dust",
                "local pityA = safeWhole(s.pityA, 40)",
                "local pityS = safeWhole(s.pityS, 200)",
                'if type(id) == "string" then',
                "local n = safeWhole(count, 1000000)",
                'balanceLabel.Text = string.format("SHARDS %d", dust)',
                "balanceLabel.Visible = dust > 0",
                'pityLabel.Text = string.format("PITY  %d/40 A+    %d/200 S+", pityA, pityS)',
                "state = { dust = dust, cost = cost, pityA = pityA, pityS = pityS,",
            ):
                self.assertIn(phrase, apply)
            self.assertNotIn('string.format("SHARDS %d", s.dust or 0)', apply)
            self.assertNotIn("s.pityA or 0, s.pityS or 0", apply)
            self.assertIn("for id, count in pairs(collection) do", apply.replace("for id, count in pairs(collection) do", "for id, count in pairs(collection) do", 1))
            self.assertNotIn("if count and count > 0 then", apply)
            self.assertLess(apply.index("local function applyState") if False else apply.index("local pityA = safeWhole"), apply.index('pityLabel.Text = string.format'))


if __name__ == "__main__":
    unittest.main()
