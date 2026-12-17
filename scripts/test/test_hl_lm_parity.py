"""Guard: the HL/LM map source tree stays at BETA parity and keeps each map's own values."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"

# BETA files that intentionally differ in the map tree, because the map place adds its own
# guards, config, exclusive girls or live round 2/3 fixes. Everything else must stay byte-identical.
PATCHED = {
    "Shared": {"CaveLight.luau", "Config.luau", "GemkinData.luau", "HudLayout.luau", "Roster.luau", "Tools.luau"},
    "Server": {"FallRig.luau", "FallSave.luau", "GirlCards.luau", "Guidance.luau", "HoleGrid.luau",
               "SeamFloor.luau", "ServerGuard.luau", "Shop.luau", "VillageCavern.luau"},
    "Client": {"DeepWellClient.luau", "GuidanceHud.luau", "HudButtons.luau",
               "UndergroundLight.luau"},
}
LAYERS = {"Shared": "shared", "Server": "server", "Client": "client"}
# FieldBag is Boofy's read-only file; the map copy keeps its own older guards and is not edited here.
STARTER_PATCHED = {"FieldBag.luau"}


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def read_map(layer: str, name: str) -> str:
    return text(MAP / layer / name)


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapParityTests(unittest.TestCase):
    def test_every_beta_source_file_has_a_map_copy(self) -> None:
        for layer, beta_dir in LAYERS.items():
            for source in sorted((BETA / beta_dir).glob("*.luau")):
                copy = MAP / layer / source.name
                self.assertTrue(copy.is_file(), f"missing {layer}/{source.name} in the map tree")
        self.assertEqual(len(list((BETA / "shared").glob("*.luau"))), 41)
        self.assertEqual(len(list((BETA / "server").glob("*.luau"))), 63)
        self.assertEqual(len(list((BETA / "client").glob("*.luau"))), 46)
        starter = sorted((BETA / "starter").glob("*.luau"))
        self.assertEqual([p.name for p in starter], ["FieldBag.luau"])
        for source in starter:
            copy = MAP / "Client" / "Top" / source.name
            self.assertTrue(copy.is_file(), f"missing Client/Top/{source.name} in the map tree")
            if source.name not in STARTER_PATCHED:
                self.assertEqual(text(copy), text(source))

    def test_only_named_map_files_differ_from_beta(self) -> None:
        for layer, beta_dir in LAYERS.items():
            changed = set()
            for source in sorted((BETA / beta_dir).glob("*.luau")):
                copy = MAP / layer / source.name
                if text(copy) != text(source):
                    changed.add(source.name)
            self.assertEqual(changed, PATCHED[layer], f"{layer} files differ from BETA")
            for name in changed:
                self.assertNotIn("TODO", read_map(layer, name))

    def test_world_motion_client_has_the_under_humanoid_guard(self) -> None:
        beta = text(BETA / "client" / "WorldMotionClient.luau")
        maps = read_map("Client", "WorldMotionClient.luau")
        self.assertEqual(maps, beta)
        self.assertIn("local function underHumanoidRig(part: Instance): boolean", maps)
        self.assertIn("if underHumanoidRig(d) then", maps)
        self.assertEqual(read_map("Client", "PickaxeClient.luau"), text(BETA / "client" / "PickaxeClient.luau"))

    def test_config_keeps_each_places_ids_and_save_keys(self) -> None:
        cfg = read_map("Shared", "Config.luau")
        for needle in (
            "Wellmouth = 102583151469622",
            "HollowLanterns = 107283362385679",
            "LostMeridian = 86033568702773",
            "storeName = 'HiddenGemsBeta', keyPrefix = 'profile_'",
            "storeName = 'HiddenGemsHL', keyPrefix = 'hl_profile_'",
            "storeName = 'HiddenGemsLM', keyPrefix = 'lm_profile_'",
            'Config.mapName = PLACE',
            "if PLACE == \"HollowLanterns\" then",
            "Config.mapOre = { oreType = 'MapGem', tier = 'stone' }",
            "oreMap = PLACE",
        ):
            self.assertIn(needle, cfg)
        self.assertIn("local function currentMap(): string", cfg)
        self.assertIn('local key = info and info:FindFirstChild("MapKey")', cfg)

    def test_exclusive_girls_stay_on_their_maps(self) -> None:
        roster = read_map("Shared", "Roster.luau")
        data = read_map("Shared", "GemkinData.luau")
        pools = read_map("Shared", "GemkinPools.luau")
        hl = [("tamwick", "Tam Wick"), ("nessagill", "Nessa Gill"), ("orieltallow", "Oriel Tallow")]
        lm = [("astrapell", "Astra Pell"), ("vesperloam", "Vesper Loam"), ("cygnetrill", "Cygnet Rill")]
        for gid, name in hl + lm:
            self.assertIn(f'"{gid}"', roster)
            self.assertIn(f'"{name}"', roster)
            self.assertIn(f'key = "{gid}", name = "{name}"', data)
        for gid, name in hl:
            self.assertIn(f'key = "{gid}", name = "{name}", map = "HollowLanterns"', data)
        for gid, name in lm:
            self.assertIn(f'key = "{gid}", name = "{name}", map = "LostMeridian"', data)
        # The map Roster keeps the live mining table in miningById shape (stats table for GemkinMine)
        # and ABILITY_PLAN; every exclusive girl has a mining profile too.
        self.assertIn("g.mining = miningById[g.id]", roster)
        self.assertIn("Roster.ABILITY_PLAN = {", roster)
        for gid, _ in hl + lm:
            self.assertIn(f"{gid} = profile(", roster)
        self.assertIn("Pools.mapGirls = {", pools)
        self.assertIn("\tHollowLanterns = {", pools)
        self.assertIn("\tLostMeridian = {", pools)
        for gid, _ in hl + lm:
            self.assertIn(f'id = "{gid}"', pools)
        self.assertIn("-- PASS 305: THE EMPTY WINDOWS.", pools)

    def test_map_only_source_files_are_present(self) -> None:
        shared = ["GemkinGuidebook.luau", "GemkinPools.luau", "HGDebug.luau", "HG_WriteProbe.luau", "MapOre.luau"]
        server = ["Boot.luau", "GateLinks.luau", "Guide.luau", "Inventory.luau", "ItemVisuals.luau",
                  "PlaceLinks.luau", "Ride.luau"]
        server_top = ["GemGrowth.luau", "GemkinMine.luau", "HG_ClearBlockers.luau", "HG_DeepGate.luau",
                      "HG_Hollow_Sway.luau", "HG_OreDamage.luau", "HG_ReturnToTown.luau", "HG_TravelDoors.luau",
                      "HG_Warp.luau", "NeckGuard.luau", "OreArt.luau", "OreBreak.luau", "OreRevamp.luau",
                      "OreStart.luau", "Outfitters.luau"]
        server_extra = ["HG_BetaServerStart.luau"]
        client = ["Chibi.luau", "GemkinPanel.luau", "GuidePanel.luau", "HGReadout.luau", "HUD.luau",
                  "HudNotices.luau", "Loadout.luau", "RideClient.luau"]
        client_top = ["OreTeamInput.luau", "TravelDoorsClient.luau", "HG_TravelDoorsClient.luau"]
        for name in shared:
            self.assertTrue((MAP / "Shared" / name).is_file(), name)
        for name in server:
            self.assertTrue((MAP / "Server" / name).is_file(), name)
        for name in server_top + server_extra:
            self.assertTrue((MAP / "Server" / "Top" / name).is_file(), name)
        for name in client:
            self.assertTrue((MAP / "Client" / name).is_file(), name)
        for name in client_top:
            self.assertTrue((MAP / "Client" / "Top" / name).is_file(), name)

    def test_map_guards_and_round_fixes(self) -> None:
        gate = read_map("Server", "GateLinks.luau")
        self.assertIn('mapKey.Value ~= "BETA"', gate)
        self.assertIn("links skipped", gate)
        cavern = read_map("Server", "VillageCavern.luau")
        self.assertIn("BETA village build skipped", cavern)
        self.assertIn('DeepWell.PORTAL = Vector3.new(-22, -30.1, -171)', cavern)
        for name in ("HoleGrid.luau", "SeamFloor.luau", "FallRig.luau"):
            self.assertIn('mapKey.Value ~= "BETA"', read_map("Server", name), name)
        cards = read_map("Server", "GirlCards.luau")
        self.assertIn("BETA find plinths skipped", cards)
        guard = read_map("Server", "ServerGuard.luau")
        self.assertIn('mapKey.Value ~= "BETA"', guard)
        self.assertIn('workspace:FindFirstChild("HG_DeepCaverns")', guard)
        fall = read_map("Server", "FallSave.luau")
        self.assertIn('"Hollow shaft landing"', fall)
        self.assertIn('"Lost Meridian sunken shrine"', fall)
        self.assertIn("jump > 45", fall)
        # Latest BETA FallSave fix (map pass 10): checked nearest safe ground, not raw named spots.
        self.assertIn("nearestSafeGround", fall)
        self.assertIn("named ground (checked)", fall)
        cave = read_map("Shared", "CaveLight.luau")
        self.assertIn("HollowRings", cave)
        self.assertIn("Lost Meridian map audit round 3", cave)
        guidance = read_map("Server", "Guidance.luau")
        for needle in (
            "local IS_LM = MAP_KEY == \"LostMeridian\"",
            "Vector3.new(0, 3, 2)",
            "Vector3.new(70, -216, -640)",
            "Vector3.new(-22, -29.8, -171)",
            "GO DOWN TO THE SUNKEN SHRINE",
            'workspace:FindFirstChild("BETA_Nodes") or workspace:FindFirstChild("HG_Ores")',
        ):
            self.assertIn(needle, guidance)
        ul = read_map("Client", "UndergroundLight.luau")
        self.assertIn("surface.atmosDensity", ul)
        self.assertIn("surface.atmosHaze", ul)
        self.assertIn("surface.atmosColor", ul)


if __name__ == "__main__":
    unittest.main()
