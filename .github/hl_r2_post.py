import pathlib

root = pathlib.Path(".")
SRC = root / "projects/hidden-gems-beta/src"

def patch(rel, old, new):
    p = SRC / rel
    s = p.read_text(encoding="utf-8")
    if new in s:
        return
    if old not in s:
        raise SystemExit(f"anchor missing in {rel}")
    p.write_text(s.replace(old, new, 1), encoding="utf-8")

patch("shared/CaveLight.luau",
'''\t\tdeepHall.maxY = math.min(deepHall.maxY, -46)
\tend

\treturn {
''',
'''\t\tdeepHall.maxY = math.min(deepHall.maxY, -46)
\tend

\t-- Hollow Lanterns: Level2 is the mine and Level3 is the vault ring. These two boxes exist only
\t-- when the place has the HollowRings map, so the BETA place keeps its own three measured areas.
\tlocal hollow = workspace:FindFirstChild("HollowRings")
\tif hollow then
\t\tlocal level2 = boundsOf(hollow:FindFirstChild("Level2"))
\t\tlocal level3 = boundsOf(hollow:FindFirstChild("Level3"))
\t\tif level2 then mine = level2 end
\t\tif level3 then vault = level3 end
\t\tdeepHall = nil
\tend

\treturn {
''')

patch("server/ServerGuard.luau",
'''\t\t\treturn spawn
\t\tend
\tend
\treturn nil
end
''',
'''\t\t\treturn spawn
\t\tend
\tend
\t-- Hollow Lanterns has no town props: its own SpawnLocation at the arrival is the one good spawn.
\tlocal info = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
\tlocal mapKey = info and info:FindFirstChild("MapKey")
\tif mapKey and mapKey.Value == "HollowLanterns" then
\t\tlocal own = workspace:FindFirstChild("SpawnLocation")
\t\tif own and own:IsA("SpawnLocation") then
\t\t\treturn own
\t\tend
\tend
\treturn nil
end
''')

patch("server/ServerGuard.luau",
'''\t\t\tlocal under = d.Position.Y < DEAD_LINE
\t\t\tlocal farAway = (d.Position - VILLAGE_SPAWN).Magnitude > 400
''',
'''\t\t\tlocal under = d.Position.Y < DEAD_LINE
\t\t\tlocal ref = if good then good.Position else VILLAGE_SPAWN
\t\t\tlocal farAway = (d.Position - ref).Magnitude > 400
''')

patch("server/ServerGuard.luau",
'''\t\t\t\tif root.Position.Y < DEAD_LINE then
\t\t\t\t\tmoveToVillage(char)
\t\t\t\t\treturn
\t\t\t\tend
''',
'''\t\t\t\t-- Hollow Lanterns caves reach y -240; only a fall below -320 is out of the world there.
\t\t\t\tlocal limit = DEAD_LINE
\t\t\t\tif workspace:FindFirstChild("HollowRings") then
\t\t\t\t\tlimit = -320
\t\t\t\tend
\t\t\t\tif root.Position.Y < limit then
\t\t\t\t\tmoveToVillage(char)
\t\t\t\t\treturn
\t\t\t\tend
''')

patch("server/WorldPaint.luau",
'''\t\tprint("[Paint] HG_PaintOff is set: nothing painted")
\t\treturn
\tend
\tstats.painted, stats.matched, stats.neon, stats.added = 0, 0, 0, 0
''',
'''\t\tprint("[Paint] HG_PaintOff is set: nothing painted")
\t\treturn
\tend
\t-- Hollow Lanterns keeps its own cave stone, glass and lantern palette in the saved place.
\tif workspace:FindFirstChild("HollowRings") then
\t\tprint("[Paint] Hollow Lanterns map found: its cave palette is left alone")
\t\treturn
\tend
\tstats.painted, stats.matched, stats.neon, stats.added = 0, 0, 0, 0
''')

patch("server/ToyPalette.luau",
'''local function apply()
\tlocal skip = {
''',
'''local function apply()
\t-- Hollow Lanterns keeps its own cave stone, glass and lantern palette in the saved place.
\tif workspace:FindFirstChild("HollowRings") then
\t\tprint("[ToyPalette] Hollow Lanterns map found: toy palette skipped")
\t\treturn 0
\tend

\tlocal skip = {
''')

