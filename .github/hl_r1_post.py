from pathlib import Path

# 1. Sync the two client fixes into the shared source so the next sync keeps them.
w = Path("projects/hidden-gems-beta/src/client/WorldMotionClient.luau")
s = w.read_text(encoding="utf-8")
if "HL round 1 fix: a tool or accessory welded to a rig" not in s:
    old = '''local function addPart(d)
\tif not d:IsA("BasePart") then
\t\treturn
\tend
\tif inOwnFX(d) then
\t\treturn
\tend
'''
    new = '''local function underHumanoidRig(part: Instance): boolean
\tlocal p = part.Parent
\twhile p and p ~= workspace do
\t\tif p:IsA("Model") and p:FindFirstChildOfClass("Humanoid") then
\t\t\treturn true
\t\tend
\t\tp = p.Parent
\tend
\treturn false
end

local function addPart(d)
\tif not d:IsA("BasePart") then
\t\treturn
\tend
\tif inOwnFX(d) then
\t\treturn
\tend
\t-- HL round 1 fix: a tool or accessory welded to a rig (BETA_Pick has a part named "Head") must
\t-- never be treated as a townsperson head: writing its CFrame pins the rig to one spot.
\tif underHumanoidRig(d) then
\t\treturn
\tend
'''
    if old not in s:
        raise SystemExit("WorldMotionClient addPart block not found")
    s = s.replace(old, new)
    old2 = '''\telseif (d.Name == "Head" or d.Name == "Head ") and d.Parent and d.Parent:IsA("Model")
\t\t-- Humanoid rigs own their parts. Writing Head.CFrame on a player or NPC rig pins the Head
\t\t-- to the CFrame saved at collect time and drags the whole character back to spawn.
\t\tand not d.Parent:FindFirstChildOfClass("Humanoid")
\t\tand not isCreatureModel(d.Parent) and want("cast", d.Position) then'''
    new2 = '''\telseif (d.Name == "Head" or d.Name == "Head ") and d.Parent and d.Parent:IsA("Model") and d.Anchored
\t\t-- Humanoid rigs own their parts. Writing Head.CFrame on a player or NPC rig pins the Head
\t\t-- to the CFrame saved at collect time and drags the whole character back to spawn.
\t\tand not d.Parent:FindFirstChildOfClass("Humanoid")
\t\tand not isCreatureModel(d.Parent) and want("cast", d.Position) then'''
    if old2 not in s:
        raise SystemExit("WorldMotionClient Head branch not found")
    s = s.replace(old2, new2)
    w.write_text(s, encoding="utf-8")
    print("WorldMotionClient patched")
else:
    print("WorldMotionClient already patched")

p = Path("projects/hidden-gems-beta/src/client/PickaxeClient.luau")
s = p.read_text(encoding="utf-8")
if 'child.Name == "BETA_Pick"' not in s:
    old1 = '''\t\tif child:IsA("Model") and child.Name == "Pickaxe welded" then'''
    new1 = '''\t\tif child:IsA("Model") and (child.Name == "Pickaxe welded" or child.Name == "BETA_Pick") then'''
    if old1 not in s:
        raise SystemExit("PickaxeClient sweep line not found")
    s = s.replace(old1, new1)
    old2 = '''\tnotice.Visible = tool == nil and tierNow() > 0 and os.clock() >= noticeMutedUntil'''
    new2 = '''\tlocal backpack = player:FindFirstChildOfClass("Backpack")
\tlocal inBag = backpack ~= nil and pickaxeIn(backpack) ~= nil
\tnotice.Visible = tool == nil and not inBag and tierNow() > 0 and os.clock() >= noticeMutedUntil'''
    if old2 not in s:
        raise SystemExit("PickaxeClient notice line not found")
    s = s.replace(old2, new2)
    old3 = '''\twatch(char)
\ttask.delay(0.5, refresh)
end)'''
    new3 = '''\twatch(char)
\ttask.delay(0.5, refresh)
\ttask.delay(1.2, refresh)
end)'''
    if old3 not in s:
        raise SystemExit("PickaxeClient CharacterAdded block not found")
    s = s.replace(old3, new3)
    p.write_text(s, encoding="utf-8")
    print("PickaxeClient patched")
else:
    print("PickaxeClient already patched")

# 2. Post the round 1 entry at the top of BOARD-BOOFY.md.
b = Path("BOARD-BOOFY.md")
text = b.read_text(encoding="utf-8")
if "Hollow Lanterns map audit round 1 of 20" in text:
    print("round 1 already on BOARD-BOOFY.md")
