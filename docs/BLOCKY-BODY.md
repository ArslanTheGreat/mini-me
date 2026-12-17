# The blocky body

One stock body for every player: Roblox's stock R6 blocky rig with the flat black jacket and black
pants look from `Shared/BlockyLook`. `BetaServer/BlockyBody` watches every spawn and respawn and keeps
that body; `Config.BLOCKY_BODY.enabled = false` gives the owner his own avatar back.

- **Stock R6 at stock Roblox sizes.** `src/world/StarterCharacter.rbxmx` holds the seven stock R6
  parts at stock sizes (`HumanoidRootPart` 2x2x1, `Torso` 2x2x1, `Head` 2x1x1, arms and legs 1x2x1),
  with the linked R6 Motor6D joints and Humanoid RigType R6. Nothing in `src` resizes or repaints a
  player rig part.
- **Clean stock R6 look only.** `BlockyBody` never reads or applies the player's
  `HumanoidDescription`. It builds a fresh `HumanoidDescription` with stock blocky scale
  (`HeightScale`, `WidthScale`, `DepthScale`, `HeadScale` = 1; `BodyTypeScale`, `ProportionScale` = 0),
  no accessories and no head mesh override, writes only the `BlockyLook` Shirt and Pants ids (each
  checked with `MarketplaceService:GetProductInfo`), and applies that with
  `Humanoid:ApplyDescription`. The player's own avatar, accessories, head and scale cannot reach
  the R6 body. A failed id leaves that slot blank; it never falls back to the player's clothes.
- **No mashup dressing.** No fixed `COLOURS` paint (jacket torso, blue trousers, white gloves or
  shoes), no `HG_Collar`, no `HG_Hair` model and no welded fake blocks. The repo copy had none; the
  guard now fails if any of that returns or if another `src` file paints or resizes a rig part.
- **First frame already R6.** `StarterPlayer.LoadCharacterAppearance = false` keeps the platform from
  adding a second body, and the beta build ships a real R6 `StarterCharacter`.
- **Swap fallback kept.** If an old saved place loads a non-R6 body, `BlockyBody.swap` builds stock
  R6 from the same clean stock description with
  `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`, keeps the root CFrame
  and replaces the old body. The swap prints
  `[BlockyBody] swapped loaded non-R6 body for stock R6 with the flat BlockyLook clothes: <name>`. Round 1 of
  the R6 rebuild audit (`977be23`, 03:37 UTC) adds stale-character guards: `swap` checks
  `player.Parent`, `character.Parent` and `player.Character` after the yielding description lookup
  and destroys a stale description; `swapBody` checks again after the model build and destroys a
  stale model instead of replacing a newer body.
- **Start log kept.** `BlockyBody.start()` prints `[BlockyBody] R6-only body on: ...`.
- **HipHeight stays 0.** The module never writes `Humanoid.HipHeight`.
- **Walk 18 and sprint 26 stay.** Stock R6 `Animate` walk and run clips drive the limbs;
  `MovePoseRunner` writes no limb joint.

The place runs `BetaServer/BlockyBody.start()` from `UltimateBoot` and `GirlCards.start()`. The PC
chat owns the Studio/Play check of the place; this workspace has no Studio.

The 10 real-play checks for the R6 milestone are in `docs/R6-ACCEPTANCE.md` and mirrored in
`docs/MAP-AUDIT-20.md`; no row is marked passed in this workspace. The repo-desk check at 03:05 UTC
(`bf3381e`) recorded the real R6 `StarterCharacter.rbxmx` (7 parts, 6 linked `Motor6D`, no R15
parts) with `LoadCharacterAppearance = false`; the four owner-Play faults it left open are fixed in
the repo as of 03:16 UTC.

**Blocky look (2026-12-16, `2420d4c`):** `src/shared/BlockyLook.luau` now holds the flat public
catalog pair: Shirt `122826810369690` (Basic Black Jacket with White T-Shirt, classic Shirt type 11)
and Pants `8844410314` (Black Pants White Shoes, classic Pants type 12), replacing Shirt
`4047884046` and Pants `398633812` (`b1c3e115`). `BlockyBody` writes both onto the player's own
`HumanoidDescription` on every spawn and respawn, checks each ID with
`MarketplaceService:GetProductInfo`, and falls back to the player's own clothes for a slot that
fails; `projects/hidden-gems-beta/docs/BLOCKY-LOOK.md` explains it. The swap is landed in code and
bike-shed-free (the pair is settled). **PC-chat-reported Play check on the re-applied R6 rig:** Play showed the stock R6 body (7 parts, 0 R15 parts, stock sizes) wearing this flat pair: jacket with white cuffs and black trousers with white shoes. Frames are reported at `captures/r6-reapply/01-stand-front.jpg`, `02-stand-side.jpg`, `03-walk.jpg` and `06-swing-contact.jpg`; that folder is not in this repo or origin, so the result is recorded from the PC-chat report without local frame verification. The place is an unsaved Edit state, not published.

