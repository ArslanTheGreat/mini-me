"""The World Atlas stays three territories, twelve gems and one server-owned travel path,
now expanded by the v52 open-surface Verdant Wilds."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
SHARED = PROJECT / "src" / "shared"
SERVER = PROJECT / "src" / "server"
CLIENT = PROJECT / "src" / "client"
ATLAS = SHARED / "Atlas.luau"
MINING = SHARED / "Mining.luau"
PERSISTENCE = SHARED / "Persistence.luau"
BOOT = SERVER / "Boot.luau"
MAPKIT = SERVER / "MapKit.luau"
HOLLOW = SERVER / "HollowLanterns.luau"
MERIDIAN = SERVER / "LostMeridian.luau"
WILDS = SERVER / "Wilds.luau"
DAY_CYCLE = SHARED / "DayCycle.luau"
DAY_NIGHT = SERVER / "DayNight.luau"
PICKAXE = SERVER / "Pickaxe.luau"
PICKAXE_ANIMATOR = CLIENT / "PickaxeAnimator.luau"
WILDS_LAYOUT = SHARED / "WildsLayout.luau"
MAIN_CLIENT = CLIENT / "Main.client.luau"
INSPECTOR = ROOT / "scripts" / "roblox" / "diagnose.luau"
README = PROJECT / "README.md"
DOCS = ROOT / "docs" / "free-assets.md"

LAUNCH_IDS = ("quarry", "hollow", "meridian", "volcano")
GEM_IDS = {
    "mica",
    "sable",
    "cinder",
    "halcyon",
    "lumen",
    "vesper",
    "amara",
    "selene",
    "petra",
    "juno",
    "auric",
    "aster",
}


def _between(text: str, start: str, end: str) -> str:
    return text.split(start, 1)[1].split(end, 1)[0]


class AtlasModelTests(unittest.TestCase):
    def test_three_launch_territories_and_their_gate_levels(self) -> None:
        text = ATLAS.read_text(encoding="utf-8")
        block = _between(text, "local TERRITORIES: { Territory } = {", "local function")
        ids = re.findall(r'id = "(\w+)"', block)
        self.assertEqual(ids, list(LAUNCH_IDS))
        self.assertEqual([int(level) for level in re.findall(r"level = (\d+)", block)], [1, 3, 6, 8])
        for name in ("Verdant Reach", "Hollow Lanterns", "Lost Meridian", "Ember Isle"):
            self.assertIn(f'name = "{name}"', block)
        for material in (
            "Quartz",
            "Jasper",
            "Copper",
            "Iron",
            "Calcite",
            "Fluorite",
            "Amethyst",
            "Silver",
            "Garnet",
            "Jade",
            "Gold",
            "Relic",
        ):
            self.assertIn(f'"{material}"', block)
        for landmark in ("quarry gate arch", "hanging lantern cluster", "monumental sealed door"):
            self.assertIn(landmark, block)
        self.assertIn("function Atlas.can_enter", text)
        self.assertIn("pickaxeLevel >= territory.level", text)
        self.assertIn("opens at pickaxe Lv %d", text)
        self.assertIn("function Atlas.unlocked", text)
        self.assertIn("function Atlas.material", text)
        self.assertIn("function Atlas.previous_from", text)
        self.assertIn("function Atlas.next_from", text)

    def test_each_territory_has_its_own_four_gems_and_twelve_ids_exist(self) -> None:
        text = MINING.read_text(encoding="utf-8")
        for territory in ("quarry", "hollow", "meridian"):
            self.assertEqual(
                len(re.findall(rf'territory = "{territory}"', text)),
                4,
                f"{territory} must own four gems",
            )
        # The volcano borrows the meridian roster on purpose, so the collection stays at
        # twelve ids and an existing save needs no migration.
        self.assertIn('volcano = "meridian"', text)
        ids = set(re.findall(r'^\t\t\tid = "(\w+)",$', text, re.M))
        self.assertEqual(ids, GEM_IDS)
        self.assertEqual(len(re.findall(r"style = \"", text)), 12)
        self.assertIn("local TERRITORY_ORDER = { \"quarry\", \"hollow\", \"meridian\" }", text)
        self.assertIn("function Mining.gems(territory", text)
        self.assertIn("function Mining.territory_of", text)
        self.assertIn("function Mining.collection_size", text)
        # The quarry's values and powers must not shift under an existing save.
        quarry = _between(text, "quarry = {", "hollow = {")
        self.assertEqual([int(value) for value in re.findall(r"value = (\d+)", quarry)], [5, 20, 80, 300])
        self.assertEqual(
            [float(power) for power in re.findall(r"power = ([\d.]+)", quarry)],
            [1.25, 1.6, 2.1, 3.0],
        )

    def test_persistence_records_visits_without_trusting_them(self) -> None:
        text = PERSISTENCE.read_text(encoding="utf-8")
        self.assertIn('require("./Atlas")', text)
        self.assertIn("visited: { [string]: boolean },", text)
        self.assertIn('visited = { quarry = true },', text)
        self.assertIn("Atlas.is_id(id)", text)
        self.assertIn("function Persistence.visit", text)
        self.assertIn("values.visited[territoryId] = true", text)
        self.assertIn("visited = values.visited", text)


class AtlasMapTests(unittest.TestCase):
    def test_hollow_lanterns_has_a_closed_shell_stream_pool_and_landmark(self) -> None:
        text = HOLLOW.read_text(encoding="utf-8")
        for needle in (
            'cavern.Name = "HollowLanterns"',
            'cavern:SetAttribute("TerritoryId", "hollow")',
            '"CavernFloor"',
            '"CavernCeiling"',
            '"CavernNorth"',
            '"CavernSouth"',
            '"CavernWest"',
            '"CavernEast"',
            'folder(cavern, "Stream")',
            'folder(cavern, "StillPool")',
            'folder(cavern, "CrystalGallery")',
            'folder(cavern, "HangingLanterns")',
            'folder(cavern, "ExpeditionCamp")',
            'folder(cavern, "StoneArches")',
            'MapKit.crystal',
            "MapKit.glow",
            "floorY = BASE.Y",
        ):
            self.assertIn(needle, text)
        veins = _between(text, "veins = {", "upgrade =")
        self.assertEqual(len(re.findall(r"p\(", veins)), 6)
        gates = _between(text, "gates = {", "floorY")
        self.assertEqual(len(re.findall(r'to = "(\w+)"', gates)), 2)
        self.assertIn('{ to = "quarry"', gates)
        self.assertIn('{ to = "meridian"', gates)
        self.assertIn("p(24, 0, -24)", veins)
        self.assertIn("p(12, 0, -25)", veins)
        self.assertIn("p(-8, 0, 25)", veins)
        self.assertNotIn("assetId", text)
        self.assertNotIn("rbxassetid://", text)

    def test_lost_meridian_has_gate_bridge_shaft_door_and_two_gates(self) -> None:
        text = MERIDIAN.read_text(encoding="utf-8")
        for needle in (
            'ruins.Name = "LostMeridian"',
            'ruins:SetAttribute("TerritoryId", "meridian")',
            '"SouthPlatform"',
            '"NorthPlatform"',
            '"ChasmSouthWall"',
            '"ExcavationHall"',
            'folder(ruins, "ShaftBridge")',
            '"BridgeDeck"',
            'folder(ruins, "MonumentalDoor")',
            '"SealedDoor"',
            '"DoorGlyph_%02d"',
            'folder(ruins, "ShaftOverlook")',
            'folder(ruins, "ShaftStairs")',
            '"SouthStair_%02d"',
            '"NorthStair_%02d"',
            '"NorthStairLanding"',
            'folder(ruins, "RuinedWalls")',
            "local HAZARD_Y = 18",
            "hazardY = HAZARD_Y",
            "p(0, index * 0.45, -36.8 - (index - 1) * 2.4)",
            "ruins:SetAttribute(\"HazardY\", HAZARD_Y)",
            "floorY = BASE.Y",
        ):
            self.assertIn(needle, text)
        veins = _between(text, "veins = {", "upgrade =")
        self.assertEqual(len(re.findall(r"p\(", veins)), 6)
        gates = _between(text, "gates = {", "floorY")
        self.assertEqual(len(re.findall(r'to = "(\w+)"', gates)), 2)
        self.assertIn('{ to = "hollow"', gates)
        self.assertIn('{ to = "quarry"', gates)
        self.assertNotIn("assetId", text)

    def test_every_material_is_a_real_roblox_enum(self) -> None:
        # Source-string tests cannot instantiate Roblox enums; Slab once slipped through and
        # stopped Lost Meridian from building only at live boot. Pin the vocabulary instead.
        valid = {
            "Air", "Asphalt", "Basalt", "Brick", "Cardboard", "Carpet", "CeramicTiles",
            "ClayRoofTiles", "Cobblestone", "Concrete", "CorrodedMetal", "CrackedLava",
            "DiamondPlate", "Fabric", "Foil", "ForceField", "Glacier", "Glass", "Granite",
            "Grass", "Ground", "Ice", "LeafyGrass", "Limestone", "Marble", "Metal", "Mud",
            "Neon", "Pavement", "Pebble", "Plaster", "Plastic", "Rock", "RoofShingles",
            "Rubber", "Sand", "Sandstone", "Slate", "SmoothPlastic", "Snow", "Water", "Wood",
            "WoodPlanks",
        }
        used: set[str] = set()
        for path in [
            *SHARED.glob("*.luau"),
            *SERVER.glob("*.luau"),
            *CLIENT.glob("*.luau"),
        ]:
            used.update(re.findall(r"Enum\.Material\.(\w+)", path.read_text(encoding="utf-8")))
        self.assertTrue(used)
        self.assertEqual(sorted(used - valid), [])

    def test_mapkit_is_shared_and_never_adds_assets(self) -> None:
        text = MAPKIT.read_text(encoding="utf-8")
        for needle in (
            "function MapKit.part",
            "function MapKit.place",
            "function MapKit.arch",
            "function MapKit.crystal",
            "function MapKit.glow",
            "model:SetAttribute(\"KayKitAssetId\", spec.assetId)",
            "GetBoundingBox",
            "item.CanQuery = collide ~= false",
        ):
            self.assertIn(needle, text)
        self.assertNotIn("InsertService", text)
        self.assertNotIn("rbxassetid://", text)


class AtlasBootTests(unittest.TestCase):
    def test_boot_builds_all_three_and_moves_players_server_side(self) -> None:
        text = BOOT.read_text(encoding="utf-8")
        for needle in (
            'require(Shared:WaitForChild("Atlas"))',
            'require(script.Parent:WaitForChild("MapKit"))',
            'require(script.Parent:WaitForChild("HollowLanterns"))',
            'require(script.Parent:WaitForChild("LostMeridian"))',
            "local BUILD_VERSION = Configs.buildVersion",
            'require(script.Parent:WaitForChild("Archipelago"))',
            'require(script.Parent:WaitForChild("DayNight"))',
            "Archipelago.build",
            "DayNight.apply(0.18)",
            "DayNight.start(420, 0.18)",
            "Atlas.can_enter(destination, state.pickaxe)",
            "function travel_to(player: Player, destination: string)",
            "function build_travel_gate(",
            "function build_expedition(",
            "build_expedition(HollowLanterns, \"hollow\", \"Hollow Lanterns\")",
            "build_expedition(LostMeridian, \"meridian\", \"Lost Meridian\")",
            "Persistence.visit(state, destination)",
            "player.RespawnLocation = respawn_part",
            "build_respawn_points(world, quarrySpawn)",
            "territory_hazards[state.territory]",
            "watch_falls",
            "AtlasData",
            "CollectionTotal",
            "Mining.collection_size()",
            "for _, prompt in shopPrompts do",
        ):
            self.assertIn(needle, text)
        self.assertIn("{ to = \"hollow\", at = Vector3.new(-22, 0, 8)", text)
        self.assertIn("make_deposit(at, world, \"quarry\")", text)
        self.assertIn("make_deposit(at, wildsBuilt.folder, \"quarry\")", text)
        self.assertIn("make_deposit(at, built.folder, id)", text)
        self.assertEqual(len(re.findall(r"Vector3\.new\(-?\d+, 0, -?\d+\)", _between(text, "local ringPositions = {", "for _, at in ringPositions"))), 6)
        self.assertNotIn("shopPrompt = prompt", text)
        self.assertIn("for _, at in built.veins do", text)
        self.assertIn("spawn.Enabled = false", text)
        self.assertIn("player.RespawnLocation = quarry_respawn", text)
        self.assertLess(
            text.index("player.RespawnLocation = quarry_respawn"),
            text.index("local state = load_state(player)"),
            "the quarry respawn must be assigned before the DataStore wait",
        )
        self.assertIn("\t\t\trespawn_at(player, state)", text)

    def test_bar_and_payout_read_the_vein_territory(self) -> None:
        text = BOOT.read_text(encoding="utf-8")
        self.assertIn("deposit.material = Atlas.material(deposit.territory, rarity)", text)
        self.assertIn("Mining.gem(rarity, deposit.territory)", text)
        self.assertIn("Mining.gem(deposit.rarity, deposit.territory)", text)
        self.assertIn("deposit.barLabel.Text = string.format(\"%s vein  %d/%d\", deposit.abyssGem or deposit.material", text)
        self.assertIn("territory = territory,", text)
        self.assertIn('deposit.core:SetAttribute("TerritoryId", deposit.territory)', text)

    def test_client_has_a_per_territory_collection_and_an_atlas_panel(self) -> None:
        text = MAIN_CLIENT.read_text(encoding="utf-8")
        for needle in (
            'require(Shared:WaitForChild("Atlas"))',
            "local function build_collection(territoryId: string)",
            "Mining.gems(territoryId)",
            "EXPEDITION ATLAS",
            "AtlasData",
            "parse_atlas",
            "refresh_atlas",
            "CollectionTotal",
            'player:GetAttributeChangedSignal("Territory")',
            "show_arrival",
            "EXPEDITION ARRIVAL",
            "TerritoryArrival",
            "HINTS",
            "Follow the blue stream",
            "Cross the bridge",
        ):
            self.assertIn(needle, text)
        for style in ("lantern", "veil", "bloom", "wreath", "helm", "topknot", "sun", "prism"):
            self.assertIn(f'variant == "{style}"', text)
        self.assertNotIn("COLLECTION %d/4", text)

    def test_every_roster_style_has_a_client_portrait_branch(self) -> None:
        # The quarry once drifted to bob/hood/spike/halo while the client still drew
        # mica/sable/cinder/halcyon, so every roster style must resolve to a real branch.
        mining = MINING.read_text(encoding="utf-8")
        client = MAIN_CLIENT.read_text(encoding="utf-8")
        styles = re.findall(r'style = "(\w+)"', mining)
        self.assertEqual(len(styles), 12)
        self.assertEqual(len(set(styles)), 12)
        for style in styles:
            self.assertIn(f'variant == "{style}"', client, f"missing portrait branch for {style}")
        quarry = _between(mining, "quarry = {", "hollow = {")
        self.assertEqual(re.findall(r'style = "(\w+)"', quarry), ["mica", "sable", "cinder", "halcyon"])
        self.assertIn('"GEMS %d/%d"', client)

    def test_inspector_reports_the_atlas_not_only_the_quarry(self) -> None:
        text = INSPECTOR.read_text(encoding="utf-8")
        for needle in (
            "atlas_vein_count",
            "atlas_gate_models",
            "atlas_gate_prompts",
            "atlas_gate_signs",
            "atlas_spawn_locations",
            "atlas_upgrade_pads",
            "hollow_vein_bars",
            "meridian_vein_bars",
            "hollow_solid_parts",
            "meridian_solid_parts",
            "ninety-six veins after boot",
            "each expedition adds six veins",
            "five expedition gates are built",
            "every atlas destination has a gate",
            "expedition spawns are disabled and only the quarry is active",
            "three territories are built",
            "hollow has its landmark, pool and solid ceiling",
            "meridian has its bridge and sealed door",
            "meridian hall has both stairs and a landing",
            "meridian hazard line is below the walkable hall",
            "meridian overlook has a walk-on entrance",
            "quarry and islands keep 42 veins and 42 HP bars",
            "south wall opens onto the wilds",
            "Glasswater Archipelago has nine biomes and eighteen island veins",
            "the islands have seven signs, a Wayfarer gate and a cairn",
            "seven land islands, Skyreach, ocean and dock network are built",
            "seven vehicle blueprints include a four-seat water ferry",
            "live day/night loop advances the clock",
            "fresh server starts in daylight",
            "day/night phase and open atmosphere are live",
            "exactly 331 positional sound instances",
            "the endless descent cuts eight floors",
            "the endless descent cuts twenty-four seams",
            "the endless descent reaches below y=-900",
        ):
            self.assertIn(needle, text)
        self.assertIn("count = 107", text)
        self.assertIn("count = 97", text)
        self.assertIn("count = 3", text)


class AtlasDocsTests(unittest.TestCase):
    def test_readme_names_the_three_territories_and_version_fifty_two(self) -> None:
        text = " ".join(README.read_text(encoding="utf-8").split())
        for phrase in (
            "Version 52",
            "Verdant Wilds",
            "five biomes",
            "day/night",
            "version 51",
            "World Atlas",
            "Verdant Reach",
            "Hollow Lanterns",
            "Lost Meridian",
            "Pickaxe Lv 3",
            "Pickaxe Lv 6",
            "Lumen",
            "Aster",
            "Petrified Wilds",
            "not checked",
        ):
            self.assertIn(phrase, text)
        self.assertIn("Version 50", text)
        self.assertIn("four-hit", text)

    def test_asset_notes_say_no_new_downloads_were_used(self) -> None:
        text = " ".join(DOCS.read_text(encoding="utf-8").split())
        for phrase in (
            "World Atlas (v51)",
            "without a single new asset download",
            "Hollow Lanterns",
            "Lost Meridian",
            "sealed door",
            "server-owned pads",
            "No paid EXTRA-tier asset",
            "not a visual playtest",
        ):
            self.assertIn(phrase, text)


class VerdantWildsTests(unittest.TestCase):
    def test_pickaxe_grip_is_close_to_vertical(self) -> None:
        # v61 tilted the grip from -18 to -34 degrees on purpose: at -18 the 1.3-stud head
        # stayed above the camera and the player only ever saw the shaft. The rule is still
        # "upright, never horizontal", so the pitch bound moved with the documented pose.
        text = PICKAXE.read_text(encoding="utf-8")
        self.assertNotIn("math.rad(82)", text)
        match = re.search(r"CFrame\.Angles\(math\.rad\((-?\d+)\), math\.rad\((-?\d+)\), math\.rad\((-?\d+)\)\)", text)
        self.assertIsNotNone(match, "the grip must keep an explicit, inspectable pose")
        assert match is not None
        self.assertLessEqual(abs(int(match.group(1))), 40, "the handle must not lie horizontally")
        self.assertLessEqual(abs(int(match.group(2))), 20, "the grip should only tilt slightly")
        self.assertLessEqual(abs(int(match.group(3))), 20, "the roll should stay slight")

    def test_day_cycle_is_pure_and_has_a_bright_noon(self) -> None:
        text = DAY_CYCLE.read_text(encoding="utf-8")
        self.assertIn("function DayCycle.sample", text)
        self.assertIn("function DayCycle.phase_at", text)
        self.assertIn("clockTime = 12", text)
        self.assertIn("clockTime = 24.5", text)
        self.assertGreaterEqual(text.count("brightness ="), 6)
        self.assertIn("atmosphereDensity", text)
        self.assertIn("fogEnd", text)

    def test_server_applies_the_cycle_with_open_air(self) -> None:
        text = DAY_NIGHT.read_text(encoding="utf-8")
        self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("DayCycle"))', text)
        self.assertIn("Lighting.ClockTime = sample.clockTime", text)
        self.assertIn("Lighting.Ambient", text)
        self.assertIn("Lighting.OutdoorAmbient", text)
        self.assertIn("atmosphere.Density", text)
        self.assertIn("DayPhase", text)
        boot = BOOT.read_text(encoding="utf-8")
        self.assertNotIn("Lighting.ClockTime = 21.3", boot)
        self.assertIn("DayNight.start(420, 0.18)", boot)

    def test_client_highlight_scans_every_nested_vein(self) -> None:
        text = PICKAXE_ANIMATOR.read_text(encoding="utf-8")
        self.assertIn("world:GetDescendants()", text)
        self.assertIn('model:IsA("Model") and model.Name == "CrystalVein"', text)
        self.assertNotIn("world:GetChildren()", text)

    def test_wilds_builder_library_serves_seven_land_scenes(self) -> None:
        text = WILDS.read_text(encoding="utf-8")
        self.assertIn("builders = {", text)
        self.assertIn('require(Shared:WaitForChild("WildsLayout"))', text)
        self.assertIn("WildsLayout.mesas()", text)
        for obsolete in (
            "function build(parent",
            "build_ground",
            "build_paths",
            "build_reef",
            "build_sky",
            "build_cairn",
            "build_road_lanterns",
            "build_edge_relief",
            "build_edge_guard",
            "export type Build",
            "SkyLayout",
        ):
            self.assertNotIn(obsolete, text)
        for builder in (
            "meadow = build_meadow",
            "pines = build_pines",
            "lake = build_lake",
            "canyon = function",
            "frost = build_frost",
            "ashen = function",
            "mossback = build_mossback",
        ):
            self.assertIn(builder, text)
        self.assertNotIn("rbxassetid://", text)

    def test_route_plan_is_pure_and_proves_connectivity(self) -> None:
        text = WILDS_LAYOUT.read_text(encoding="utf-8")
        self.assertIn("function WildsLayout.validate", text)
        self.assertIn("is disconnected", text)
        self.assertIn("overlaps", text)
        self.assertIn("PineReturnEast", text)
        self.assertIn("LakeBranch_01b", text)
        self.assertIn("FrostBranch_01b", text)
        self.assertNotIn("game:GetService", text)

    def test_quarry_south_wall_opens_onto_the_wilds(self) -> None:
        text = (SERVER / "WorldMap.luau").read_text(encoding="utf-8")
        self.assertNotIn("{ x = -4, z = 34", text)
        self.assertNotIn("{ x = 4, z = 34", text)
        self.assertIn("SouthBoundaryLeft", text)
        self.assertIn("SouthBoundaryRight", text)
        self.assertNotIn('make_part("SouthBoundary", Vector3.new(84', text)
        self.assertIn("the centre two spans are omitted for the 16-stud Verdant Wilds gate", text)


if __name__ == "__main__":
    unittest.main()
