"""Round 10 audit guards: foot IK runs no permanent loop and FootIK cleans up its instances.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round10Audit(unittest.TestCase):
    def test_hg_foot_ik_connects_only_while_a_flag_is_true(self) -> None:
        text = read(CLIENT / "HGFootIK.luau")
        for phrase in ("local loopConn = nil", "local function wantsIK(): boolean",
                       'return flag("HG_RigIK") or flag("HG_FootIK")',
                       "\t\t\tloopConn = RunService.RenderStepped:Connect(stepAll)",
                       "\t\tloopConn:Disconnect()\n\t\tloopConn = nil",
                       'ReplicatedStorage.DescendantAdded:Connect',
                       'ReplicatedStorage.DescendantRemoving:Connect',
                       'GetPropertyChangedSignal("Value"):Connect(syncLoop)'):
            self.assertIn(phrase, text)
        self.assertNotIn('if flag("HG_RigIK") and rig then', text,
                         "flags must not be polled from a permanent frame loop")
        connect_at = text.index("RunService.RenderStepped:Connect(stepAll)")
        start_at = text.index("local function syncLoop()")
        self.assertGreater(connect_at, start_at, "the frame loop is created inside syncLoop only")
        self.assertEqual(1, text.count("RunService.RenderStepped:Connect"))

    def test_foot_ik_module_has_no_top_level_loop_and_stop_cleans_everything(self) -> None:
        text = read(CLIENT / "FootIK.luau")
        top = text[:text.index("function FootIK.start")]
        self.assertNotIn("Heartbeat:Connect", top)
        self.assertNotIn("RenderStepped:Connect", top)
        stop = text[text.index("function FootIK.stop"):]
        for phrase in ("state.connection:Disconnect()", "control:Destroy()", "target:Destroy()",
                       "states[character] = nil"):
            self.assertIn(phrase, stop)


if __name__ == "__main__":
    unittest.main()
