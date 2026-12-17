"""NPC pass 2 round 3: CastRigs still builds R15 welded worker props."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round03(unittest.TestCase):
    def test_cast_rigs_is_a_clean_r6_noop(self) -> None:
        beta = h.text(h.BETA / "server" / "CastRigs.luau")
        for gone in ("Weld", "WeldConstraint", "RightHand", "LeftHand", "UpperTorso",
                     "WorkShoulder", "buildTool", "Hammer haft", "Net pole", "Broom stick",
                     "Instance.new(\"Part\")", "Instance.new(\"Motor6D\")", "for _, role in ipairs(ROLES) do"):
            self.assertNotIn(gone, beta, gone)
        self.assertIn("function CastRigs.start()", beta)
        self.assertIn("if started then", beta)
        spec = r"""
local first = CastRigs.start()
local second = CastRigs.start()
want(first == 0 and second == 0, "CastRigs.start returns 0 rigs twice")
want(#OUTPUT == 1, "CastRigs prints once, got " .. tostring(#OUTPUT))
realPrint("PASS NPC P2 R03")
"""
        shim = (
            "local function want(ok, what) if not ok then error('BAD ' .. what) end end\n"
            "local OUTPUT = {}\nlocal realPrint = print\n"
            "print = function(...) table.insert(OUTPUT, table.concat({ ... }, ' ')) end\n"
        )
        h.run_text(shim, beta, spec, "PASS NPC P2 R03", "return CastRigs")


if __name__ == "__main__":
    unittest.main()
