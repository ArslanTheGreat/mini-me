"""Pass 14 round 11: GirlCards.start returns early when remotes already exist without binding revealEvent and changedEvent, so pushes and reveals stay silent."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlCards.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Cards.start()"):]
    def test_existing_reveal_is_bound(self) -> None:
        self.assertIn('revealEvent = folder:FindFirstChild("Reveal")', self.start)

    def test_existing_changed_is_bound_before_return(self) -> None:
        self.assertIn('changedEvent = folder:FindFirstChild("Changed")', self.start)
        self.assertLess(self.start.index('changedEvent = folder:FindFirstChild("Changed")'), self.start.index('print("[Cards] remotes already in place, start skipped")'))

    def test_early_start_simulation(self) -> None:
        self.assertIn('revealEvent = folder:FindFirstChild("Reveal")', self.start)
        events = {"reveal": None, "changed": None}
        folder = {"State": 1, "SetParty": 1, "SetMode": 1, "Reveal": "r", "Changed": "c"}
        def start():
            if folder.get("State") and folder.get("SetParty") and folder.get("Reveal") and folder.get("Changed"):
                events["reveal"] = folder.get("Reveal")
                events["changed"] = folder.get("Changed")
                return "Cards already started"
            return "built"
        self.assertEqual("Cards already started", start())
        self.assertEqual("r", events["reveal"])
        self.assertEqual("c", events["changed"])

if __name__ == "__main__":
    unittest.main()
