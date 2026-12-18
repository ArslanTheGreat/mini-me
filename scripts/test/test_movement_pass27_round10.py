"""Movement audit pass 27 round 10: MoveFeel.r6Shoulders scopes shoulder lookup to the Torso (TEST ONLY).

New in pass 27: MoveFeel.r6Shoulders now looks for Motor6D shoulders under the character Torso when present and ignores decoy joints elsewhere on the character.
"""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass27Round10Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        start = f.index("local function r6Shoulders(character)")
        end = f.index("local function publishArms", start)
        fn = f[start:end]
        for token in [
            'local torso = character:FindFirstChild("Torso")',
            'local items = if torso then torso:GetDescendants() else character:GetDescendants()',
            'item:IsA("Motor6D") and (not torso or item.Parent == torso)',
        ]:
            self.assertIn(token, fn)
        self.assertLess(fn.index('local torso = character:FindFirstChild("Torso")'), fn.index("for _, item in ipairs(items) do"))

        def pick(character_desc):
            torso = next((item for item in character_desc if item["name"] == "Torso"), None)
            items = torso["desc"] if torso else character_desc
            found = {}
            for item in items:
                if item.get("motor") and (not torso or item.get("parent", torso) is torso):
                    if item["name"] in ("Left Shoulder", "Right Shoulder"):
                        found[item["name"]] = item
            return found

        torso = {"name": "Torso", "desc": []}
        decoy = {"name": "Left Shoulder", "motor": True, "parent": {"name": "Hat"}}
        real = {"name": "Left Shoulder", "motor": True, "parent": torso}
        torso["desc"].append(real)
        found = pick([decoy, torso])
        self.assertIs(real, found["Left Shoulder"])
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveFeel.luau").read_bytes(),
            (MAP / "Client/MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
