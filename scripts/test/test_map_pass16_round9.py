"""Pass 16 round 9: VaultDress seam light scan repaints arbitrary seam_vault parts and adds a second light."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultDress.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "VaultDress.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.blocks = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.blocks.append(raw[raw.index("local cx, cz, floorY = 4348"):raw.index("-- ---------------------------------------------------------------- the surface outcrops")])

    def test_gather_only_takes_core_parts(self) -> None:
        for block in self.blocks:
            gather = block[block.index("local seams = {}"):block.index("-- pack walls")]
            self.assertIn('d.Name == "Core"', gather)
            self.assertNotIn("if d:IsA(\"BasePart\") then\n\t\t\t\ttable.insert(seams, d)", gather)
            self.assertNotIn('elseif d:IsA("BasePart") and string.find(string.lower(d.Name), "seam_vault") then', gather)

    def test_existing_glow_light_is_reused(self) -> None:
        for block in self.blocks:
            chosen = block[block.index("for _, d in ipairs(seams) do"):block.index('print(string.format("[Vault] dressed:')]
            self.assertIn('local l = d:FindFirstChild("Glow")', chosen)
            self.assertIn('if l and l:IsA("PointLight") then', chosen)
            self.assertIn("l.Brightness = 1.5", chosen)
            self.assertIn("l.Range = 20", chosen)
            self.assertIn('l.Name = "Glow"', chosen)

    def test_seam_scan_simulation_only_lights_cores(self) -> None:
        for block in self.blocks:
            self.assertIn('d.Name == "Core"', block)
        parts = [("Rock", False), ("Core", True), ("Crack glow", False)]
        cores = [name for name, is_core in parts if is_core]
        self.assertEqual(["Core"], cores)
        self.assertNotIn("Rock", cores)


if __name__ == "__main__":
    unittest.main()
