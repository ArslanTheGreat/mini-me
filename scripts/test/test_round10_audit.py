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
    def test_hg_foot_ik_is_retired_with_no_limb_c0_writer(self) -> None:
        raw = read(CLIENT / "HGFootIK.luau")
        text = "\n".join(line.split("--", 1)[0] for line in raw.splitlines())
        for gone in ("RenderStepped:Connect", "Heartbeat:Connect", ".C0 =", ".C1 =", "Motor6D", "Instance.new"):
            self.assertNotIn(gone, text, "retired HGFootIK still has a writer or loop: " + gone)
        self.assertIn('return "HGFootIK retired"', raw)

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
