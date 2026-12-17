"""Pass 18 round 14: the map Guidance copy lacks the already-active quest notice."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.map_accept = self.map[
            self.map.index("function Guidance.accept("):
            self.map.index("-- ---------------------------------------------------------------- the events the counts follow")
        ]

    def test_map_accept_says_already_active_without_save(self) -> None:
        self.assertIn("if s.accepted then", self.map_accept)
        self.assertIn('if step.key == "first_seam" and not (s.awarded[1] == true) then', self.map_accept)
        self.assertIn('player:SetAttribute("BETA_Toast", "Quest already active: " .. tostring(step.title))', self.map_accept)
        self.assertIn('player:SetAttribute("BETA_ToastAt", os.clock())', self.map_accept)
        self.assertIn("return false", self.map_accept)
        self.assertNotIn("questToast", self.map_accept)

    def test_beta_and_map_still_send_accepted_notice(self) -> None:
        for block in (self.beta, self.map_accept):
            self.assertIn('"Quest accepted: " .. step.title', block)
            self.assertIn('SetAttribute("BETA_ToastAt", os.clock())', block)


if __name__ == "__main__":
    unittest.main()
