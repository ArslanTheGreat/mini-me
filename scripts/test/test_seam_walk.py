"""Pass 147: a creature body never ends closer than 4.00 studs to a seam.

`src/server/SeamWalk.luau` holds the choice of step and uses no Roblox API, so this test runs that exact
file headless and walks bodies over seam fields that are dense enough to block every straight line.

The test fails if any body that starts clear ends up under 4.00 studs, and it also checks the order the
owner asked for: the wanted step, a slide either way, a step away, then hold.
"""

from __future__ import annotations

import random
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEAM_WALK = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamWalk.luau"
LIFE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureLife.luau"

CLEAR = 4.0


def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.exists():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


LUAU = _luau()

SPEC = r"""
local SeamWalk = require("./SeamWalk")
local CLEAR = 4.0
local seed = 20261213
local function rand()
	seed = (seed * 1103515245 + 12345) % 2147483648
	return seed / 2147483648
end
local function makeSeams(count, half)
	local list = {}
	for i = 1, count do
		list[i] = { x = (rand() * 2 - 1) * half, z = (rand() * 2 - 1) * half }
	end
	return list
end

local checks, bad, holds, moves, steps, slides, aways, escapes = 0, 0, 0, 0, 0, 0, 0, 0
local kinds = {}
for field = 1, 40 do
	local seams = makeSeams(24, 14)
	for body = 1, 60 do
		local hx, hz = (rand() * 2 - 1) * 8, (rand() * 2 - 1) * 8
		local px, pz = hx + (rand() * 2 - 1) * 5, hz + (rand() * 2 - 1) * 5
		if SeamWalk.clearance(px, pz, seams) + 1e-6 >= CLEAR then
			for want = 1, 12 do
				local angle = rand() * math.pi * 2
				local length = 0.2 + rand() * 0.6
				local nx, nz, kind = SeamWalk.next(px, pz, math.cos(angle) * length, math.sin(angle) * length,
					hx, hz, 9, seams, CLEAR)
				checks += 1
				kinds[kind] = (kinds[kind] or 0) + 1
				if kind == "hold" then
					holds += 1
				else
					local gap = SeamWalk.clearance(nx, nz, seams)
					if gap + 1e-6 < CLEAR then
						bad += 1
						if bad <= 3 then
							print(string.format("UNDER %.3f at %.2f,%.2f kind %s", gap, nx, nz, kind))
						end
					end
					-- the body also never leaves its area to dodge
					local dx, dz = nx - hx, nz - hz
					if math.sqrt(dx * dx + dz * dz) > 9 + 1e-6 then
						bad += 1
						print("OUT OF AREA at " .. tostring(nx) .. "," .. tostring(nz))
					end
				end
			end
		end
	end
end
-- the last word: a body that is already inside the clearance is walked out to 4.00 whenever a clear spot
-- within 6 studs of it exists. A field with 20 seams in a 24 stud square has no clear spot at all, so this
-- check uses a field like the mine's: room between the seams.
local pulled, pulledBad, boxed = 0, 0, 0
for field = 1, 30 do
	local seams = makeSeams(10, 20)
	for body = 1, 20 do
		local hx, hz = (rand() * 2 - 1) * 8, (rand() * 2 - 1) * 8
		local seam = seams[1 + math.floor(rand() * #seams)]
		local angle = rand() * math.pi * 2
		local x, z = seam.x + math.cos(angle) * 1.0, seam.z + math.sin(angle) * 1.0
		-- is there a clear spot within 6 studs, inside the body's area?
		local exists = false
		for ring = 1, 12 do
			for index = 1, 16 do
				local a = (index - 1) / 16 * math.pi * 2
				local cx, cz = x + math.cos(a) * ring * 0.5, z + math.sin(a) * ring * 0.5
				local dx, dz = cx - hx, cz - hz
				if math.sqrt(dx * dx + dz * dz) <= 9 and SeamWalk.clearance(cx, cz, seams) + 1e-6 >= CLEAR then
					exists = true
				end
			end
		end
		if exists then
			local nx, nz, gap = SeamWalk.pullOut(x, z, hx, hz, 9, seams, CLEAR)
			pulled += 1
			if SeamWalk.clearance(nx, nz, seams) + 1e-6 < CLEAR then
				pulledBad += 1
				if pulledBad <= 3 then
					print(string.format("PULL under %.3f from %.3f", SeamWalk.clearance(nx, nz, seams),
						SeamWalk.clearance(x, z, seams)))
				end
			end
		else
			boxed += 1
		end
	end
end
print(string.format("pullOut: %d cases with a clear spot, %d under %.2f; %d boxed in", pulled, pulledBad, CLEAR, boxed))
if pulledBad > 0 then bad += pulledBad end

steps = kinds.step or 0
slides = kinds.slide or 0
aways = kinds.away or 0
escapes = kinds.escape or 0
print(string.format("checks %d, under %d, kinds step %d slide %d away %d escape %d hold %d",
	checks, bad, steps, slides, aways, escapes, holds))
print("Verdict " .. ((bad == 0) and "PASS" or "FAIL"))
"""


class SeamWalkTest(unittest.TestCase):
    def test_no_body_ends_under_four_studs(self) -> None:
        if LUAU is None:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "SeamWalk.luau").write_text(SEAM_WALK.read_text(encoding="utf-8"), encoding="utf-8")
            spec = Path(tmp) / "walk.spec.luau"
            spec.write_text(SPEC, encoding="utf-8")
            run = subprocess.run([LUAU, str(spec)], capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stderr or run.stdout)
        self.assertIn("Verdict PASS", run.stdout, run.stdout)

    def test_the_order_is_the_one_the_owner_asked_for(self) -> None:
        source = SEAM_WALK.read_text(encoding="utf-8")
        # 1 the wanted step, 2 and 3 the two tangents, 4 away, 5 the escape, 6 hold
        wanted = source.index("local nx, nz, gap = try(px + wx, pz + wz)")
        slides = source.index("local tx, tz = -wz / length * length, wx / length * length")
        away = source.index("local ax, az = hx - px, hz - pz")
        escape = source.index("for index = 1, SeamWalk.NEIGHBOURS do")
        hold = source.rindex('return px, pz, "hold"')
        self.assertLess(wanted, slides, "the wanted step comes first")
        self.assertLess(slides, away, "the two slides come before the step away")
        self.assertLess(away, escape, "the escape comes after the step away")
        self.assertLess(escape, hold, "hold is the last answer")
        self.assertIn('return nx, nz, "slide", gap', source)
        self.assertIn('return nx, nz, "away", gap', source)
        self.assertIn('return bestX, bestZ, "escape", bestGap', source)
        self.assertIn("SeamWalk.CLEAR = 4", source)

    def test_the_creature_uses_it_and_records_the_frames_it_held(self) -> None:
        life = LIFE.read_text(encoding="utf-8")
        self.assertIn('require(script.Parent:WaitForChild("SeamWalk"))', life)
        self.assertIn("SeamWalk.next(position.X, position.Z, want.X, want.Z", life)
        self.assertIn('model:SetAttribute("HG_Held", entry.held)', life)
        self.assertIn('model:SetAttribute("HG_Clear", gap)', life)
        self.assertIn('model:SetAttribute("HG_Step", how)', life)
        self.assertIn('entry.held += 1', life)
        # the old "refuse the step and hold" path is gone
        self.assertNotIn("nextPosition = position", life)


if __name__ == "__main__":
    unittest.main()
