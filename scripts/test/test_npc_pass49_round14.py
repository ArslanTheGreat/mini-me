"""NPC pass 49 round 14: People.build keeps up to twelve lines so paging can show every line."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import H, both_text, server_pair


class NpcPass49Round14(unittest.TestCase):
    def test_round14_fault(self) -> None:
        pair = server_pair('People.luau')
        both_text(pair)
        for path in pair:
            code = H.code_only(H.text(path))
            block = code[code.index('function People.build'):code.index('local function rigOf')]
            self.assertIn('if #lines >= 12 then', block, path)
            self.assertNotIn('if #lines >= 3 then', block, path)
            self.assertLess(block.index('table.insert(lines, one)'), block.index('if #lines >= 12 then'), path)


if __name__ == '__main__':
    unittest.main()
