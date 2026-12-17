"""Pass 17 round 1: Guidance.accept gives no Quest accepted notice on the HUD."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA / "server" / "Guidance.luau")
        self.map = text(MAP / "Server" / "Guidance.luau")
        self.accept = self.beta[
            self.beta.index("function Guidance.accept("):
            self.beta.index("-- ---------------------------------------------------------------- the events the counts follow")
        ]

    def test_accept_sets_quest_accepted_toast(self) -> None:
        self.assertIn('player:SetAttribute("BETA_Toast", "Quest accepted: " .. step.title)', self.accept)
        self.assertIn('player:SetAttribute("BETA_ToastAt", os.clock())', self.accept)
        self.assertLess(self.accept.index('SetAttribute("BETA_Toast"'), self.accept.index("publish(player)"))
        self.assertLess(self.accept.index('SetAttribute("BETA_ToastAt"'), self.accept.index("advance(player)"))

    def test_map_copy_sets_same_toast(self) -> None:
        block = self.map[
            self.map.index("function Guidance.accept("):
            self.map.index("-- ---------------------------------------------------------------- the events the counts follow")
        ]
        self.assertIn('player:SetAttribute("BETA_Toast", "Quest accepted: " .. step.title)', block)
        self.assertIn('player:SetAttribute("BETA_ToastAt", os.clock())', block)
        self.assertLess(block.index('SetAttribute("BETA_Toast"'), block.index("publish(player)"))
        self.assertLess(block.index('SetAttribute("BETA_ToastAt"'), block.index("advance(player)"))

    def test_accept_notice_simulation(self) -> None:
        state = {"accepted": False, "step": 1}
        step = {"title": "TAKE THE CORE"}
        attrs = {}

        def accept() -> bool:
            if not step or state["accepted"]:
                return False
            state["accepted"] = True
            attrs["BETA_Toast"] = "Quest accepted: " + step["title"]
            attrs["BETA_ToastAt"] = 12.5
            return True

        self.assertTrue(accept())
        self.assertEqual("Quest accepted: TAKE THE CORE", attrs["BETA_Toast"])
        self.assertEqual(12.5, attrs["BETA_ToastAt"])
        self.assertFalse(accept())


if __name__ == "__main__":
    unittest.main()
