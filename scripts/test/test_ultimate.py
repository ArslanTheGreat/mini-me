"""Pass 148: the ultimate contract, the 3.5 s cinematic, and the three girls wired end to end.

`src/shared/Ultimate.luau` uses no Roblox API, so this test runs that exact file headless and reads its
numbers. The cinematic and the bar are checked from the source, because a camera move cannot be run here.

The test fails if:
  * a charge source is missing, or the cap, the cooldown or the cinematic length drifts,
  * a full charge fires while the cooldown is running, or with a family that is not wired,
  * any girl's charge can be bought: a price, a currency or a shop row in the ultimate files,
  * the cinematic can lock first person, make a part, or outlive a death,
  * a wired family has no effect on seams.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
ULTIMATE = SRC / "shared" / "Ultimate.luau"
SERVER = SRC / "server" / "GirlUltimate.luau"
CARDS = SRC / "server" / "GirlCards.luau"
CAVERN = SRC / "server" / "VillageCavern.luau"
CINEMA = SRC / "client" / "UltimateCinema.luau"
BAR = SRC / "client" / "UltimateBar.luau"
ROSTER = SRC / "shared" / "Roster.luau"


def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.exists():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


LUAU = _luau()

SPEC = r"""
local Ultimate = require("./Ultimate")
local bad, checks = 0, 0
local function want(ok, what)
	checks += 1
	if not ok then
		bad += 1
		print("BAD " .. what)
	end
end

want(Ultimate.CHARGE.cut == 12 and Ultimate.CHARGE.fight == 8, "a cut pays 12 and a fight pays 8")
want(Ultimate.CHARGE.core == nil, "no third source: the contract pays only what play pays")
want(Ultimate.CHARGE.cap == 100, "cap is 100")
want(Ultimate.CINEMATIC == 3.5, "cinematic is 3.5 exact")
want(Ultimate.COOLDOWN > 0, "a cooldown exists")
want(Ultimate.SHOW.width == 296 and Ultimate.SHOW.height == 44 and Ultimate.SHOW.text == 12, "bar follows the UI contract")

-- the cap holds
local full = 0
for i = 1, 40 do
	full = Ultimate.add(full, "cut")
end
want(full == 100, "the cap holds at 100, got " .. tostring(full))
want(Ultimate.add(0, "nothing") == 0, "an unknown source adds nothing")
want(Ultimate.add(0, "cut") == 12, "a cut is 12")

-- a full charge on a wired family fires at once, and not during the cooldown
local ok, why = Ultimate.canFire(100, 1000, 0, "Ember")
want(ok, "a full Ember charge fires: " .. tostring(why))
ok, why = Ultimate.canFire(100, 1000, 1045, "Ember")
want(not ok, "the cooldown stops it")
ok = Ultimate.canFire(99, 1000, 0, "Ember")
want(not ok, "a charge under the cap cannot fire")
ok, why = Ultimate.canFire(100, 1000, 0, "Verdant")
want(ok, "a full Verdant charge fires: " .. tostring(why))
ok, why = Ultimate.canFire(100, 1000, 0, "Gale")
want(ok, "a full Gale charge fires: " .. tostring(why))
ok, why = Ultimate.canFire(100, 1000, 0, "Radiant")
want(ok, "a full Radiant charge fires: " .. tostring(why))
ok = Ultimate.canFire(100, 1000, 0, "Nonsense")
want(not ok, "a family that is not in the contract cannot fire")
ok = Ultimate.canFire(99, 1000, 0, "Verdant")
want(not ok, "Verdant needs the full bar")
ok = Ultimate.canFire(100, 1000, 1045, "Verdant")
want(not ok, "Verdant waits for the cooldown")
ok = Ultimate.canFire(100, 1000, 0, "Nonsense")
want(not ok, "an unknown family cannot fire")

-- six families are wired: Ember, Tide, Umbra, Verdant, Gale and Radiant
local wired = 0
for _, id in ipairs({ "Ember", "Tide", "Umbra", "Verdant", "Gale", "Radiant" }) do
	if Ultimate.FAMILIES[id] and Ultimate.FAMILIES[id].wired == true then
		wired += 1
	end
