"""NPC pass 50 round 18: page attributes publish before the box opens so no frame shows a stale page."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import H, client_pair, both_text


class NpcPass50Round18(unittest.TestCase):
    def test_round18_fault(self) -> None:
        code = H.code_only(both_text(client_pair('TalkBox.luau')))
        say = code[code.index('function TalkBox.say(name, lines)'):code.index('build()\nplace()')]
        self.assertIn('box:SetAttribute("TalkPage", 1)', say)
        self.assertIn('box:SetAttribute("TalkPages", pages)', say)
        self.assertLess(say.index('box:SetAttribute("TalkPage", 1)'), say.index('box.Visible = true'))
        self.assertLess(say.index('box:SetAttribute("TalkPages", pages)'), say.index('box.Visible = true'))


if __name__ == '__main__':
    unittest.main()
