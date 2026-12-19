"""Map pass 22 round 5: HG_Warp.readableName returns a non-string WarpTo attribute into ObjectText and errors setup."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
WARP = ROOT / 'projects/hidden-gems/Server/Top/HG_Warp.luau'
class MapPass22Round5(unittest.TestCase):
    def test_readable_name_type_guard(self) -> None:
        s = WARP.read_text(encoding="utf-8")
        old = 'local function readableName(key)\n\tlocal name = READABLE[key]'
        new = 'local function readableName(key)\n\tif type(key) ~= "string" then\n\t\treturn "Travel"\n\tend\n\tlocal name = READABLE[key]'
        self.assertIn(new, s)
        self.assertNotIn(old, s)
