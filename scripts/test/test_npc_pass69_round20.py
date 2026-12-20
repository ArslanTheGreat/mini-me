"""NPC pass 69 round 20: Full contract: hash guard, byte pairs and 51 green."""

import unittest
import unittest
from npc_pass63_helpers import GUIDANCE_BETA, GUIDANCE_MAP, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, PAIRS, guard_changed, manifest, read, sha256
from npc_pass69_helpers import run_all_51


class NpcPass69Round20(unittest.TestCase):
    def test_full_contract(self):
        recorded = manifest()["files"]
        self.assertEqual(len(recorded), 26)
        self.assertEqual(len(set(path.rsplit("/", 1)[-1].rsplit(".", 1)[0] for path in recorded)), 13)
        self.assertEqual(guard_changed({path: sha256(path) for path in recorded}, recorded), [])
        self.assertEqual(recorded[HUD_LAYOUT_BETA], "ffa0c3ee62ca22f34ba1b8826e7eee3f38bb842017435e178fb2efcf61fa2631")
        self.assertEqual(recorded[GUIDANCE_BETA], "ca1fdb4e67b23ffed3b489eb670513fbf28f553c021040cdaf664f8ecb80e72e")
        for name in ("People.luau", "NpcTalk.luau", "TalkBox.luau"):
            beta, mp = PAIRS[name]
            self.assertEqual(read(beta), read(mp), name)
        result = run_all_51()
        self.assertEqual(result["ran"], 51)
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
