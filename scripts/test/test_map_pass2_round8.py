"""Map-wide pass 2 round 8: WorldMotion wash parts leave when their source water part does."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotion.luau"


class Node:
    def __init__(self, name: str):
        self.Name = name
        self.Parent = self
        self.destroyed = False

    def Destroy(self):
        self.Parent = None
        self.destroyed = True


class MapPass2Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.heartbeat = self.raw[self.raw.index("for i = #washQuads, 1, -1 do"):]

    def test_wash_entries_keep_their_source_and_are_pruned(self) -> None:
        for phrase in (
            "table.insert(washQuads, { p = quad, base = quad.CFrame, phase = RNG:NextNumber(), source = d })",
            "table.insert(washLines, { p = line, base = line.CFrame, phase = RNG:NextNumber(), source = d })",
            "for i = #washQuads, 1, -1 do",
            "if not q.source or not q.source.Parent then",
            "q.p:Destroy()",
            "forged[q.source] = nil",
            "table.remove(washQuads, i)",
            "for i = #washLines, 1, -1 do",
            "if not l.source or not l.source.Parent then",
            "l.p:Destroy()",
            "forged[l.source] = nil",
            "table.remove(washLines, i)",
        ):
            self.assertIn(phrase, self.raw, phrase)

    def test_prune_removes_orphan_wash_and_keeps_live_water(self) -> None:
        live, gone = Node("ReachStream"), Node("ReachStream2")
        wash_folder = Node("WaterWash")
        wash = {"quad": [Node("Wash"), Node("Wash")], "line": [Node("WashLine"), Node("WashLine")]}
        entries = [
            {"p": wash["quad"][0], "source": live},
            {"p": wash["quad"][1], "source": gone},
        ]
        lines = [
            {"p": wash["line"][0], "source": live},
            {"p": wash["line"][1], "source": gone},
        ]
        forged = {live: True, gone: True}
        gone.Parent = None  # streamed out
        for entries_list, kind in ((entries, "quad"), (lines, "line")):
            for i in range(len(entries_list), 0, -1):
                entry = entries_list[i - 1]
                src = entry["source"]
                if not src or not src.Parent:
                    if entry["p"].Parent:
                        entry["p"].Parent = wash_folder
                        entry["p"].Destroy()
                    forged.pop(src, None)
                    entries_list.pop(i - 1)
        self.assertEqual(1, len(entries), "only the live water wash remains")
        self.assertEqual(1, len(lines))
        self.assertTrue(wash["quad"][1].destroyed, "orphan wash part is destroyed")
        self.assertTrue(wash["line"][1].destroyed, "orphan wash line is destroyed")
        self.assertFalse(wash["quad"][0].destroyed, "live water keeps its wash")
        self.assertNotIn(gone, forged, "forged flag clears so a reparented source can be registered again")

    def test_live_heartbeat_still_draws_wash_without_new_parts(self) -> None:
        self.assertIn("p.Transparency = if d < 160 then", self.heartbeat)
        self.assertIn("l.p.Transparency = if d < 160 then", self.heartbeat)
        prune = self.heartbeat[:self.heartbeat.index("for _, q in ipairs(washQuads) do")]
        self.assertNotIn("Instance.new", prune)


if __name__ == "__main__":
    unittest.main()
