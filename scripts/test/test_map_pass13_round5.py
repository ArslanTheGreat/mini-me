"""Pass 13 round 5: Cards.start checks State, SetParty and Reveal before skipping, but omits Changed, so a partial remotes folder without Changed is kept and clients wait for it forever."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlCards.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round5(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.start = raw[raw.index("function Cards.start()"):raw.index("local stateFn = Instance.new")]
        self.check = raw[raw.index("function Cards.start()"):raw.index("if folder then")]

    def test_completeness_check_includes_changed(self) -> None:
        self.assertIn('folder:FindFirstChild("Changed")', self.check)

    def test_all_five_remotes_are_checked_before_skip(self) -> None:
        for name in ("State", "SetParty", "Reveal", "Changed"):
            self.assertIn('folder:FindFirstChild("%s")' % name, self.check)
        self.assertLess(self.check.index('FindFirstChild("Changed")'), self.start.index("folder:Destroy()"))

    def test_partial_folder_without_changed_rebuilds_simulation(self) -> None:
        self.assertIn('and folder:FindFirstChild("Changed")', self.check)
        folder = {"State": True, "SetParty": True, "Reveal": True}
        complete = all(folder.get(k) for k in ("State", "SetParty", "Reveal", "Changed"))
        self.assertFalse(complete)


if __name__ == "__main__":
    unittest.main()
