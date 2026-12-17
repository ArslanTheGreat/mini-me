"""Pass 18 round 12: MiningService onPrompt trusts NaN, negative or infinite Regrow."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "MiningService.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_regrow_is_sanitized(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local regrow = tonumber(model:GetAttribute('Regrow')) or 45"):source.index("local function seamModels()")]
            self.assertIn("local regrow = tonumber(model:GetAttribute('Regrow')) or 45", block)
            self.assertIn("regrow ~= regrow", block)
            self.assertIn("regrow == math.huge", block)
            self.assertIn("regrow == -math.huge", block)
            self.assertIn("regrow < 0", block)
            self.assertIn("s.respawnAt = os.clock() + regrow", block)
            self.assertNotIn("os.clock() + (model:GetAttribute('Regrow') or 45)", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
