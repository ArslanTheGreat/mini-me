# BLOCKY-BODY-PLAY-RUNBOOK - Studio setup and one Play proof for R6 rows 2 and 4

Queue item: repo/doc side only, TEST ONLY. No Studio call, no save, no publish. This page is for
the Studio chat that holds Studio for the Play pass. It closes **R6 acceptance rows 2 and 4** (and
re-shows row 1) in `docs/R6-ACCEPTANCE.md` for the shipped look `d27cc07a`.

## Rules for the Studio chat

- **One Studio owner.** Confirm no other chat owns Studio before the pass
  (`docs/PLAY-PROOF-PROTOCOL.md`). One Studio call at a time.
- **No save without the SAVE-LOCK.** Read `SAVE-LOCK.md` first. Only the holder saves, and never
  while another side holds the lock.
- **No publish.** Nothing here publishes.
- **Do not edit `BlockyBody`, `BlockyLook` or any rig part in Studio.** The repo is the one truth;
  the StarterCharacter comes from the repo file.
- **One Play pass.** On a first timeout make at most one more single call. On a second timeout
  stop, write `Studio not answering`, mark the proof blocked, do not retry. No saved proof, no PASS.

## Step 1 - set the two Studio properties (Edit, by hand)

1. Open the newest saved BETA place in Studio Edit.
2. Delete any old `StarterCharacter` under `StarterPlayer` (so only one remains).
3. Insert `projects/hidden-gems-beta/src/world/StarterCharacter.rbxmx` as
   `StarterPlayer.StarterCharacter` (exact name `StarterCharacter`). Do not rename its parts.
4. Select `StarterPlayer` and set `LoadCharacterAppearance = false` in the Properties window.

## Step 2 - read back that the rig is stock R6 (Edit command bar)

Run this in Studio Edit and keep the printed lines with the proof:

```lua
local sp = game:GetService("StarterPlayer")
print("LoadCharacterAppearance", sp.LoadCharacterAppearance)
local sc = sp:FindFirstChild("StarterCharacter")
print("StarterCharacter", sc and sc.ClassName)
if sc then
	local hum = sc:FindFirstChildOfClass("Humanoid")
	print("template RigType", hum and hum.RigType)
	local parts, r15 = {}, 0
	for _, d in ipairs(sc:GetDescendants()) do
		if d:IsA("BasePart") then
			table.insert(parts, d.Name .. " " .. tostring(d.Size))
		end
		if d.Name:match("Hand$") or d.Name:match("UpperArm$") or d.Name:match("LowerLeg$") then r15 += 1 end
	end
	print("parts", #parts, table.concat(parts, ", "))
	print("rl5 parts", r15)
	local joints = {}
	for _, d in ipairs(sc:GetDescendants()) do
		if d:IsA("Motor6D") then table.insert(joints, d.Name) end
	end
	print("joints", #joints, table.concat(joints, ", "))
end
```

Expected: `LoadCharacterAppearance false`; `StarterCharacter Model`; `template RigType R6`; `parts 7`
= `HumanoidRootPart 2, 2, 1`, `Torso 2, 2, 1`, `Head 2, 1, 1`, arms and legs `1, 2, 1`; `rl5 parts 0`;
`joints 6` = `RootJoint, Neck, Left Shoulder, Right Shoulder, Left Hip, Right Hip`.

Also open the saved place's `ServerScriptService.BetaServer.BlockyBody` source and confirm it has
**no** `GetHumanoidDescriptionFromUserIdAsync`, `GetAppliedDescription`, `COLOURS`, `HG_Collar`
or `HG_Hair`. If it has any of them, the saved place carries an old script: say so on the board,
do not mark a row, and let the repo/build side land the newest script first.

Then require `ReplicatedStorage.Shared.BlockyLook` and confirm `shirtAssetId = 122826810369690`
and `pantsAssetId = 8844410314`.

## Step 3 - one Play pass: two clips, 5 frames per clip

Start Play. The server console must print:
`[BlockyBody] R6-only body on: appearance false, StarterCharacter=StarterCharacter/R6; the watcher applies the stock R6 look and swaps any non-R6 body`.

Do not move or swing before the clean still (`f01`) is taken.

**Clip A, before respawn (`before`):** stand idle with the pickaxe in the right hand, walk one
stride, then one click for one swing (contact on frame 7).

1. `f01-spawn-front.jpg` - clean full-body front still at spawn, neutral light, no HUD; this is
   the row 3/4 clean still.
2. `f02-spawn-side.jpg` - clean full-body side still at spawn.
3. `f03-walk-stride.jpg` - middle of a walk stride.
4. `f04-swing-raise.jpg` - arm raised before contact.
5. `f05-swing-contact.jpg` - contact frame of the swing, pickaxe in the right hand.

**Die once, wait for the full 4.0 s respawn, start clip B only after spawn.**

**Clip B, after respawn (`after`):** same shots after respawn.

1. `f01-respawn-front.jpg` - clean full-body front still after respawn.
2. `f02-respawn-side.jpg` - clean full-body side still after respawn.
3. `f03-walk-stride.jpg` - middle of a walk stride after respawn.
4. `f04-swing-raise.jpg` - arm raised before contact.
5. `f05-swing-contact.jpg` - contact frame, pickaxe in the right hand.

Save everything under `captures/blocky-look-01/` (`proof.md`, `proof.json`, the 10 frames), per
`docs/PLAY-PROOF-PROTOCOL.md`. In Play, also read back on the live character at spawn and after
respawn: `Humanoid.RigType`, the 7 part names and sizes, R15 part count 0, no accessories, and
the applied description `Shirt` / `Pants` values.

