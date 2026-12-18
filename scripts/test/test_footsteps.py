"""Footsteps: hard-ground clip-clop, soft ground unchanged, and sounds on the contact frames.

Reads the Luau source and the MoveClip contact model. Runs the real contact-crossing helper
with the luau binary when it is present. No Studio and no playtest.
"""

from __future__ import annotations

import math
import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
FOOT = SRC / "client" / "FootDust.luau"
MOVECLIP = SRC / "shared" / "MoveClip.luau"
SPRINTWIND = SRC / "client" / "SprintWind.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def config_block(text: str) -> str:
    match = re.search(r"FootDust\.CONFIG\s*=\s*\{(.*?)\n\}\n", text, re.S)
    if not match:
        raise AssertionError("FootDust.CONFIG is missing")
    return match.group(1)


def numbers(text: str, name: str) -> list[float]:
    match = re.search(rf"\b{name}\s*=\s*\{{([^}}]+)\}}", text)
    if not match:
        raise AssertionError(f"{name} is missing")
    return [float(v) for v in re.findall(r"-?[\d.]+", match.group(1))]


def number(text: str, name: str) -> float:
    match = re.search(rf"\b{name}\s*=\s*(-?[\d.]+)", text)
    if not match:
        raise AssertionError(f"{name} is missing")
    return float(match.group(1))


def gait(text: str, name: str) -> dict[str, object]:
    match = re.search(
        rf"\b{name}\s*=\s*\{{\s*frames\s*=\s*(\d+),\s*contacts\s*=\s*\{{\s*([\d.]+),\s*([\d.]+)\s*\}}\s*\}}",
        text,
    )
    if not match:
        raise AssertionError(f"{name} gait is missing")
    return {
        "frames": int(match.group(1)),
        "contacts": (float(match.group(2)), float(match.group(3))),
    }


def local_function(text: str, name: str) -> str:
    marker = "local function %s(" % name
    start = text.index(marker)
    end = text.index("\nend", start) + len("\nend")
    return text[start:end]


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def moveclip_contacts() -> tuple[dict[str, dict[str, float]], dict[str, tuple[float, float]]]:
    """Read the walk and run cycles and derive the two contacts from MoveClip's lift curves."""
    raw = MOVECLIP.read_text(encoding="utf-8")
    code = strip_comments(raw)
    cycle = re.search(r"MoveClip\.CYCLE\s*=\s*\{(.*?)\n\}", code, re.S)
    if not cycle:
        raise AssertionError("MoveClip.CYCLE is missing")
    cycles: dict[str, dict[str, float]] = {}
    for name in ("walk", "run"):
        found = re.search(rf"\b{name}\s*=\s*(\d+)\s*/\s*(\d+)", cycle.group(1))
        if not found:
            raise AssertionError(f"MoveClip.CYCLE.{name} is missing")
        cycles[name] = {"frames": float(found.group(1)), "fps": float(found.group(2)),
                        "seconds": float(found.group(1)) / float(found.group(2))}
    if "math.sin(tau * p - math.pi / 2)" not in code or "math.sin(tau * p + math.pi / 2)" not in code:
        raise AssertionError("MoveClip lift curves changed")

    tau = math.pi * 2
    lift_left = lambda p: max(0.0, math.sin(tau * p - math.pi / 2))
    lift_right = lambda p: max(0.0, math.sin(tau * p + math.pi / 2))

    def landing(fn) -> float:
        started = False
        for i in range(1, 10000):
            p = i / 10000
            value = fn(p)
            if value > 1e-6:
                started = True
            elif started and value <= 1e-9:
                return p
        raise AssertionError("no landing phase found")

    right_phase = landing(lift_right)
    left_phase = landing(lift_left)
    contacts = {
        "walk": (right_phase * cycles["walk"]["frames"], left_phase * cycles["walk"]["frames"]),
        "run": (right_phase * cycles["run"]["frames"], left_phase * cycles["run"]["frames"]),
    }
    return cycles, contacts


class FootstepsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = FOOT.read_text(encoding="utf-8")
        self.code = strip_comments(self.raw)
        self.config = config_block(self.raw)
        self.wind = SPRINTWIND.read_text(encoding="utf-8")
        self.cycles, self.clip_contacts = moveclip_contacts()

    def test_code_contacts_match_the_plan_frames(self) -> None:
        # MoveClip walk 24 frames at 30 fps, run 18 frames at 30 fps. The lift curves put the
        # right foot down at phase 0.25 and the left at 0.75, so the contacts are 6/18 and 4.5/13.5.
        self.assertEqual(24.0, self.cycles["walk"]["frames"])
        self.assertEqual(30.0, self.cycles["walk"]["fps"])
        self.assertEqual(18.0, self.cycles["run"]["frames"])
        self.assertEqual(30.0, self.cycles["run"]["fps"])
        self.assertEqual((6.0, 18.0), self.clip_contacts["walk"])
        self.assertEqual((4.5, 13.5), self.clip_contacts["run"])

        self.assertEqual(30.0, number(self.config, "fps"))
        self.assertEqual(24, gait(self.config, "walk")["frames"])
        self.assertEqual((6.0, 18.0), gait(self.config, "walk")["contacts"])
        self.assertEqual(18, gait(self.config, "sprint")["frames"])
        self.assertEqual((4.5, 13.5), gait(self.config, "sprint")["contacts"])
        self.assertEqual(18.0, number(self.config, "walkSpeed"))
        self.assertEqual(26.0, number(self.config, "sprintSpeed"))

    def test_contact_intervals_are_point_four_and_point_three(self) -> None:
        fps = number(self.config, "fps")
        walk = gait(self.config, "walk")
        sprint = gait(self.config, "sprint")
        walk_interval = (walk["contacts"][1] - walk["contacts"][0]) / fps
        sprint_interval = (sprint["contacts"][1] - sprint["contacts"][0]) / fps
        self.assertAlmostEqual(0.400, walk_interval, places=9)
        self.assertAlmostEqual(0.300, sprint_interval, places=9)
        self.assertAlmostEqual(walk_interval, 0.400, places=9)
        # Whole cycles: 24 frames walk = 0.8 s, 18 frames sprint = 0.6 s.
        self.assertAlmostEqual(0.8, walk["frames"] / fps, places=9)
        self.assertAlmostEqual(0.6, sprint["frames"] / fps, places=9)
        self.assertIn('folder:SetAttribute("ContactWalk"', self.code)
        self.assertIn('folder:SetAttribute("ContactSprint"', self.code)
        self.assertIn("contactFrames(prev, nextPhase)", self.code)
        self.assertNotIn("state.clock >= interval", self.code)
        self.assertNotIn("CONFIG.walkRate", self.code)

    def test_the_real_contact_crossing_fires_on_walk_sprint_and_burst(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        walk = gait(self.config, "walk")
        sprint = gait(self.config, "sprint")
        fps = number(self.config, "fps")
        spec = f"""-- test_footsteps: the real contact crossing from FootDust.
local CONFIG = {{
\twalk = {{ frames = {walk['frames']}, contacts = {{ {walk['contacts'][0]}, {walk['contacts'][1]} }} }},
\tsprint = {{ frames = {sprint['frames']}, contacts = {{ {sprint['contacts'][0]}, {sprint['contacts'][1]} }} }},
}}
{local_function(self.code, "crossed")}

{local_function(self.code, "contactFrames")}

assert(select(1, contactFrames(0.24, 0.26)) == true, "right contact at 0.25")
assert(select(2, contactFrames(0.24, 0.26)) == false, "left contact must not fire at 0.25")
assert(select(2, contactFrames(0.74, 0.76)) == true, "left contact at 0.75")
assert(select(1, contactFrames(0.74, 0.76)) == false, "right contact must not fire at 0.75")
assert(select(1, contactFrames(0.76, 0.24)) == false, "0.76 to 0.24 crosses neither contact")
assert(select(2, contactFrames(0.76, 0.24)) == false, "0.76 to 0.24 crosses neither contact")
assert(select(1, contactFrames(0.95, 0.30)) == true, "wrap across right contact")
assert(select(2, contactFrames(0.95, 0.30)) == false, "wrap across right must not fire left")
assert(select(2, contactFrames(0.70, 0.05)) == true, "wrap across left contact")
assert(select(1, contactFrames(0.70, 0.05)) == false, "wrap across left must not fire right")
assert(select(1, contactFrames(0.25, 0.30)) == false, "no repeat after the contact")
assert(select(2, contactFrames(0.75, 0.80)) == false, "no repeat after the left contact")

local function run(cycle, seconds, label)
\tlocal phase, t, dt, steps = 0, 0, 1 / 60, 0
\tlocal rights, lefts = {{}}, {{}}
\tfor _ = 1, math.floor(seconds * 60 + 0.5) do
\t\tlocal prev = phase
\t\tlocal nextPhase = (phase + dt / cycle) % 1
\t\tlocal r, l = contactFrames(prev, nextPhase)
\t\tt += dt
\t\tif r then table.insert(rights, t); steps += 1 end
\t\tif l then table.insert(lefts, t); steps += 1 end
\t\tphase = nextPhase
\tend
\tassert(#rights == #lefts, label .. " feet must alternate")
\tlocal interval = #rights > 1 and (rights[2] - rights[1]) or 0
\tlocal alternate = (#lefts > 0 and #rights > 0) and (lefts[1] - rights[1]) or 0
\tprint(string.format("CONTACT %s steps=%d right=%d left=%d interval=%.4f alternate=%.4f firstR=%.4f firstL=%.4f",
\t\tlabel, steps, #rights, #lefts, interval, alternate,
\t\t	rights[1] or 0, lefts[1] or 0))
\treturn #rights, #lefts, interval, alternate
end

local wR, wL, wInt = run({walk['frames'] / fps}, 2.4, "walk")
local sR, sL, sInt = run({sprint['frames'] / fps}, 1.8, "sprint")
assert(wR == 3 and wL == 3, "walk should have 3 right and 3 left contacts in 2.4 s")
assert(sR == 3 and sL == 3, "sprint should have 3 right and 3 left contacts in 1.8 s")
assert(math.abs(wInt - 0.8) < 0.01, "walk same-foot interval is one cycle 0.8 s")
assert(math.abs(sInt - 0.6) < 0.01, "sprint same-foot interval is one cycle 0.6 s")
print("FOOT CONTACT OK")
"""
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "foot_contacts.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        out = (run.stdout + run.stderr).strip()
        self.assertEqual(0, run.returncode, out)
        self.assertIn("FOOT CONTACT OK", out)
        self.assertIn("CONTACT walk steps=6 right=3 left=3 interval=0.8000 alternate=0.4000", out)
        self.assertIn("CONTACT sprint steps=6 right=3 left=3 interval=0.6000 alternate=0.3000", out)

        # Burst speed 29 clamps to the sprint cycle, so its contact interval is also 0.300 s.
        self.assertIn("math.clamp((speed - CONFIG.walkSpeed) / (CONFIG.sprintSpeed - CONFIG.walkSpeed), 0, 1)",
                      self.code)
        self.assertIn("local frames = CONFIG.walk.frames + (CONFIG.sprint.frames - CONFIG.walk.frames) * k", self.code)
        self.assertIn("local cycle = frames / CONFIG.fps", self.code)
        k = min(1.0, max(0.0, (29.0 - 18.0) / (26.0 - 18.0)))
        burst_cycle = (24 + (18 - 24) * k) / 30
        self.assertAlmostEqual(0.6, burst_cycle, places=9)
        self.assertAlmostEqual(0.300, burst_cycle / 2, places=9)

    def test_hard_ground_has_a_clip_clop_and_soft_keeps_its_sound(self) -> None:
        self.assertIn('soundId = "rbxassetid://9064714296"', self.config)
        self.assertEqual(0.35, number(self.config, "soundVolume"))
        self.assertEqual([0.92, 0.96, 1.00, 1.04], numbers(self.config, "soundPitch"))

        self.assertIn('hardSoundId = "rbxassetid://9065052688"', self.config)
        hard_pitch = numbers(self.config, "hardPitch")
        self.assertGreaterEqual(len(hard_pitch), 3, "hard pitch must vary per step")
        self.assertGreaterEqual(len(set(hard_pitch)), 3)
        self.assertLess(max(hard_pitch) - min(hard_pitch), 0.2, "pitch change must stay slight")
        self.assertIn("pitches[state.pitch]", self.code)
        self.assertIn("chosen.PlaybackSpeed = pitches[state.pitch]", self.code)

        whoosh = number(self.wind, "soundVolume")
        hard_volume = number(self.config, "hardSoundVolume")
        self.assertGreater(hard_volume, 0.0)
        self.assertLess(hard_volume, whoosh, "hard footstep volume must sit under the wind whoosh")

    def test_surface_check_is_stone_and_wood_only(self) -> None:
        table = self.config[self.config.index("hardMaterials = {"):]
        hard = set(re.findall(r"^\s*(\w+)\s*=\s*true\s*,", table, re.M))
        for name in ("Stone", "Slate", "Basalt", "Granite", "Marble", "Limestone", "Rock",
                     "Sandstone", "Brick", "Cobblestone", "Concrete", "Pavement", "Asphalt",
                     "Wood", "WoodPlanks"):
            self.assertIn(name, hard, f"{name} must be hard ground")
        for name in ("Grass", "LeafyGrass", "Ground", "Mud", "Sand", "Snow"):
            self.assertNotIn(name, hard, f"{name} must keep the soft step")
        self.assertIn("local function isHard(material): boolean", self.code)
        self.assertIn("CONFIG.hardMaterials[material.Name] == true", self.code)
        self.assertIn("local hard = isHard(material)", self.code)
        self.assertIn("onStep(character, root, humanoid.FloorMaterial, side)", self.code)
        self.assertIn("local point, normal, material = landingSurface(character, root)", self.code)
        self.assertIn("return hit.Position, hit.Normal, hit.Material", self.code)

    def test_two_sounds_are_pooled_once_and_the_contact_side_is_reported(self) -> None:
        build = self.code[self.code.index("local function build()"): self.code.index("local function puff(")]
        self.assertEqual(2, build.count('Instance.new("Sound")'))
        self.assertIn("hardSound.Name = \"HardStep\"", build)
        self.assertIn('folder:SetAttribute("Sounds", 2)', build)
        self.assertIn('folder:SetAttribute("HardSoundId", CONFIG.hardSoundId)', build)
        self.assertIn('folder:SetAttribute("SoftSoundId", CONFIG.soundId)', build)
        self.assertIn("local chosen = if hard and hardSound then hardSound else sound", self.code)
        self.assertIn("local hard = isHard(material)", self.code)
        self.assertIn("local side = if rightHit then \"Right\" else \"Left\"", self.code)
        self.assertIn("local at, name = footAt(character, root, side)", self.code)
        self.assertIn("local wantedName = side .. \" Leg\"", self.code)
        self.assertIn("for _, legName in ipairs({ \"Left Leg\", \"Right Leg\" }) do", self.code)
        self.assertIn('folder:SetAttribute("LastContact", side or "")', self.code)
        self.assertIn('folder:SetAttribute("LastSurface", tostring(material or "nil"))', self.code)
        self.assertIn('folder:SetAttribute("LastHard", hard)', self.code)
        self.assertIn('folder:SetAttribute("HardSteps", counts.hardSteps)', self.code)
        self.assertIn('folder:SetAttribute("SoftSteps", counts.softSteps)', self.code)
        self.assertIn("counts.hardSteps += 1", self.code)
        self.assertIn("counts.softSteps += 1", self.code)

    def test_standing_still_triggers_no_step_and_each_contact_is_one_short_sound(self) -> None:
        # Standing still or drifting below the walk threshold resets the gait and silences both sounds,
        # so no contact can fire and no long clip keeps playing after the player stops.
        self.assertIn("local function canStep(speed: number, grounded: boolean): boolean", self.code)
        # Movement pass 30 (3aee71c4): canStep converts once with tonumber, falls back to 0 and rejects non-finite speed.
        self.assertIn("local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end; return s >= CONFIG.minStepSpeed", self.code)
        min_speed = number(self.config, "minStepSpeed")
        self.assertGreater(min_speed, number(self.config, "quietSpeed"), "a small drift must not step")
        self.assertLess(min_speed, number(self.config, "walkSpeed"), "a real walk still steps")
        step_fn = local_function(self.code, "step")
        gate = "if not grounded or not canStep(speed, grounded) then"
        self.assertIn(gate, step_fn)
        quiet = step_fn[step_fn.index(gate):]
        quiet = quiet[:quiet.index("\n\tend")]
        self.assertIn("state.phase = 0", quiet, "a stopped player keeps a stale contact phase")
        self.assertIn("stopStepSounds()", quiet, "a stopped player leaves the sound running")

        # One contact plays at most one short sound: the two long GMod step clips are cut to a short
        # window, never looped, and stopped before the next contact or when movement stops.
        window = number(self.config, "soundSeconds")
        self.assertGreater(window, 0.0)
        self.assertLessEqual(window, 0.28, "the window must end before the 0.300 s sprint contact")
        self.assertIn("sound.Looped = false", self.code)
        self.assertIn("hardSound.Looped = false", self.code)
        on_step = local_function(self.code, "onStep")
        self.assertEqual(1, on_step.count("playStep(hard)"), "one contact played more than one sound")
        play = local_function(self.code, "playStep")
        self.assertEqual(1, play.count(":Play()"), "one contact must start only one sound")
        self.assertIn("stopStepSounds()", play, "a new contact does not stop the previous step")
        self.assertIn("task.delay(CONFIG.soundSeconds", play,
                      "the long stock clip is not cut to a short window")
        self.assertIn("chosen:Stop()", play, "the long stock clip is never stopped")
        self.assertLess(play.index("stopStepSounds()"), play.index(":Play()"),
                        "the previous sound must stop before the new sound plays")
        self.assertIn('folder:SetAttribute("SoundSeconds", CONFIG.soundSeconds)', self.code)
        self.assertIn('folder:SetAttribute("MinStepSpeed", CONFIG.minStepSpeed)', self.code)

        # The real canStep helper: standing still, a small drift and the air all return false.
        binary = luau_binary()
        if binary:
            spec = f"""-- test_footsteps: standing still, drift and air never step.
local CONFIG = {{ minStepSpeed = {min_speed} }}
{local_function(self.code, "canStep")}

assert(canStep(0.0, true) == false, "standing still must not step")
assert(canStep({number(self.config, "quietSpeed")}, true) == false, "quiet drift must not step")
assert(canStep({min_speed - 0.01}, true) == false, "below walk threshold must not step")
assert(canStep(18.0, true) == true, "a real walk steps")
assert(canStep(26.0, true) == true, "a real sprint steps")
assert(canStep(18.0, false) == false, "the air must not step")
print("FOOT SOUND GATE OK")
"""
            with tempfile.TemporaryDirectory() as folder:
                path = pathlib.Path(folder) / "foot_gate.spec.luau"
                path.write_text(spec, encoding="utf-8")
                run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
            out = (run.stdout + run.stderr).strip()
            self.assertEqual(0, run.returncode, out)
            self.assertIn("FOOT SOUND GATE OK", out)


if __name__ == "__main__":
    unittest.main()