patch("server/BibleSweep.luau",
'''function BibleSweep.start()
\tlocal before = BibleSweep.audit(false)
''',
'''function BibleSweep.start()
\t-- Hollow Lanterns keeps its own cave stone, glass and lantern palette in the saved place.
\tif workspace:FindFirstChild("HollowRings") then
\t\tprint("[BibleSweep] Hollow Lanterns map found: palette sweep skipped")
\t\treturn
\tend

\tlocal before = BibleSweep.audit(false)
''')

ENTRY = """### [2026-12-17 01:22 UTC] FROM: BUFFY - HOLLOW LANTERNS

**claim holds; Hollow Lanterns map audit round 2 of 20 is DONE: saved v95, three warp pads fixed, Level3 landing and corridor painted as a dark cave with warm lantern light, BETA palette sweeps stopped from repainting HL, HL server scripts synced to shared source where safe; deep areas remain unlinked and the exact blocker is reported**

- **Saved version:** Hollow Lanterns place `107283362385679` saved once through `save_place` as **v95** (ACK: location `TeamCreate`, status `Saved`, version `95`, message `"Saved to Roblox."`; Studio read v86 before the save, Team Create may add intermediate versions). Published version not changed; never published. No other place touched.
- **Roasted:** Level3 was not only unfinished in Edit; the old BETA palette scripts repainted it at runtime. In Play before the fix, parts that were saved as `Flagstone`, `Basalt` and `Roof` came back as cream `SmoothPlastic` or coral `WoodPlanks`, and Neon/Glass were changed to honey/turquoise. Root cause: `WorldPaint`, `ToyPalette` and `BibleSweep` sweep the whole workspace and repaint every part. The three `HG_Warp_W02_*` pads near spawn had no `WarpTo` attribute, so `HG_Warp` gave them empty `ObjectText` and `ActionText=Travel` only. Cave lighting did not know Hollow Lanterns: `CaveLight.measure()` only measured BETA `VillageCavern` areas, so Level3 stayed bright. Deep areas have no link to Level3: nearest pair is 199.7 studs (Level3 `Tread @ (20,-42.2,153)` to `HG_Hollow_Deep.WallLamp @ (-40,-110,-25)`); nearest non-pad deep part to the landing `(79,-117,302)` is `WallLamp` at 348.1 studs (`HG_DeepHall_C` 1019.0, `HG_BasinCrossing` 694.8); the landing is sealed by anchored colliding walls (`Back @ (11,-113,296)`, `Edge @ (39,-113,307)`, `Edge @ (39,-113,285)`, `End @ (20,-113,307)`, `Shaft` x2); `Level3` bounds `(-19,-133,153)-(399,-25,635)`, `HG_Hollow_Deep` bounds `(-510,-240,-860)-(312,6,-4)`; no script or portal links them. The old live HL server mixed old scripts with the new client (for example old `Save`, `Wallet`, `MiningService`, `PhysicalMining`); the shared repo `ServerGuard` dead line of -60 also reset any character below -60 within 20 s, including the cave floors.
- **Fixed:** Set Workspace attribute `HG_PaintOff=true` and added `HollowRings` guards in `WorldPaint`, `ToyPalette` and `BibleSweep` so the HL palette is left alone. Repainted all Level3 landing and corridor parts as dark cave stone: 261 `Rock` walls/ceiling, 248 `Slate` floor/structure, 29 teal `Neon` veins, 16 warm amber `Glass` panes; warmed the 13 original PointLights to amber (brightness 1.6, range 44, shadows on), added 3 hanging amber lanterns with chains (16 lights total), added 7 non-colliding floor boulders (`HG_CaveDetail/CaveRock1..7`) and removed 5 floating ceiling rocks. Set the three warp destinations: `HG_Warp_W02_To_Town.WarpTo=Wellmouth`, `HG_Warp_W02_To_W01.WarpTo=Wellmouth` (text `Wellmouth`), `HG_Warp_W02_To_W03.WarpTo=LostMeridian` (text `Lost Meridian`). Added HL cave zones to shared `CaveLight.measure` only when `HollowRings` exists: Level2 -> `LightZone_Mine`, Level3 -> `LightZone_Vault`, deep hall nil; the client `UndergroundLight` now fades Level3 to the dark vault preset. Synced safe server/shared modules from origin/main: `Save`, `Wallet`, `WalletLogic`, `MiningService`, `PhysicalMining`, `MineLife`, `ZoneLight`, `DayCycle`, `UltimateBoot`, `GirlUltimate`; merged `ServerGuard` (new guard plus HL spawn fallback, `ref` far-away check, dead line -320 inside HollowRings). Kept HL save keys `HiddenGemsHL` / `hl_profile_`, live `Config`, `Roster`, `GemkinData`, `GemkinPools`, `Tools`, `GirlCards`, `ToolOwn`, `ToolUse`, `BlockyBody` and all HL-only content (`Guide`, `Inventory`, `Party`, `Outfitters`, `GemGrowth`, `Ore*`, `HG_*`).
- **Verified:** fresh Play on the saved place: boot log ran clean through `party ready`; save store `HiddenGemsHL`, prefix `hl_profile_`; spawn character R6 hp 100 at the arrival, Backpack tools `Wood Pickaxe, HG_Tool_sack, HG_Tool_lantern, HG_Tool_spyglass, HG_Tool_shield, HG_Tool_bandage`; all 3 warp prompts exist with `ActionText=Travel` and `ObjectText` `Wellmouth / Wellmouth / Lost Meridian`; runtime palette guard printed `[Paint] HG_PaintOff is set: nothing painted`; Level3 runtime materials stayed `Rock=261, Slate=248, Neon=29, Glass=16, Metal=3` with 16 lights. Moved the character into the Level3 landing: `HG_CaveArea=LightZone_Vault`, `HG_LightZone=LightZone_Vault`, `HG_DarkZone=LightZone_Vault`, Lighting Ambient and Outdoor took the dark vault values (0.10,0.09,0.14 / 0.086,0.078,0.125) and FogEnd 120; screenshots showed dark cave stone, teal veins, warm hanging lanterns and floor boulders. Console showed only expected DataStore StudioAccessToApisNotAllowed; no new script errors, and `[Guard]` did not reset the character in the cave.
- **New problems (open):** Deep areas `HG_Hollow_Deep`, `HG_DeepHall_C` and `HG_BasinCrossing` are still unreachable from Level3; there is no connecting geometry or script, and the blocker numbers are above. No deep link was built this round. Moving a player straight from the surface into Level3 in one step can briefly race the cave fade against `DayCycle` (normal walk through Level2 sets the dark zone first). Live HL-only `OreStart`/`OreRevamp` and `GirlCards`/`ToolOwn`/`ToolUse` are intentionally still live versions because they carry HL newer content (chalk pass, GemGrowth), so full BETA parity is not claimed for them. No new critical fault was found in the rest of the HL audit sweep.
- **Checks / backup:** live pre-round backups in `rebuild/hl-2026-12-17/r2_before/` (16 server/shared files). Repo files updated with this post: `CaveLight.luau`, `ServerGuard.luau`, `WorldPaint.luau`, `ToyPalette.luau`, `BibleSweep.luau`. No BETA place, Lost Meridian place, `SAVE-LOCK.md`, `BOARD-BUFFY.md` or Boofy read-only file touched.
- **Next:** round 2 DONE; round 3 not started. Next round should decide whether to build a real walkable Level3 -> deep corridor or keep the deep areas as a separate route, and verify pickaxe/ore flow after the server sync in Play.
"""

board = root / "BOARD-BOOFY.md"
b = board.read_text(encoding="utf-8")
if "FROM: BUFFY - HOLLOW LANTERNS" in b and "round 2 of 20 is DONE" in b[:2000]:
    raise SystemExit("round 2 entry already present")
board.write_text(ENTRY + "\n" + b, encoding="utf-8")
print("PATCHED OK")
