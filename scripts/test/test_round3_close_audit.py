"""Round 3 close audit: the walked stair route to the vault stays the player route.

Source-level guard only. It proves the physical stair chain in VillageCavern is continuous
from the mine mouth to the vault and that no production script consumes PathfindingService.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CAVERN = SRC / "server" / "VillageCavern.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round3CloseAudit(unittest.TestCase):
    def test_walked_stair_route_to_vault_and_no_pathfinding_consumer(self) -> None:
        text = read(CAVERN)
        self.assertIn("Cavern.ENTRY = Vector3.new(4360, 0, 872)", text)
        for tier, floor, z0, z1 in (("timber", -34, 900, 960), ("dark", -76, 1000, 1060), ("vault", -118, 1100, 1180)):
            block = re.search(r'id = "%s".*?z1 = (\d+)' % tier, text, re.S)
            self.assertIsNotNone(block, tier)
            self.assertIn("floor = %d" % floor, block.group(0), tier)
            self.assertIn("z0 = %d" % z0, block.group(0), tier)
            self.assertEqual(int(block.group(1)), z1, tier)

        self.assertIn('stairs(shaft, "Entry stair", Cavern.ENTRY.X, Cavern.ENTRY.Z + 9, mouthY, Cavern.ENTRY.Z + 45, -18, 12, STONE, Enum.Material.Cobblestone, false, 18)', text)
        self.assertIn('stairs(shaft, "Entry stair low", Cavern.ENTRY.X, Cavern.ENTRY.Z + 45, -18, Cavern.ENTRY.Z + 73, Cavern.TIERS[1].floor, 12, STONE, Enum.Material.Cobblestone, false, 14)', text)
        self.assertIn('for i = 2, #Cavern.TIERS do', text)
        self.assertIn('stairs(shaft, "Stair " .. tier.id, Cavern.ENTRY.X, above.z1 - 2, above.floor, tier.z0, tier.floor, 12, STONE, Enum.Material.Cobblestone, false)', text)

        # The walked chain: mouth 872 -> entry stair 881..917 -> low stair 917..945 ->
        # timber 900..960 -> dark stair 958..1000 -> dark 1000..1060 -> vault stair 1058..1100 -> vault 1100..1180.
        entry_z0, entry_z1 = 872 + 9, 872 + 45
        low_z0, low_z1 = 872 + 45, 872 + 73
        self.assertEqual(entry_z1, low_z0)
        self.assertLessEqual(low_z1, 960)
        self.assertLessEqual(960 - 2, 1000)
        self.assertEqual(1000, 1000)
        self.assertLessEqual(1060 - 2, 1100)
        self.assertEqual(1100, 1100)
        self.assertLess(entry_z0, entry_z1)

        self.assertIn("local laneMinX, laneMaxX = Cavern.ENTRY.X - 6, Cavern.ENTRY.X + 6", text)
        self.assertIn("local laneMinZ, laneMaxZ = Cavern.ENTRY.Z - 6, Cavern.TIERS[1].z0 + 18", text)
        self.assertIn("local opened = openMouth()", text)
        self.assertIn('holder:SetAttribute("MouthOpened", opened)', text)
        self.assertIn('d.CollisionGroup = "CavernSolid"', text)
        self.assertIn('nav.Label = "Cavern"', text)
        self.assertIn("nav.PassThrough = true", text)
        self.assertIn('mod.Label = "Wall"', text)
        self.assertIn("mod.PassThrough = false", text)

        consumers = []
        modifiers = []
        for path in sorted(SRC.rglob("*.luau")):
            source = read(path)
            if re.search(r"\bPathfindingService\b|\bComputeAsync\b|\bCreatePath\b", source):
                consumers.append(path.relative_to(SRC).as_posix())
            if "PathfindingModifier" in source:
                modifiers.append(path.relative_to(SRC).as_posix())
        self.assertEqual([], consumers, "no production PathfindingService consumer may exist")
        self.assertEqual(["server/VillageCavern.luau"], modifiers)


if __name__ == "__main__":
    unittest.main()
