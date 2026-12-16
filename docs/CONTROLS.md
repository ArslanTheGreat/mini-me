# CONTROLS - one thumb on a phone

Spec only. No game code. Phone-first: every move works with one thumb at a time.
## 1. Every move
| move | input today | phone input | exists? |
| --- | --- | --- | --- |
| Walk | WASD / left stick | left stick | yes |
| Sprint | Shift; phone stick at edge 0.4 s | hold-forward 0.4 s (decided) | yes |
| Sprint burst | starts on the sprint edge | holds stick at edge | yes (v666) |
| Jump | Space / jump button | tap jump | yes |
| Double jump | tap jump again in air | tap jump again | yes (v651) |
| Jump tuck | same as double jump | same | yes (v660) |
| Pickaxe swing | click, F, pad X, tap world | tap rock or world (decided) | yes |
| Climb | none | hold stick into wall; takes over from sprint | no (plan #10) |
| Crouch | C cycles stand -> crouch -> prone -> stand | small hold; none exists, Boofy HUD list | yes desktop (C; stock R6 pose `60af8a8`; R6 only) |
| Prone | same C cycle | same small hold; waits on crouch | yes desktop (C; stock R6 pose `60af8a8`; R6 only) |
| Parkour vault | none | run into low wall | no (plan #9) |
| Ultimates | tap UltimateBar / V | tap the bar | 3 of 6; Verdant first (plan #12) |
## 1a. Keys landed in rounds 2 and 3 (2026-12-15 23:18 to 2026-12-16 01:03 UTC)

- **G** switches quality HIGH/LOW in `QualityClient`; it is the only G owner in `src`, and the
  handler ignores keys while a text box is focused.
- **K** opens and closes the girl gear panel in `GearPanel` (moved off G in round 2); the handler
  also ignores a focused text box.
- **R** rotates the party in `GirlCardsClient` (moved off Q in round 3), with a focused-text-box
  guard.
- **Q** is the loose-core `TakePrompt` key in `PhysicalMining` only.
- **Right click and gamepad Y** are the only `HG_Use` bindings in `ToolInput`; Q was removed from
  `HG_Use` in round 2.
- **C** cycles stand -> crouch -> prone -> stand in `PlayerMoves`; `60af8a8` makes the stock R6
  body visibly pose for crouch and prone. The owner's Play report on 2026-12-16 confirms R6 crouch
  and prone show; R6 is the only player rig. The R6-only guard keeps the R6 `RootJoint`/hips route
  and rejects any non-R6 rig.
- **R6-only swing and body (`373db14`, `cb4c835`):** `PickaxeSwing` writes the R6 `Right Shoulder`
  Motor6D in the render step; the owner's Play report confirms the swing shows. `BlockyBody` starts
  early from `UltimateBoot`, removes `StarterPlayer.StarterCharacter`, leaves stock R6 alone and
  swaps every loaded non-R6 body to stock R6 with the player's look inside `CharacterAdded` on
  every spawn and respawn. The R15 player paths are removed from the pickaxe grip (`Right Arm`),
  `PickaxeMotorChain` and `PickaxeIK` (disabled R6-only stubs), `RigPart`, `MovePoseRunner` (`Motor6D`
  only) and `MineLife` (`Right Arm`); both Rojo projects ship no `StarterCharacter`.
  `test_r6_only_rig.py` and `test_blocky_body.py` guard it.
- **Final R6-only state (target, 2026-12-16 02:43 UTC; corrected 02:48 UTC):** the saved place keeps
  the real R6 `StarterCharacter`, `StarterPlayer.LoadCharacterAppearance = false`, and
  `BlockyBody.swap` stays as the fallback for any loaded non-R6 body. The stance and pickaxe swing
  stay R6-only. **Open owner-Play faults:** the earlier "R6-only done" claim was code-and-test
  checked only; the owner found mashup dressing in `BlockyBody.luau` (`HG_Collar`, `HG_Hair`, fixed
  colours), legs lifting into the torso from `MovePoseRunner.luau` `C0` writes, the yellow swing
  trail still in `MineLifeClient.luau` `swingArm` and `PickaxeJuiceClient.luau`, and the pickaxe not
  swinging in live play (`PickaxeSwing.luau` / `MineLifeClient.luau`). See `docs/MAP-AUDIT-20.md`.
  Repo caveat: `origin/main` at `53d40da` still carries `cb4c835`'s remove-`StarterCharacter` and
  `LoadCharacterAppearance = true` code; the build chat's fix is not on `origin/main` yet.
- **Final QC (round 20, `6dc44bf3`):** no key changed after round 3. PhotoHelper now exposes
  `_G.HG_SHOT` and `_G.HG_CAM_RELEASE`; it adds no on-screen button. The only failing UI contract
  row is the read-only `HudButtons` 11 px font.

## 2. The one-thumb rule
- No move may need two touches at once. One move is one hold, one tap or one auto trigger.
- **Conflict:** sprint + jump + climb on one thumb. Sprint is hold-forward, climb is hold-forward into a wall, and jump is the other thumb; climb takes over the stick, never asks for a second touch.
- Jump and double jump are taps, never holds. Vault is auto; ultimates are a tap on the bar.
## 3. Buttons today (read only; Boofy owns them)
| button | where | mark |
| --- | --- | --- |
| BAG | SnipeHud bottom row | keep; board stays in bag |
| GEMS | SnipeHud row, bound in HudButtons | keep |
| PARTY | SnipeHud row | SOON; disabled in HudButtons |
| MAP | SnipeHud row | SOON; disabled in HudButtons |
| SHOP | SnipeHud row, bound in HudButtons | keep |
| SET | SnipeHud row | keep; settings |
| CLOSE | HudButtons panels | keep |
| TOOLS | HudButtons / BAG panel | keep |
| GEMS, SHOP, TOOLS rows | HudButtons panels | keep (dynamic labels) |
- No button says SWING or SPRINT. SWING, SPRINT and BOARD are already gone.
## 4. Cheapest phone solutions, in order
1. **Hold-to-sprint:** stick edge 0.4 s, already in PlayerMoves. Risk: stick drift starts sprint.
2. **Tap the rock to swing:** tap world already swings. Risk: a camera drag or HUD tap can miss.
3. **Auto-climb when pressed against a wall:** hold forward, no button. Risk: accidental grabs; keep the 3.0-stud ray and 10° check tight.
## 5. Decided by Master
- No new buttons. No on-screen SWING, SPRINT or BOARD. Pickaxe swings on any tap; hold-forward 0.4 s sprints; board stays in BAG.
- Climb takes over the stick when pressed into a wall.
- Crouch has no control today. A small CROUCH hold is on Boofy's HUD list, not ours; prone waits on it too.
## 6. What we do not change
- No new HUD work by us. No change to locked movement: walk 18, sprint 26, turn, jump and tuck stay.
