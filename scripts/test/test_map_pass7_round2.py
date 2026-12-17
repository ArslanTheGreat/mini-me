"""Pass 7 round 2: SeamRush keeps a carried heavy core for retry when the bag is full."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round10 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"

SPEC_FULL = r"""
local p = newPlayer("FullBag", 301)
local cores = {}
for i = 1, 24 do cores[i] = { label = "core" .. i } end
PROFILES[301] = { cores = cores }
local ch, root, hum = newCharacter("Body")
p.Character = ch
SeamRush.paid(p, newSeam("vault"))
want(p:GetAttribute("Rush_Carry") == true, "heavy core is carried before the bank attempt")
want(hum.WalkSpeed == 14.4, "carrying slows the body, got " .. tostring(hum.WalkSpeed))
hum.Died:Fire()
want(#PROFILES[301].cores == 24, "full bag keeps 24 cores, got " .. tostring(#PROFILES[301].cores))
want(p:GetAttribute("Rush_Carry") == true, "full bag keeps the carry state for retry")
want(hum.WalkSpeed == 14.4, "full bag keeps the carry speed for retry, got " .. tostring(hum.WalkSpeed))
want(#DROPS == 0, "no bank charm dropped while the core is unbanked")
-- 66d4d262 (map pass 12 repo-side round 7) added a "Found a heavy core" toast when the rush
-- pays; TOASTS counts that toast plus the bag-full toast.
want(TOASTS == 2, "found toast plus one bag-full toast, got " .. tostring(TOASTS))
-- Free one slot and bank the kept core on the next death.
table.remove(PROFILES[301].cores)
hum.Died:Fire()
want(#PROFILES[301].cores == 24, "freed slot banks the kept core to 24, got " .. tostring(#PROFILES[301].cores))
want(p:GetAttribute("Rush_Carry") == false, "carry state clears after the retry bank")
want(hum.WalkSpeed == 18, "speed restores after the retry bank, got " .. tostring(hum.WalkSpeed))
want(#DROPS == 1 and DROPS[1] == "vault", "one bank charm after the retry")
want(TOASTS == 3, "bank toast follows the found and bag-full toasts, got " .. tostring(TOASTS))
print("PASS7 R2 FULL OK")
"""

SPEC_NORMAL = r"""
local p = newPlayer("RoomBag", 302)
PROFILES[302] = { cores = {} }
local ch, root, hum = newCharacter("Body")
p.Character = ch
SeamRush.paid(p, newSeam("dark"))
hum.Died:Fire()
want(#PROFILES[302].cores == 1, "room bag banks the core, got " .. tostring(#PROFILES[302].cores))
want(p:GetAttribute("Rush_Carry") == false, "carry state clears after a normal bank")
want(hum.WalkSpeed == 18, "speed restores after a normal bank, got " .. tostring(hum.WalkSpeed))
want(#DROPS == 1 and DROPS[1] == "dark", "normal bank drops one charm")
print("PASS7 R2 NORMAL OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")

    def test_bank_rewards_before_clearing_carrier_and_keeps_on_failure(self) -> None:
        bank = self.raw[self.raw.index("local function bankHeld"):self.raw.index("local function giveHeavyCore")]
        self.assertIn("if not CoreReward(player, held.tier) then", bank)
        self.assertIn("return false", bank)
        self.assertLess(bank.index("CoreReward(player, held.tier)"), bank.index("carrier[player] = nil"))
        self.assertLess(bank.index("if not CoreReward(player, held.tier) then"), bank.index("carrier[player] = nil"))
        self.assertIn("kept the heavy core for retry", bank)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__RUSH_SOURCE__", self.raw) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rush72.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_full_bag_keeps_the_heavy_core_and_banks_it_after_a_slot_frees(self) -> None:
        self.run_headless(SPEC_FULL, "PASS7 R2 FULL OK")

    def test_room_bag_still_banks_once_with_speed_restored(self) -> None:
        self.run_headless(SPEC_NORMAL, "PASS7 R2 NORMAL OK")


if __name__ == "__main__":
    unittest.main()
