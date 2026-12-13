"""The finishing window, offline, with a fake bridge. No place, no Play, no screenshots.

Four tests: a differing row stops it before any write, a held lock stops it, a clean run prints the five counts and
the six paths in order, and a bad diff refuses the success line.
"""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import finish_repair  # noqa: E402


class FakeBridge:
    """Stands in for the place. Records every write, answers the four calls the pass makes."""

    def __init__(self, save_answer: str = "saved BETA v421", diff: str = "added 48 removed 0 moved 0 resized 0",
                 state: str = "Play") -> None:
        self.writes = 0
        self.saves = 0
        self.snapshots: list[str] = []
        self.captures: list[str] = []
        self.luau_calls: list[str] = []
        self._save_answer = save_answer
        self._diff = diff
        self._state = state

    def luau(self, code: str, datamodel: str = "Edit") -> str:
        self.writes += 1
        self.luau_calls.append(datamodel)
        if "LocalAtmosphere" in code:
            return "air true density 0.18 haze 2.40 | sky HG_Sky"
        if "Shapes.start" in code:
            return "spots 39 trunks 36 crowned 36 bare 3 | bare names T04, T12, T27"
        return "stood 0,0,0 | camera 1,2,3"

    def state(self) -> str:
        return f"- Current Studio Mode: {self._state}"

    def play(self, start: bool) -> str:
        self.writes += 1
        return "Game Started" if start else "Game Stopped"

    def capture(self, path: Path) -> list[Path]:
        self.captures.append(path.name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"picture")
        return [path]

    def snapshot(self, name: str) -> bool:
        self.snapshots.append(name)
        return True

    def snapshot_diff(self, before: str, after: str) -> str:
        return "parts: 20910 -> 20958\n" + self._diff

    def save(self) -> str:
        self.writes += 1
        self.saves += 1
        return self._save_answer


def run(bridge: FakeBridge, root: Path, compared: list[str] | None = None) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = finish_repair.run(bridge=bridge, root=root, pictures=root / "captures", compared=compared)
    return code, out.getvalue()


class WindowTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "SAVE-LOCK.md").write_text(
            "# Who may save BETA right now\n\nHOLDER: nobody\nSINCE: -\nEXPIRES: -\nNOTE: free\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_a_differing_row_stops_it_before_any_write(self) -> None:
        bridge = FakeBridge()
        nine = [f"projects/hidden-gems-beta/src/{name}" for name in
                ("shared/CardArt", "shared/Pickaxe", "server/Claim", "server/GirlCards", "server/NpcTalk",
                 "client/HudClient", "client/RushHud", "client/TalkBox", "client/VillageReveal")]
        code, printed = run(bridge, self.root, compared=nine)
        self.assertEqual(1, code)
        self.assertEqual(0, bridge.writes, "it touched the place although a row differed")
        self.assertEqual(0, bridge.saves)
        self.assertEqual(0, len(bridge.captures))
        for name in ("CardArt", "Pickaxe", "Claim", "GirlCards", "NpcTalk", "HudClient", "RushHud", "TalkBox",
                     "VillageReveal"):
            self.assertIn(name, printed)
        self.assertIn("Nothing was written and nothing was saved", printed)

    def test_a_held_lock_stops_it(self) -> None:
        (self.root / "SAVE-LOCK.md").write_text(
            "# Who may save BETA right now\n\nHOLDER: STUDIO\nSINCE: 2026-12-13 10:00\nEXPIRES: 2026-12-13 13:00\n",
            encoding="utf-8")
        bridge = FakeBridge()
        code, printed = run(bridge, self.root, compared=[])
        self.assertEqual(3, code)
        self.assertEqual(0, bridge.writes, "it wrote while another holder had the lock")
        # The tool lowercases the holder when it reads the lock and prints that name. The test used to
        # want the file's own case; the name is what matters, not its case.
        self.assertIn("studio", printed.lower())
        self.assertIn("Not my window", printed)

    def test_a_clean_run_prints_the_five_counts_and_the_six_paths_in_order(self) -> None:
        bridge = FakeBridge()
        code, printed = run(bridge, self.root, compared=[])
        self.assertEqual(0, code, printed)
        for word in ("spots 39", "trunks 36", "crowned 36", "bare 3", "T04, T12, T27"):
            self.assertIn(word, printed)
        order = [name for name in ("door", "wall", "sky", "card", "chibi", "crown")
                 if f"p161-{name}.png" in printed]
        self.assertEqual(["door", "wall", "sky", "card", "chibi", "crown"], order, "the six shots are out of order")
        self.assertEqual(6, len(bridge.captures))
        self.assertEqual(1, bridge.saves, "one save, no more")
        self.assertEqual(["before-p161", "after-p161"], bridge.snapshots)
        self.assertIn("FINISHED", printed)
        self.assertIn("v421", printed)

    def test_a_bad_diff_refuses_the_success_line(self) -> None:
        bridge = FakeBridge(diff="added 900 removed 12 moved 0 resized 4")
        code, printed = run(bridge, self.root, compared=[])
        self.assertEqual(4, code)
        self.assertNotIn("FINISHED", printed)
        self.assertIn("THE DIFF IS NOT WHAT THIS PASS MEANT TO DO", printed)

    def test_it_never_publishes_and_the_cameras_live_in_the_file(self) -> None:
        text = Path(finish_repair.__file__).read_text(encoding="utf-8")
        self.assertNotIn("publish", text.lower().replace("never publishes", ""))
        self.assertEqual(6, len(finish_repair.SHOTS))
        for shot in finish_repair.SHOTS:
            self.assertEqual({"name", "what", "stand", "camera", "look"}, set(shot))


if __name__ == "__main__":
    unittest.main()
