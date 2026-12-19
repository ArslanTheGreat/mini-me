"""Map audit pass 35 round 9 (combined world pass 16 remaining): DeepWell part rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/DeepWell.luau"
M = ROOT / "projects/hidden-gems/Server/DeepWell.luau"


class MapPass35Round9(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('local function part(')
            block = s[a:s.index('local function buildPortal(', a)]
            guard = 'if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(cf) ~= "CFrame" or typeof(color) ~= "Color3" or typeof(material) ~= "EnumItem" or (extra ~= nil and type(extra) ~= "table") then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            made = 'local okPart, p = pcall(function()\n\t\treturn Instance.new("Part")\n\tend)'
            self.assertIn(made, block, str(p))
            self.assertLess(block.index(guard), block.index(made), str(p))
            self.assertIn("if not okPart or not p then", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