## Step 4 - pass or fail for rows 2 and 4

**Row 2 - PASS only when all of these are seen in the frames and read-back, before and after one
respawn:**

- Classic 7-part stock R6 blocky body: `Humanoid.RigType = R6`; 7 parts `HumanoidRootPart`,
  `Torso`, `Head`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg` at stock sizes; no R15 parts;
  no extra welded blocks.
- Black jacket (Shirt `122826810369690`, Basic Black Jacket with White T-Shirt) and black pants
  (Pants `8844410314`, Black Pants White Shoes) on spawn and after respawn.
- Classic R6 blocky limbs, **no LEGO hands**, no player's own accessories, no head mesh override.
- No fallback to the player's own clothes (a slot that fails the `GetProductInfo` type check stays
  blank). Console shows the `[BlockyBody] R6-only body on: ...` line with `appearance false` and
  `StarterCharacter=StarterCharacter/R6`.

**Row 2 - FAIL** on any of: R15 or scaled/mini body, extra hand/accessory parts, LEGO hands, the
owner's own avatar or clothes, missing jacket or pants on spawn or after respawn, a swap log line
(`[BlockyBody] swapped loaded non-R6 body...`), or the wrong `LoadCharacterAppearance` /
StarterCharacter read-back.

**Row 4 - PASS only when all of these are seen in the clean stills and frames, before and after
respawn:**

- The body wears only the product-type-checked classic Shirt `122826810369690` and Pants
  `8844410314`.
- No painted fixed part colours (`COLOURS`), no white glove blocks, no welded dressing blocks.
- The white cuffs and white shoes are the catalog clothing by design, not painted part colours.
- No fallback to the player's own clothes.

**Row 4 - FAIL** on any of: a painted part colour or `COLOURS` paint, white glove blocks or
welded fake parts, the player's own clothes showing, or a catalog slot blank when
`GetProductInfo` returns the right type.

## Step 5 - record

Write `proof.md` and `proof.json` (commit, place version, change tested, clips `before` and
`after`, the 10 frame names, what was seen, what was not seen, play_passes 1, timeouts, result).
Post PASS or FAIL per row, one line of what you saw, on `BOARD-BUFFY.md`. Only mark a row passed
with saved frames in `captures/blocky-look-01/`.

## Open items (repo-side check, no game code changed)

1. `projects/hidden-gems-beta/src/shared/BlockyLook.luau` header comment (lines 9-11) still says a
   failed ID "keeps the player's own clothes". The code and `docs/BLOCKY-BODY.md` leave the slot
   blank. Comment only, no behaviour effect; an existing file, not edited here.
2. `docs/BLOCKY-BODY.md` older "Blocky look (2026-12-16, `2420d4c`)" paragraph and
   `docs/PLACE-CONTRACT.md` line 61 still describe the player's own `HumanoidDescription` apply
   and the per-slot fallback to the player's own clothes. Stale after `d27cc07a`; the top section
   of `docs/BLOCKY-BODY.md` and acceptance rows 2 and 4 are current.
3. `docs/R6-ACCEPTANCE.md` older history paragraph ("Design change after the final session
   (blocky look...)") still says "per-slot fallback to the player's own clothes". The row 2 and 4
   cells are current and stay OPEN.
4. `projects/hidden-gems-beta/src/shared/Config.luau` `BLOCKY_BODY` still carries `hipHeight = 2.0`
   (comment: shipped R15 rig), `face = "rbxasset://textures/face.png"` and the comment "puts the
   smile on the head". `BlockyBody.luau` never writes `HipHeight` or a face; `Config.luau` is
   read-only for the repo desk.
5. `docs/PROOF-LEDGER.md` has no row for `d27cc07a` (still the older `2420d4c` row only).
6. Repo code and tests match `docs/BLOCKY-BODY.md`: `BlockyBody.luau` clean stock R6 description,
   stock scale 1/1/1/1, no accessories, only `BlockyLook` Shirt/Pants with type check, no reads of
   the player's avatar, R6 swap, no `HipHeight` write, `StarterPlayer.LoadCharacterAppearance = false`
   in `start()`; `StarterCharacter.rbxmx` 7 stock parts, 6 `Motor6D`, RigType R6;
   `default.project.json` ships both settings. No game-code bug found.

## Open items status (2026-12-17 repo desk, TEST ONLY)

- **Items 1, 2, 3 and 5 closed in this pass.** The `BlockyLook.luau` header comment now says a
  failed id leaves the slot blank. `docs/BLOCKY-BODY.md`, `docs/PLACE-CONTRACT.md` and
  `docs/R6-ACCEPTANCE.md` carry dated supersede notes (2026-12-17, `d27cc07a`) and keep the old
  text as history. `docs/PROOF-LEDGER.md` already has the `d27cc07a` row (`r6 blocky body | 1 | ... |
  d27cc07a | TEST ONLY`, added by `1ae92f14`, present on `origin/main`), so no duplicate row was
  added.
- **Item 4 stays open.** `projects/hidden-gems-beta/src/shared/Config.luau` is read-only for the
  repo desk and was not edited. The `BLOCKY_BODY` keys `hipHeight = 2.0` and `face` (with the R15
  rig and smile comments) are unused: `BlockyBody.luau` never reads them. This is dead config, not
  a behaviour bug. Removing or updating those keys needs the Config owner.
