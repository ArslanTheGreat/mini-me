"""Pass 51 round 03: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        start = code.index("PickaxeTiers.tiers = {}")
        end = code.index("PickaxeTiers.TARGET_STUDS")
        fn = code[start:end]
        mesh_guard = 'if type(Ladder.OWNED_MESHES) ~= "table" then'
        mesh_reset = "Ladder.OWNED_MESHES = {}"
        meta_guard = 'if type(Ladder.OWNED_META) ~= "table" then'
        meta_reset = "Ladder.OWNED_META = {}"
        loop = "for i, row in ipairs(Ladder.rows) do"
        row_guard = 'if type(meta) ~= "table" then'
        row_reset = 'meta = { tris = 0, glb = "" }'
        read = "tris = meta.tris,"
        for s in (mesh_guard, mesh_reset, meta_guard, meta_reset, loop, row_guard, row_reset, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(mesh_guard), fn.index(loop))
        self.assertIn(mesh_reset, fn[fn.index(mesh_guard):fn.index(loop)])
        self.assertLess(fn.index(meta_guard), fn.index(loop))
        self.assertIn(meta_reset, fn[fn.index(meta_guard):fn.index(loop)])
        self.assertLess(fn.index("local meta = Ladder.OWNED_META[borrow]"), fn.index(row_guard))
        self.assertLess(fn.index(row_guard), fn.index(read))
        self.assertIn(row_reset, fn[fn.index(row_guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
