"""NPC pass 2 round 11: WorldMotionClient creature idle skips People and hidden Deep Well girls."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round11(unittest.TestCase):
    def test_creature_idle_skips_people_and_girls(self) -> None:
        for path in (H.BETA / "client" / "WorldMotionClient.luau", H.MAP / "Client" / "WorldMotionClient.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('d:GetAttribute("PersonId") == nil', code, path)
            self.assertIn('d:GetAttribute("GirlId") == nil', code, path)
            self.assertIn('string.sub(d.Name, 1, 5) ~= "Girl_"', code, path)
            collect = code[code.index("local function collect()"):code.index("workspace.DescendantAdded:Connect")]
            self.assertIn('GetAttribute("PersonId") == nil', collect, path)
            self.assertIn('GetAttribute("GirlId") == nil', collect, path)
        self.assertEqual(
            H.text(H.BETA / "client" / "WorldMotionClient.luau"),
            H.text(H.MAP / "Client" / "WorldMotionClient.luau"),
            "WorldMotionClient BETA and map copy must match",
        )


if __name__ == "__main__":
    unittest.main()
