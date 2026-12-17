"""World pass 3 round 3: FallSave BETA vault rescue spot must use the safe map location."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class FallSaveVaultSpotTest(unittest.TestCase):
    def test_vault_spot_is_the_safe_checked_ground(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn('{ "the vault", Vector3.new(4354, -113, 1112) }', src, path)
            self.assertNotIn('{ "the vault", Vector3.new(4376, -113, 1135) }', src, path)

    def test_named_spots_still_checked_before_use(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("if hasGround(cf, character) then", src, path)
            self.assertIn("local function nearestSafeGround(", src, path)


if __name__ == "__main__":
    unittest.main()