**Dated note (2026-12-17, `d27cc07a`):** the fallback and the apply to the player's own `HumanoidDescription` described in the `2420d4c` paragraph above are removed. `BlockyBody` now applies a clean stock R6 description with stock scale, no accessories and only the checked `BlockyLook` Shirt and Pants ids; a failed id leaves that slot blank and never falls back to the player's own clothes. The top section and `d27cc07a` are current; the `2420d4c` paragraph stays as history.

**Pickaxe grip basis (2026-12-16):** `projects/hidden-gems-beta/src/shared/Pickaxe.luau` on `origin/main` now has `Pickaxe.GRIP_LEAN_OUT_DEG = 0` and `Pickaxe.GRIP_LEAN_FORWARD_DEG = 45`, matching the Play-proven grip: standing 43.7° off vertical, head up over the shoulder, first contact 24.6°. The PC-chat local commit `5a9059c` was not reachable here, so the two constants were set directly with the existing `r6GripBasis()` shape and right-grip guard unchanged; nothing else in that file or game changed. The 0/45 basis computes 45° standing and 30° at the stage 1 frame 7 contact pose. Do not copy 8/12 again. No Studio or Play run by this desk.

## Known Studio trap: a script sync does not install the R6 rig

A script sync copies Luau scripts only. It does not install a Studio `StarterCharacter` model and
does not set the `StarterPlayer.LoadCharacterAppearance = false` property. So the Studio place can
keep spawning the owner's R15 avatar (Lego hands, sideways pickaxe) even though `bf3381e` shipped the
stock R6 rig (`src/world/StarterCharacter.rbxmx`, 7 parts) and the R6 acceptance proof passed. Repo
tests and scripts can be green while Studio still shows R15.

To fix the Studio place, a person must do these exact steps in Studio:

1. Put the R6 `StarterCharacter` from `projects/hidden-gems-beta/src/world/StarterCharacter.rbxmx`
   under `StarterPlayer` (as `StarterPlayer.StarterCharacter`).
2. Remove any old `StarterCharacter` under `StarterPlayer` first, so only the stock R6 one remains.
3. Set `StarterPlayer.LoadCharacterAppearance = false` in the Properties window.
4. Start Play and check that `Humanoid.RigType` is `R6` and the body has 7 parts:
   `HumanoidRootPart`, `Torso`, `Head`, `Left Arm`, `Right Arm`, `Left Leg` and `Right Leg`.

## R6-only reblock fix (2026-12-16)

The owner reported that the player still looked like a scaled R15 with separate lego hands instead of
the classic 7-part R6 blocky rig. The build already shipped a stock R6 `StarterCharacter.rbxmx`
(7 parts, 6 stock `Motor6D`, no R15 parts, stock sizes) and `LoadCharacterAppearance = false`, so the
fault was in `BlockyBody`: on every spawn it fetched the player's full avatar description with
`Players:GetHumanoidDescriptionFromUserIdAsync(player.UserId)` and applied it with
`Humanoid:ApplyDescription`, and the swap path built R6 from that same description. That
description carries the player's avatar scale fields and accessories, so it could scale the body
and add R15-style extra parts (hands/accessories) onto the R6 rig.

The fix removes all reads of the player's avatar description (`GetHumanoidDescriptionFromUserIdAsync`,
`GetHumanoidDescription`, `GetAppliedDescription`) and all fallback to the player's own clothes.
Every spawn and respawn now applies a clean stock description: stock R6 scale, no accessories, no
head mesh override, only `BlockyLook.shirtAssetId` and `BlockyLook.pantsAssetId` (each type-checked)
via `Humanoid:ApplyDescription`. A non-R6 body is still swapped for stock R6 built from that same
clean description, at stock R6 sizes. Source-level tests `test_blocky_body` and `test_blocky_look`
pin the clean description, the stock scale values, the no-accessory rule and the swap path.

**Real Studio Play proof is still owed.** No Studio Play run was made by this repo desk. One Play
screenshot is needed showing the classic 7-part R6 blocky body (no lego hands, no scaled/mini R15)
wearing the flat black jacket and black pants on spawn and after one respawn, with the R6
`StarterCharacter` installed in Studio as in the trap steps below.

PC-chat report (2026-12-16): the steps above were applied and Play confirmed `StarterPlayer.LoadCharacterAppearance = false`, `StarterPlayer.StarterCharacter` as the stock R6 model (7 parts, 6 stock `Motor6D` joints), `Humanoid.RigType = R6`, 7 body parts, 0 R15 parts, stock sizes, and the pickaxe at 76.9° flat before and 43.7° standing / 24.6° contact after. The place is an unsaved Edit state, not published. Frames are reported at `captures/r6-reapply/01-stand-front.jpg`, `02-stand-side.jpg`, `03-walk.jpg` and `06-swing-contact.jpg`; they are not in this repo or origin yet. This desk did not run Studio or Play.
