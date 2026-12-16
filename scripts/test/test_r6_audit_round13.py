"""R6 rebuild audit round 13: the forced walk at low stamina does not report sprint speed.

Source checks plus real Luau simulation of SprintStamina and Parkour. No Studio or Play run exists here.
"""

from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MOVES = SRC / "client" / "PlayerMoves.luau"
PARKOUR = SRC / "shared" / "Parkour.luau"
STAMINA = SRC / "shared" / "SprintStamina.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def body(path: pathlib.Path, name: str) -> str:
    text = path.read_text(encoding="utf-8")
    return re.sub(rf"\nreturn {name}\s*$", "", text)


def run_luau(spec: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "spec.luau"
        path.write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, (run.stdout + run.stderr).strip()


class R6Round13Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.moves = MOVES.read_text(encoding="utf-8")

    def test_parkour_input_speed_is_stamina_aware_while_one_call_and_drain_stay(self) -> None:
        self.assertIn("local wantsSprint = requested and allowed", self.moves)
        self.assertIn("local sprintReady = wantsSprint and not stamina.exhausted and stamina.value > 0", self.moves)
        self.assertIn("speed = if sprintReady then SPRINT_SPEED else WALK_SPEED,", self.moves)
        self.assertNotIn("speed = if wantsSprint then SPRINT_SPEED else WALK_SPEED", self.moves)
        self.assertEqual(1, self.moves.count("Parkour.step("), "one Parkour call site")
        self.assertIn("local staminaSprint = SprintStamina.step(stamina, wantsSprint, dt)", self.moves)
        self.assertIn("local want = wantsSprint and staminaSprint", self.moves)
        self.assertLess(self.moves.index("local sprintReady ="), self.moves.index("Parkour.step("))
        self.assertLess(self.moves.index("Parkour.step("), self.moves.index("SprintStamina.step("))

    def test_empty_bar_forces_walk_until_full_again(self) -> None:
        spec = body(STAMINA, "SprintStamina") + """
local S = SprintStamina
local dt = 1 / 60
local st = S.new()
local frames = 0
while st.value > 0 and frames < 1000 do
  assert(S.step(st, true, dt) == true, "sprint drains while the bar has value")
  frames += 1
end
assert(frames == 480 and st.value == 0 and st.exhausted == true, "8.0 s drain to empty lock")
assert(S.step(st, true, dt) == false, "an empty bar is forced walk")
for _ = 1, 36 do assert(S.step(st, true, dt) == false) end
assert(st.exhausted == true and st.value < 1, "under 0.6 s pause keeps the lock")
for _ = 1, 60 do assert(S.step(st, true, dt) == false) end
assert(st.exhausted == true and st.value > 0 and st.value < 1, "partial refill still forces walk")
local lockedFrames = 0
while st.exhausted and lockedFrames < 1000 do
  assert(S.step(st, true, dt) == false, "walk while locked")
  lockedFrames += 1
end
assert(st.exhausted == false and st.value == 1, "the lock clears only at full")
assert(lockedFrames >= 290, "the bar still needs its full refill time")
assert(S.step(st, true, dt) == true, "sprint resumes after full refill")
print("STAMINA LOCK OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("STAMINA LOCK OK", out)

    def test_forced_walk_speed_does_not_unlock_wallrun(self) -> None:
        spec = body(PARKOUR, "Parkour") + """
local P = Parkour
local function wallrunAt(speed)
  local st = P.new()
  local plan = P.step(st, { grounded = false, speed = speed, wall = { distance = 2, normal = { x = 0, y = 0, z = -1 }, top = 4 } }, 1/60)
  return plan.mode
end
assert(wallrunAt(26) == "wallrun", "sprint speed 26 can start a wallrun")
assert(wallrunAt(18) == "air", "forced walk 18 must not start a wallrun")
local st = P.new()
local plan = P.step(st, { grounded = true, speed = 18, stance = "stand" }, 1/60)
assert(plan.speed == 18 and plan.mode == "ground", "stand walk speed stays 18")
print("SPEED RULE OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("SPEED RULE OK", out)


if __name__ == "__main__":
    unittest.main()
