"""Pass 20 round 18: PhysicalMining.ensureStarterRock sanitizes the tutorial Regrow config."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round18Test(unittest.TestCase):
    def test_starter_rock_sanitizes_regrow(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureStarterRock(): boolean"):code.index("PhysicalMining.ensureStarterRock = ensureStarterRock")]
        lines = [
            "local regrow = 5",
            "local configured = tonumber(Config.nodes and Config.nodes.tutorial and Config.nodes.tutorial.regrow)",
            "if configured and configured == configured and configured > 0 and math.abs(configured) ~= math.huge then",
            "regrow = configured",
            'setAttr("Regrow", regrow)',
        ]
        for line in lines:
            self.assertIn(line, fn)
        idx = fn.index(lines[0])
        for line in lines[1:]:
            idx = fn.index(line, idx)
        self.assertNotIn("regrow = Config.nodes.tutorial.regrow", fn)


if __name__ == "__main__":
    unittest.main()
