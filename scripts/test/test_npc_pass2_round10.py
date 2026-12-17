"""NPC pass 2 round 10: anchored standers turn collision off so they never block paths."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round10(unittest.TestCase):
    def test_stander_parts_do_not_collide(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            stand = code[code.index("function People.stand"):code.index("function People.sit")]
            self.assertIn("d.CanCollide = false", stand, path)
        spec = r"""
local model = People.build({
  id = "sitter", name = "Ottilie", role = "sit",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Good spot to watch the Deep Well." },
})
model.Parent = { _children = {} }
People.stand(model, CFrame.new(10, 5, 20))
for _, d in ipairs(model:GetDescendants()) do
  if d:IsA("BasePart") then
    want(d.CanCollide == false, "stander part must not collide: " .. tostring(d.Name))
  end
end
print("PASS NPC PASS2 R10")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS2 R10", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R10", out)


if __name__ == "__main__":
    unittest.main()
