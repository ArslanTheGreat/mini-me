"""World pass 2 round 4: Gemkin draw guards malformed rows, non-finite percents and stale labels."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GemkinPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GemkinPanel.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GemkinDrawGuardTest(unittest.TestCase):
    def test_percent_and_rows_accept_only_finite_tables(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            pstart = src.index("local function percent(x)")
            pend = src.index("\nend", pstart) + 4
            pblock = src[pstart:pend]
            self.assertIn("finiteNumber(x, 0)", pblock, path)
            self.assertIn("local function gemkinRows(answer)", src, path)
            self.assertIn("if type(answer) ~= \"table\" or type(answer.gemkin) ~= \"table\" then", src, path)
            self.assertIn("for _, entry in ipairs(answer.gemkin) do", src, path)
            self.assertIn("if type(entry) == \"table\" then", src, path)
            self.assertIn("table.insert(rows, entry)", src, path)
            dstart = src.index("local function draw(answer)")
            dend = src.index("local function closePanel()", dstart)
            dblock = src[dstart:dend]
            self.assertIn("if type(answer) ~= \"table\" then return end", dblock, path)
            self.assertIn("local rows = gemkinRows(answer)", dblock, path)
            self.assertNotIn("local rows = answer.gemkin or {}", dblock, path)
            self.assertIn("if child ~= stack then", dblock, path)
            self.assertIn("row.Name = tostring(entry.id or \"\")", dblock, path)
            self.assertIn("finiteNumber(entry.copies or 0, 0)", dblock, path)
            self.assertIn("finiteNumber(entry.shareStep or 0, 0)", dblock, path)
            self.assertIn("finiteNumber(entry.share or 0, 0)", dblock, path)

    def test_open_panel_line_uses_guarded_rows(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("#gemkinRows(answer)", src, path)
            self.assertNotIn("#(answer.gemkin or {})", src, path)


if __name__ == "__main__":
    unittest.main()
