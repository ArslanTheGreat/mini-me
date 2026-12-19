"""PhotoModeClient.show skips non-table hidden records.

Fresh fault: show read record.kind on every hidden entry, so a malformed record errored the restore pass and left things hidden.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/PhotoModeClient.luau'
M = ROOT / 'projects/hidden-gems/Client/PhotoModeClient.luau'


class T(unittest.TestCase):
    def test_show_skips_non_table_record(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function show()'):s.index('local function toggle()')]
            self.assertIn('\t\tif type(record) ~= "table" then\n\t\t\tcontinue\n\t\tend\n\t\tif d.Parent then', block, str(p))
            self.assertLess(block.index('if type(record) ~= "table" then'), block.index('if d.Parent then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
