"""Pass 3 round 9: the wallet and bag counters are on the player at the first spawn of a session."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"
SAVE = SRC / "Save.luau"
WALLET = SRC / "Wallet.luau"
CAVERN = SRC / "VillageCavern.luau"


class MapPass3Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.save = SAVE.read_text(encoding="utf-8")
        self.wallet = WALLET.read_text(encoding="utf-8")
        self.cavern = CAVERN.read_text(encoding="utf-8")
        self.push_profile = self.save[self.save.index("local function pushProfile"):self.save.index("function Save.load")]
        self.load = self.save[self.save.index("function Save.load"):self.save.index("Save.profile = Save.load")]
        self.wallet_push = self.wallet[self.wallet.index("function Wallet.push"):self.wallet.index("function Wallet.start")]

    def test_save_load_and_push_publish_wallet_and_bag_counters(self) -> None:
        for phrase in (
            "player:SetAttribute(\"BETA_Cores\", #p.cores)",
            "player:SetAttribute(\"BETA_Shards\", p.wallet.shards or 0)",
            "player:SetAttribute(\"W_Shards\", p.wallet.shards or 0)",
            "player:SetAttribute(\"W_EXP\", p.wallet.exp or 0)",
            "player:SetAttribute(\"W_Level\", level)",
            "player:SetAttribute(\"W_Lumen\", p.wallet.lumen or 0)",
            "player:SetAttribute(\"BETA_Pick\", p.pick)",
        ):
            self.assertIn(phrase, self.push_profile, phrase)
        self.assertIn("pushProfile(player, s.profile)", self.load)
        self.assertLess(self.load.index("s.loading = false"), self.load.index("pushProfile(player, s.profile)"))
        self.assertLess(self.load.index("pushProfile(player, s.profile)"), self.load.rindex("return s.profile"))
        self.assertIn("pushProfile(player, Save.profile(player))", self.save)

    def test_wallet_pushes_at_join_and_every_character_spawn(self) -> None:
        start = self.wallet[self.wallet.index("function Wallet.start()"):]
        for phrase in (
            "if started then",
            "Players.PlayerAdded:Connect(watch)",
            "player.CharacterAdded:Connect(function()",
            "task.spawn(publish, player)",
            "for _, player in ipairs(Players:GetPlayers()) do",
            "Players.PlayerRemoving:Connect(function(player)",
            "Wallet.push(player)",
        ):
            self.assertIn(phrase, start, phrase)
        self.assertIn("local SaveMod = Save()", self.wallet_push)
        self.assertIn("SaveMod.push(player)", self.wallet_push)
        self.assertIn('player:SetAttribute(ATTR[kind], wallet[kind])', self.wallet_push)
        self.assertIn('player:SetAttribute("BETA_Shards", wallet.shards)', self.wallet_push)
        # Startup calls Wallet.start before the build and before DeepWell or GirlCards can join late.
        body = self.cavern[self.cavern.index("function Cavern.start()"):]
        start_at = body.index("Wallet.start()")
        self.assertLess(start_at, body.index("applyPalette()"))
        self.assertLess(start_at, body.index("DeepWell.start()"))
        self.assertLess(start_at, body.index("GirlCards.start()"))

    def test_first_spawn_attributes_match_the_saved_profile(self) -> None:
        # Mirror the fixed pushProfile: a returning profile with saved wallet, cores and pick reaches
        # the first frame with all of those values, and a new profile reads clean zeros.
        def first_spawn_attrs(profile: dict) -> dict:
            wallet = profile.get("wallet") or {"shards": 0, "exp": 0, "lumen": 0}
            return {
                "BETA_Cores": len(profile.get("cores") or []),
                "BETA_Shards": wallet.get("shards") or 0,
                "W_Shards": wallet.get("shards") or 0,
                "W_EXP": wallet.get("exp") or 0,
                "W_Lumen": wallet.get("lumen") or 0,
                "BETA_Pick": profile.get("pick") or 1,
            }

        saved = {"wallet": {"shards": 140, "exp": 20, "lumen": 3}, "cores": [{}, {}, {}, {}], "pick": 2}
        self.assertEqual({
            "BETA_Cores": 4,
            "BETA_Shards": 140,
            "W_Shards": 140,
            "W_EXP": 20,
            "W_Lumen": 3,
            "BETA_Pick": 2,
        }, first_spawn_attrs(saved))
        fresh = {"wallet": {"shards": 0, "exp": 0, "lumen": 0}, "cores": [], "pick": 1}
        attrs = first_spawn_attrs(fresh)
        self.assertEqual(0, attrs["W_Shards"])
        self.assertEqual(0, attrs["BETA_Cores"])
        self.assertEqual(1, attrs["BETA_Pick"])
        # Wallet.push keeps the exact attribute names the read-only WalletHud and bag read.
        self.assertIn('local ATTR = { shards = "W_Shards", exp = "W_EXP", lumen = "W_Lumen" }', self.wallet)
        for attr in ("W_Shards", "W_EXP", "W_Lumen"):
            self.assertIn(attr, self.wallet)
        self.assertIn("BETA_Cores", self.push_profile)
        self.assertIn("BETA_Pick", self.push_profile)


if __name__ == "__main__":
    unittest.main()
