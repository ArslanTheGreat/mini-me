"""Pass 1 round 10: first-load no-pickaxe notice is muted through the hand-back window."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICK = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round10Test(unittest.TestCase):
    def test_initial_notice_mute_before_first_watch(self) -> None:
        code = strip_comments(PICK.read_text(encoding="utf-8"))
        self.assertIn("local noticeMutedUntil = 0", code)
        self.assertIn("noticeMutedUntil = os.clock() + 1.0", code)
        first = code.index("noticeMutedUntil = os.clock() + 1.0")
        watch = code.index("if player.Character then\n\twatch(player.Character)")
        self.assertLess(first, watch, "first-load mute must be set before the initial watch")
        self.assertIn("os.clock() >= noticeMutedUntil", code)


if __name__ == "__main__":
    unittest.main()
