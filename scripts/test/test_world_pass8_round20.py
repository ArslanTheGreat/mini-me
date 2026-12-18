"""World pass 8 round 20: GearPanel must sanitize socket row fields before text, colour and %d formatting."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


class T(unittest.TestCase):
    def test_socket_rows_are_sanitized(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function applyState(s)"):s.index("local function refresh()")]
            for phrase in (
                'partName = if type(data.part) == "string" and data.part ~= "" then string.upper(data.part) else "SOCKET"',
                'statName = if type(data.stat) == "string" then data.stat else ""',
                'gradeName = if type(data.grade) == "string" and data.grade ~= "" then data.grade else "--"',
                'itemLabel = if type(data.label) == "string" then data.label else "empty"',
                'typeof(data.colour) == "Color3"',
                "value = if type(data.value) == \"number\"",
                "carried = if type(data.carried) == \"number\"",
                "row = makeRow(i, partName, accent)",
                'row.part.Text = partName .. "  -  " .. string.upper(statName)',
                "row.grade.Text = gradeName",
                "row.chip.BackgroundColor3 = accent",
                "row.item.Text = itemLabel",
                'row.stat.Text = string.format("+%d %s", value, statName)',
                'row.stat.Text = string.format("%d carried", carried)',
            ):
                self.assertIn(phrase, block, str(p))
            for stale in (
                "makeRow(i, data and string.upper(data.part)",
                "row.part.Text = string.upper(data.part)",
                "string.upper(data.stat)",
                "row.chip.BackgroundColor3 = data.colour",
                "row.item.Text = data.label",
                "if data.grade ~= \"\" then data.grade else \"--\"",
                "data.value > 0",
            ):
                self.assertNotIn(stale, block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
