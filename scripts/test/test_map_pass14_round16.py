"""Pass 14 round 16: NpcTalk.start sets started=true before creating the remote and wiring, so a wiring throw leaves start permanently skipped."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/NpcTalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function NpcTalk.start()"):]
    def test_remote_created_before_started_true(self) -> None:
        self.assertLess(self.start.index("local remote = ReplicatedStorage:FindFirstChild(NpcTalk.REMOTE)"), self.start.index("started = true"))

    def test_started_after_descendant_wiring(self) -> None:
        self.assertLess(self.start.index("workspace.DescendantAdded:Connect"), self.start.index("started = true"))

    def test_failed_wiring_leaves_start_retryable_simulation(self) -> None:
        self.assertLess(self.start.index("workspace.DescendantAdded:Connect"), self.start.index("started = true"))
        state = {"started": False}
        def start(fail):
            if state["started"]:
                return "already"
            if fail:
                raise RuntimeError("remote failed")
            state["started"] = True
            return "started"
        try:
            start(True)
        except RuntimeError:
            pass
        self.assertFalse(state["started"])
        self.assertEqual("started", start(False))

if __name__ == "__main__":
    unittest.main()
