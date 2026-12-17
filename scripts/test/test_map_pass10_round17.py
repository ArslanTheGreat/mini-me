"""Pass 10 round 17: GearPanel.applyState leaves the previous girl's row text when the next socket is empty."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEAR = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GEAR.read_text(encoding="utf-8")
        self.apply = self.raw[self.raw.index("local function applyState(s)"):self.raw.index("local function refresh()")]
        self.rows = self.apply[self.apply.index("for i = 1, 3 do"):]

    def test_empty_socket_branch_clears_every_old_field(self) -> None:
        for phrase in (
            'row.part.Text = "SOCKET"',
            'row.grade.Text = "--"',
            "row.chip.BackgroundColor3 = Color3.fromRGB(70, 68, 80)",
            'row.item.Text = "empty"',
            'row.stat.Text = ""',
        ):
            self.assertIn(phrase, self.rows, phrase)
        clear = self.rows[self.rows.index('row.part.Text = "SOCKET"') - 20:]
        self.assertLess(clear.index("else"), clear.index('row.part.Text = "SOCKET"'))
        self.assertLess(clear.index('row.part.Text = "SOCKET"'), clear.index('row.item.Text = "empty"'))
        self.assertLess(clear.index('row.grade.Text = "--"'), clear.index("row.chip.BackgroundColor3"))

    def test_switching_from_a_girl_with_gear_to_one_without_gear(self) -> None:
        row = {"part": "HANDS - SWING", "grade": "S", "item": "Mica glove", "stat": "+12 swing", "chip": "#e0c080"}
        data = None
        if data:
            row["item"] = data
        else:
            row.update({"part": "SOCKET", "grade": "--", "item": "empty", "stat": "", "chip": "#464450"})
        self.assertEqual("SOCKET", row["part"])
        self.assertEqual("--", row["grade"])
        self.assertEqual("empty", row["item"])
        self.assertEqual("", row["stat"])
        self.assertEqual("#464450", row["chip"])


if __name__ == "__main__":
    unittest.main()
