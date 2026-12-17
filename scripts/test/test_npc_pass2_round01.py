"""NPC pass 2 round 1: People uses each person's height and width for varied R6 looks."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round01(unittest.TestCase):
    def test_varied_body_scale_from_cfg(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("cfg.height", code, path)
            self.assertIn("cfg.width", code, path)
            self.assertIn("HeightScale", code, path)
            self.assertIn("WidthScale", code, path)
            self.assertIn("DepthScale", code, path)
            self.assertIn("safeScale", code, path)
        spec = r"""
local ida = People.build({
  id = "queue_one", name = "Ida", role = "queue",
  skin = Color3.fromRGB(198, 152, 116), shirt = Color3.fromRGB(206, 158, 84),
  trousers = Color3.fromRGB(90, 84, 70), height = 0.94, width = 0.94,
  lines = { "The Cutting House opens early. I queue early." },
})
want(ida ~= nil, "Ida builds")
want(math.abs(CAPTURED_DESC.HeightScale - 0.94) < 0.001, "Ida height scale, got " .. tostring(CAPTURED_DESC.HeightScale))
want(math.abs(CAPTURED_DESC.WidthScale - 0.94) < 0.001, "Ida width scale, got " .. tostring(CAPTURED_DESC.WidthScale))
local nell = People.build({
  id = "queue_two", name = "Nell", role = "queue",
  skin = Color3.fromRGB(150, 106, 74), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(78, 68, 56), height = 1.08, width = 0.96,
  lines = { "One lantern and a handful of Glimmer." },
})
want(nell ~= nil, "Nell builds")
want(math.abs(CAPTURED_DESC.HeightScale - 1.08) < 0.001, "Nell height scale, got " .. tostring(CAPTURED_DESC.HeightScale))
want(math.abs(CAPTURED_DESC.WidthScale - 0.96) < 0.001, "Nell width scale, got " .. tostring(CAPTURED_DESC.WidthScale))
local bad = People.build({
  id = "bad", name = "Bad", role = "idle",
  height = 0 / 0, width = 99,
  lines = { "Bad scale." },
})
want(bad ~= nil, "bad scale still builds")
want(CAPTURED_DESC.HeightScale == 1, "NaN height falls back to 1, got " .. tostring(CAPTURED_DESC.HeightScale))
want(math.abs(CAPTURED_DESC.WidthScale - 1.15) < 0.001, "width clamps to 1.15, got " .. tostring(CAPTURED_DESC.WidthScale))
print("PASS NPC PASS2 R1")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS2 R1", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R1", out)


if __name__ == "__main__":
    unittest.main()
