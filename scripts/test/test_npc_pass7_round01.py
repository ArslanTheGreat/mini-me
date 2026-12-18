"""NPC pass 7 round 01: TownFolk face styles survive the look target"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass7Round01(unittest.TestCase):

    def test_face_styles_survive_look(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            folk = code[code.index("local FOLK = {"):code.index("local function floorAt")]
            self.assertNotIn("face = Vector3.new", folk, path)
            rows = re.findall(r'id = "([^"]+)".*?face = "([^"]+)".*?look = Vector3\.new\((\d+), 0, (\d+)\)', folk, re.S)
            self.assertEqual(9, len(rows), path)
            faces = {ident: face for ident, face, _, _ in rows}
            self.assertEqual("narrow", faces["queue_two"], path)
            self.assertEqual("narrow", faces["sweeper"], path)
            self.assertEqual("round", faces["walker_two"], path)
            self.assertEqual({"round", "narrow", "bright"}, set(faces.values()), path)
            start = code[code.index("function TownFolk.start"):]
            self.assertIn('type(cfg.look) == "table"', start, path)
            self.assertIn("safeLook.X", start, path)
            self.assertIn("safeLook.Z", start, path)


if __name__ == "__main__":
    unittest.main()
