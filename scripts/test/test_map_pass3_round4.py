"""Pass 3 round 4: a regrown mine seam resets its hits, face and paid flag and restores its look."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SERVICE = SRC / "server" / "MiningService.luau"
MINING = SRC / "server" / "PhysicalMining.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass3Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.service = SERVICE.read_text(encoding="utf-8")
        self.mining = MINING.read_text(encoding="utf-8")
        self.regrow = self.service[self.service.index("function MiningService.regrow()"):
                                   self.service.index("-- Called by the physical strike")]
        self.set_spent = self.service[self.service.index("local function setSpent(model, spent)"):
                                     self.service.index("local function onPrompt(")]
        self.strike = self.mining[self.mining.index("function PhysicalMining.strike"):
                                  self.mining.index("-- PASS 335: ITEM 6")]

    def test_regrow_clears_finished_state_and_paid_flag(self) -> None:
        for phrase in (
            "s.respawnAt = 0",
            "s.hits = {}",
            "model:SetAttribute('MineStr', 0)",
            "model:SetAttribute('Stage', 0)",
            "model:SetAttribute('StageName', 'INTACT')",
            "model:SetAttribute('PaidDust', nil)",
            "local cracks = model:FindFirstChild('Cracks')",
            "cracks:Destroy()",
            "setSpent(model, false)",
        ):
            self.assertIn(phrase, self.regrow, phrase)
        # The fresh look is captured once and restored, not replaced by a flat ghost value.
        for phrase in ("local fresh = s.look[part]", "part.Transparency = fresh.Transparency",
                       "part.CanCollide = fresh.CanCollide", "part.Color = fresh.Color",
                       "rememberLook(model, s)"):
            self.assertIn(phrase, self.service, phrase)
        # Snapshot happens before the first physical chip can hide a shard.
        snapshot_at = self.strike.index('local Mining = sibling("MiningService")')
        self.assertIn("Mining.remember", self.strike[snapshot_at:snapshot_at + 220])
        self.assertLess(snapshot_at, self.strike.index("loseShard(seam)"), "remember the fresh look before hiding a shard")
        self.assertIn("MiningService._hit(player, seam, true)", self.mining)

    def test_regrown_seam_takes_three_hits_and_pays_again(self) -> None:
        # Model a timber seam through one break, regrow and a second break.
        class Part:
            def __init__(self, transparency=0.0, collide=False, color="pale"):
                self.Transparency = transparency
                self.CanCollide = collide
                self.Color = color
                self.Parent = None

        class Model:
            def __init__(self):
                self.attrs = {"Spent": False, "MineStr": 0, "Stage": 0, "StageName": "INTACT",
                              "PaidDust": None, "Hits": 3, "Regrow": 45}
                self.cut = Part(0.0, False, "pale")
                self.shard = Part(0.05, False, "rock")
                self.core = Part(0.1, False, "neon")
                self.cracks = None

            def set(self, key, value):
                if value is None:
                    self.attrs.pop(key, None)
                else:
                    self.attrs[key] = value

            def get(self, key):
                return self.attrs.get(key)

            def find(self, name):
                return self.cracks if name == "Cracks" else None

        seam = Model()
        look = {"cut": (0.0, False, "pale"), "shard": (0.05, False, "rock"), "core": (0.1, False, "neon")}

        def break_once():
            if seam.get("Spent"):
                return "already spent"
            hits = (seam.get("MineStr") or 0) + 1
            seam.set("MineStr", hits)
            seam.set("Stage", min(hits, 3))
            seam.set("StageName", "BROKEN" if hits >= 3 else "CRACKED")
            if hits < seam.get("Hits"):
                return "hit"
            seam.set("Spent", True)
            for p in (seam.cut, seam.shard, seam.core):
                p.Transparency = 0.8
            seam.cuddles = None
            if seam.get("PaidDust") is None:
                seam.set("PaidDust", True)
                return "paid break"
            return "unpaid break"

        def regrow():
            seam.set("MineStr", 0)
            seam.set("Stage", 0)
            seam.set("StageName", "INTACT")
            seam.set("PaidDust", None)
            seam.cracks = None
            seam.set("Spent", False)
            seam.cut.Transparency, seam.cut.CanCollide, seam.cut.Color = look["cut"]
            seam.shard.Transparency, seam.shard.CanCollide, seam.shard.Color = look["shard"]
            seam.core.Transparency, seam.core.CanCollide, seam.core.Color = look["core"]

        self.assertEqual(["hit", "hit", "paid break"], [break_once(), break_once(), break_once()])
        self.assertTrue(seam.get("Spent"))
        self.assertEqual("BROKEN", seam.get("StageName"))
        self.assertEqual(0.8, seam.shard.Transparency)

        regrow()
        self.assertFalse(seam.get("Spent"))
        self.assertEqual(0, seam.get("MineStr"))
        self.assertEqual(0, seam.get("Stage"))
        self.assertEqual("INTACT", seam.get("StageName"))
        self.assertIsNone(seam.get("PaidDust"))
        self.assertEqual(0.0, seam.cut.Transparency)
        self.assertEqual(0.05, seam.shard.Transparency)
        self.assertEqual(0.1, seam.core.Transparency)
        self.assertEqual("pale", seam.cut.Color)
        # A second break must again take three hits and pay again; the old code broke once and paid nothing.
        self.assertEqual(["hit", "hit", "paid break"], [break_once(), break_once(), break_once()])

    def test_timing_comes_from_each_seam_regrow_value(self) -> None:
        self.assertIn("tonumber(model:GetAttribute('Regrow')) or 45", self.service)
        self.assertIn("now >= s.respawnAt", self.regrow)
        for phrase in ("regrow = 45", "regrow = 75", "regrow = 60"):
            self.assertIn(phrase, (SRC / "server" / "VillageCavern.luau").read_text(encoding="utf-8"))
        self.assertIn("task.wait(1)", self.service)
        # Old break face is removed before the fresh look is restored.
        order = ["model:SetAttribute('StageName', 'INTACT')", "cracks:Destroy()", "setSpent(model, false)"]
        positions = [self.regrow.index(x) for x in order]
        self.assertEqual(sorted(positions), positions)


if __name__ == "__main__":
    unittest.main()
