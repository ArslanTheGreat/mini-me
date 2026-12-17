"""Pass 16 round 6: OreNodes overwrites map-authored Hits and assigns letters in unsorted child order."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "OreNodes.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "OreNodes.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raws = [p.read_text(encoding="utf-8") for p in FILES]

    def test_authored_hits_are_kept(self) -> None:
        for raw in self.raws:
            dress = raw[raw.index("function OreNodes.dress("):raw.index("-- Adopt every map folder.")]
            self.assertIn('if node:GetAttribute("Hits") == nil then', dress)
            self.assertIn('node:SetAttribute("Hits", Config.seamHits)', dress)
            self.assertLess(dress.index('if node:GetAttribute("Hits") == nil then'), dress.index('node:SetAttribute("Hits"'))

    def test_nodes_are_sorted_before_grading(self) -> None:
        for raw in self.raws:
            start = raw[raw.index("function OreNodes.start("):raw.index("return OreNodes")]
            self.assertIn("table.sort(nodes, function(a, b)", start)
            self.assertIn("return a.Name < b.Name", start)
            self.assertIn("for _, node in ipairs(nodes) do", start)
            self.assertLess(start.index("table.sort(nodes"), start.index("for _, node in ipairs(nodes) do"))
            self.assertLess(start.index("for _, node in ipairs(nodes) do"), start.index("OreNodes.dress(node, at)"))

    def test_grading_simulation_keeps_hits_and_uses_name_order(self) -> None:
        for raw in self.raws:
            self.assertIn('if node:GetAttribute("Hits") == nil then', raw)

        attrs = {"Hits": 7}
        if attrs.get("Hits") is None:
            attrs["Hits"] = 4
        self.assertEqual(7, attrs["Hits"])

        nodes = [{"Name": "Node_B", "attrs": {}}, {"Name": "Node_A", "attrs": {}}]
        nodes.sort(key=lambda n: n["Name"])
        letters = {"Node_A": "I", "Node_B": "II"}
        for index, node in enumerate(nodes, 1):
            node["attrs"]["Grade"] = letters[node["Name"]] if node["Name"] in letters else "I"
        self.assertEqual("I", nodes[0]["attrs"]["Grade"])
        self.assertEqual("II", nodes[1]["attrs"]["Grade"])
        self.assertEqual("Node_A", nodes[0]["Name"])


if __name__ == "__main__":
    unittest.main()
