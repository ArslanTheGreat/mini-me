"""NPC pass 2 round 2: faces vary with hair and accent, with named mouth and brows."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round02(unittest.TestCase):
    def test_face_uses_hair_accent_and_brows(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("cfg.hair", code, path)
            self.assertIn("BrowLeft", code, path)
            self.assertIn("BrowRight", code, path)
            self.assertIn('mouth.Name = "Mouth"', code, path)
        spec = r"""
local model = People.build({
  id = "smith", name = "Bram", role = "forge",
  skin = Color3.fromRGB(198, 152, 116), shirt = Color3.fromRGB(64, 70, 84),
  trousers = Color3.fromRGB(64, 72, 90),
  hair = Color3.fromRGB(112, 44, 36), accent = Color3.fromRGB(40, 50, 60),
  lines = { "Cut your cores at the bench. I take the rest." },
})
want(model ~= nil, "Bram builds")
local face = model:FindFirstChild("Head"):FindFirstChild("Face")
want(face ~= nil, "face gui exists")
local mouth = face:FindFirstChild("Mouth")
want(mouth ~= nil, "named mouth exists")
want(mouth.BackgroundColor3.R == 40 and mouth.BackgroundColor3.G == 50 and mouth.BackgroundColor3.B == 60, "mouth uses accent")
local left = face:FindFirstChild("BrowLeft")
local right = face:FindFirstChild("BrowRight")
want(left ~= nil and right ~= nil, "both brows exist")
want(left.BackgroundColor3.R == 112 and left.BackgroundColor3.G == 44 and left.BackgroundColor3.B == 36, "brow uses hair colour")
print("PASS NPC PASS2 R2")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS2 R2", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R2", out)


if __name__ == "__main__":
    unittest.main()