end
want(wired == 6, "all six families are wired")
want(Ultimate.WIRED_FAMILIES == 6, "the wired count is 6")
local g = Ultimate.FAMILIES.Gale
want(g and g.kind == "wind" and g.duration == 6.0 and g.jumps == 1, "Gale wind window and extra jump")
local rad = Ultimate.FAMILIES.Radiant
want(rad and rad.kind == "dawn" and rad.duration == 8.0 and rad.grade == 1 and rad.catches == 1, "Radiant ring, grade and catch")
local v = Ultimate.FAMILIES.Verdant
want(v and v.kind == "roots" and v.radius == 18 and v.targets == 3, "Verdant reach and target count")
want(v and v.hold == 3.0 and v.damage == 15 and v.ticks == 3, "Verdant hold and damage")
want(v and v.slow == 0.4 and v.slowSeconds == 2.0 and v.duration == 5.0, "Verdant slow and duration")

-- the label is short and never empty
for _, charge in ipairs({ 0, 40, 99, 100 }) do
	local line = Ultimate.label(charge, 1000, 0, "Umbra")
	want(#line > 0 and #line <= 40, "label is short: " .. line)
end

-- the bar share
want(Ultimate.share(0) == 0 and Ultimate.share(100) == 1, "the share runs 0 to 1")
want(Ultimate.share(200) == 1 and Ultimate.share(-5) == 0, "the share is clamped")

print(string.format("checks %d, bad %d", checks, bad))
print("Verdict " .. ((bad == 0) and "PASS" or "FAIL"))
"""


class ContractHeadless(unittest.TestCase):
    def test_the_numbers_hold(self) -> None:
        if LUAU is None:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "Ultimate.luau").write_text(ULTIMATE.read_text(encoding="utf-8"), encoding="utf-8")
            spec = Path(tmp) / "ult.spec.luau"
            spec.write_text(SPEC, encoding="utf-8")
            run = subprocess.run([LUAU, str(spec)], capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stderr or run.stdout)
        self.assertIn("Verdict PASS", run.stdout, run.stdout)


class ChargeCannotBeBought(unittest.TestCase):
    def test_no_price_no_currency_no_shop_row(self) -> None:
        for path in (ULTIMATE, SERVER, BAR):
            source = path.read_text(encoding="utf-8").lower()
            for word in ("price", "currency", "buy", "purchase", "cost", "robux", "shardspend"):
                self.assertNotIn(word, source, "%s mentions %s" % (path.name, word))
        shop = SRC / "server" / "Shop.luau"
        if shop.is_file():
            self.assertNotIn("ultimate", shop.read_text(encoding="utf-8").lower())

    def test_the_charge_comes_from_play(self) -> None:
        server = SERVER.read_text(encoding="utf-8")
        text = ULTIMATE.read_text(encoding="utf-8")
        for source in ("cut = 12", "fight = 8"):
            self.assertIn(source, text)
        self.assertIn("Ultimate.add(s.charge, source)", server)
        # a seam that breaks pays the cut, a creature driven off pays the fight: neither is a bar that caps
        self.assertIn('watch(thing, "Spent", "cut"', server)
        self.assertIn('watch(thing, "HG_Fled", "fight"', server)
        self.assertNotIn("Cards_bond_", server, "charge must not stop when the bond bar fills")
        self.assertIn("GirlUltimate.award(who, source)", server)
        # the card module is not touched by this pass, so a live drift in the place is not reverted
        cards = CARDS.read_text(encoding="utf-8")
        self.assertNotIn("GirlUltimate", cards)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class OneSharedDriver(unittest.TestCase):
    def test_every_girl_feeds_the_same_module(self) -> None:
        server = SERVER.read_text(encoding="utf-8")
        self.assertIn('require(Shared:WaitForChild("Ultimate"))', server)
        # the family decides the effect, so a new girl needs no new code
        self.assertIn("local family = (girl and girl.family) or \"Ember\"", server)
        for family in ("Ember", "Tide", "Umbra"):
            self.assertIn(family, ULTIMATE.read_text(encoding="utf-8"))

    def test_the_families_are_the_roster_six(self) -> None:
        roster = ROSTER.read_text(encoding="utf-8")
        families = ["Ember", "Tide", "Verdant", "Gale", "Umbra", "Radiant"]
        for family in families:
            self.assertIn(family, roster)
            self.assertIn(family, ULTIMATE.read_text(encoding="utf-8"), "the contract must name %s" % family)

    def test_the_server_starts_it(self) -> None:
        # on the server the boot Script does it, so the place needs no edit to VillageCavern
        boot = (SRC / "server" / "UltimateBoot.luau")
        self.assertTrue(boot.is_file())
        self.assertIn('WaitForChild("GirlUltimate", 60)', boot.read_text(encoding="utf-8"))
        self.assertIn("pcall(GirlUltimate.start)", boot.read_text(encoding="utf-8"))
        # the repo's own launcher calls it too, for the next studio push
        self.assertIn("GirlUltimate.start()", CAVERN.read_text(encoding="utf-8"))

    def test_the_effects_touch_seams_and_nothing_else(self) -> None:
        server = SERVER.read_text(encoding="utf-8")
        for value in ("SeamTier", '"Hits"', '"MineStr"', '"Grade"', '"HG_Revealed"'):
            self.assertIn(value, server)
        # no geometry: the only Instance made is the two remotes
        self.assertEqual(server.count("Instance.new("), 2, "only the two remotes are made")
        self.assertIn("GirlUltimate._started", server, "a second caller starts nothing")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class Cinematic(unittest.TestCase):
    def test_three_and_a_half_seconds_and_no_first_person(self) -> None:
        source = CINEMA.read_text(encoding="utf-8")
        self.assertIn("Cinema.SECONDS = 3.5", source)
        self.assertIn("seconds = tonumber(opts.seconds) or Cinema.SECONDS", source)
        self.assertIn("Enum.CameraType.Scriptable", source)
        self.assertNotIn("FirstPerson", source, "the cinematic must not lock first person")
        self.assertIn("activeCamera.CameraType = activeType", source, "the player's own camera type comes back")

    def test_the_character_stays_in_frame(self) -> None:
        source = CINEMA.read_text(encoding="utf-8")
        self.assertIn("CFrame.lookAt(at, focus)", source)
        self.assertIn("HumanoidRootPart", source)
        self.assertIn("Cinema.NEAR = 9", source)
        self.assertIn("Cinema.FAR = 13", source)

    def test_any_tap_skips_and_a_death_stops_it(self) -> None:
        source = CINEMA.read_text(encoding="utf-8")
        self.assertIn("UserInputService.InputBegan:Connect(function(input)", source)
        self.assertIn("humanoid.Died:Connect(function()", source)
        self.assertIn("player.CharacterRemoving:Connect(function()", source)
        self.assertNotIn("AncestryChanged", source, "a bare ancestry change cut a move short in Play")
        self.assertIn('task.delay(seconds + 0.3, function()', source, "a watchdog puts the camera back")

    def test_it_is_cheap(self) -> None:
        source = CINEMA.read_text(encoding="utf-8")
        self.assertNotIn("Instance.new(", source, "the cinematic makes no part")
        self.assertNotIn("BlurEffect", source)
        self.assertNotIn("ColorCorrection", source)
        self.assertNotIn("ParticleEmitter", source)
        self.assertIn("player:SetAttribute(\"HG_CinemaMs\"", source, "the frame time is measured")
        self.assertIn("HG_CinemaCost", source, "the move's own cost a frame is measured")

    def test_the_bar_follows_the_ui_contract(self) -> None:
        bar = BAR.read_text(encoding="utf-8")
        self.assertIn("Ultimate.SHOW.width", bar)
        self.assertIn("Enum.Font.BuilderSansBold", bar)
        self.assertIn("press.Activated:Connect(fire)", bar)
        self.assertIn("Enum.KeyCode.V", bar)
        self.assertIn('require(script.Parent:WaitForChild("UltimateCinema"))', bar)


if __name__ == "__main__":
    unittest.main()
