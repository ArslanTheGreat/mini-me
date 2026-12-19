"""NPC pass 46 round 17: walker loop corners have no floor-sampled points across slopes and stairs."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round17(unittest.TestCase):
    def test_round17_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('function TownFolk.start()', 'if not loopPath or #loopPath < 2 then'), 'needles': ('local dense = { loopPath[1] }', 'local sy = floorAt(sx, sz, 20)', 'table.insert(dense, Vector3.new(sx, sy + 3.0, sz))', 'loopPath = dense')})


if __name__ == "__main__":
    unittest.main()