else:
    entry = """### [2026-12-17 00:50 UTC] FROM: BUFFY - HOLLOW LANTERNS

**claim holds; Hollow Lanterns map audit round 1 of 20 is DONE: saved v92, movement scripts synced, R6 starter confirmed, spawn made usable, spawn lock root cause fixed and the real Play walk from spawn through Level2 to the Level3 landing proved; deep areas and warp pads still open**

- **Saved version:** Hollow Lanterns place `107283362385679` saved once through `save_place` as **v92** (ACK: location `TeamCreate`, status `Saved`, version `92`, message `"Saved to Roblox."`; Studio read v86 before the save, Team Create may add intermediate versions). Published version not changed; never published. No other place touched.
- **Roasted:** real Play before the fix: idle character bounced y about 4.9 to 6.0 with vertical speed up to plus/minus 19, a real W press ran about 2 studs at speed 17.9 then snapped back near spawn and Humanoid went `FallingDown`; the character parts were spread out around the torso. Client LocalScript bisection (44 active scripts) only fixed walking with all BetaClient scripts off; enabling `PlayerMoves` + `BetaClientLink` + `WorldMotionClient` reproduced it and adding `WorldMotion` did not change it. Root cause: live HL still had the old `WorldMotionClient`; its `addPart` treated the welded pickaxe part `BETA_Pick.Head` as a townsperson Head (`Head` in a Model without a Humanoid), and its 0.12 s tick wrote that part's CFrame back to its captured spawn CFrame, pinning the R6 rig in place. The same guard already used in Lost Meridian is now in HL and in the shared source. Second fault from the client sync: new `PickaxeClient` showed a persistent `No pickaxe equipped` toast at spawn while `Wood Pickaxe` was in the Backpack and the old server's welded `BETA_Pick` model was still on the character; `PickaxeClient` now removes `BETA_Pick`, does not show the toast while a pickaxe is in the Backpack, and re-checks after 1.2 s. The old HL live server still carries old mixed server versions; full BETA server parity was not part of this round.
- **Synced from current shared source:** all 42 `projects/hidden-gems-beta/src/client/*.luau` files written into live `StarterPlayer.StarterPlayerScripts.BetaClient` (now 50 scripts, including missing `MoveFeel`, `StancePoseRunner`, `GaleWind`, `RadiantRing`, `VerdantRoots`, `FootDust`, `SprintWind`, `SprintBar`; HL-only Chibi, GemkinPanel, GuidePanel, HGReadout, HUD, HudNotices, Loadout, RideClient kept). Shared modules updated: `LocomotionSet`, `MoveClip`, `MovePose`, `Parkour`, `Landing`, `SprintStamina` (new), `StancePose` (new), `MovementClips` (new), `WalkClip`, `HudLayout`, `Ultimate`, `CloseButton`, `CaveLight`, `Mining`, `Seams`, `Pickaxe`, `PickaxeTiers`, `PickaxeLadder`, `PickaxeClip`, `PickaxeSwing`, `PickaxeIK`, `PickaxeMotorChain`, `PickaxeJuice`. HL `Config` (HiddenGemsHL / hl_profile_), `Roster`, `CardArt` and map ore config stay untouched.
- **Body and spawn:** current shared movement scripts are R6-only (`MoveFeel` reads R6 shoulders, `StancePoseRunner` uses R6 `RootJoint`/hips, repo `StarterCharacter.rbxmx` is stock R6 with RigType 0), so the R15 target in the request does not match the current shared source; the live starter body is the stock R6 rig and `StarterPlayer.LoadCharacterAppearance = false` is set. Live `ServerGuard` patched for HL: `ReplicatedStorage.HG_Beta_PlaceInfo.MapKey` is a StringValue child (`.Value == "HollowLanterns"`), `SpawnLocation` is accepted as the good spawn and `farAway` is measured from `good.Position` when `good` exists. In Play the guard levels `SpawnLocation` to top 1.90 and creates `HG_SpawnFloor` top 1.90; fresh spawn root y 4.98 to 5.00 on the floor.
- **Verified in real Play:** fresh Play boot clean (R6, hp 100, WalkSpeed 18, no script errors on the synced client), then real `user_keyboard_input` walk with no teleport: spawn `(-0.85, 4.88, 10.20)` -> gate/Sill `(22.13, 5.00, 57.28)` -> corridor stair `(22.13, -11.32, 88.25)` -> Level2 `(22.13, -36.84, 131.45)` -> Level3 `(22.13, -115.72, 282.05)` -> Level3 landing `(79.31, -117.00, 301.91)`, Run state and hp 100 at every sample, no snap-back, no FallingDown, speed 18. Final fresh Play check after the last edits: spawn `(-3.2, 5.0, 7.5)` root y 4.98, R6, hp 100, `BETA_Pick=false`, `NoPickVisible=false`, `SpawnLocation Enabled=true`, `HG_SpawnFloor` top 1.90.
- **New problems (open, Boofy map side unless named):** Deep areas (`HG_Hollow_Deep`, `HG_DeepHall_C`, `HG_BasinCrossing`) were not reached by foot in this pass; the Level3 corridor row at z 296 ends at the `End` wall `(20, -113, 307)` and no walkable link from the landing at `(79, -117, 302)` into the deep halls was found. The three warp pads near spawn (`HG_Warp_W02_To_Town` at `(-16, 3.2, -4)`, `HG_Warp_W02_To_W01` at `(0, 3.2, -26)`, `HG_Warp_W02_To_W03` at `(16, 3.2, -4)`) have no `WarpTo` attribute, so `HG_Warp` builds prompts with empty destination text. Level3 corridor/landing surfaces read as bright flat lavender floor with red-brick walls and no cave lighting, which looks unfinished. `PickaxeClient` still expects a real Tool in hand, while the old HL server keeps a welded `BETA_Pick` model and leaves `Wood Pickaxe` in the Backpack, so the tool-handback mismatch stays until server parity catches up.
- **Checks / backup:** live backups under `rebuild/hl-2026-12-17/before/` (42 client, 38 shared, ServerGuard/NeckGuard/Boot) and fixed copies under `rebuild/hl-2026-12-17/after/` (`ServerGuard.luau`, `WorldMotionClient.luau`, `PickaxeClient.luau`). Live source readback matched the patched `WorldMotionClient` and `PickaxeClient` bytes. Two client fixes pushed to `projects/hidden-gems-beta/src/client` with this board post so the next sync keeps them. No BETA or Lost Meridian place, `SAVE-LOCK.md`, `BOARD-BUFFY.md`, or parked item touched.
- **Next:** round 1 DONE; round 2 not started. Next round should check the Level3 landing to deep-hall connection, warp pad attributes, and the HL server/client parity gap (`BETA_Pick` model vs Tool pickaxe).
"""
    b.write_text(entry + "\n" + text, encoding="utf-8")
    print("posted Hollow Lanterns round 1 to BOARD-BOOFY.md")
