"""Map pass 23 round 11: DeepWell.push indexes p.collection without checking it is a table, so a corrupt profile errors the attribute push."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
DWSRV = ROOT / 'projects/hidden-gems/Server/DeepWell.luau'
class MapPass23Round11(unittest.TestCase):
    def test_push_collection_table_guard(self) -> None:
        for rel in ("projects/hidden-gems/Server/DeepWell.luau", "projects/hidden-gems-beta/src/server/DeepWell.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn('local collection = if type(p.collection) == "table" then p.collection else {}', s, rel)
            self.assertIn('tostring(collection[girl.id] or 0)', s, rel)
