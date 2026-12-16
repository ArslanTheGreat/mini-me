# The player body

**R6-only body state (2026-12-16 02:53 UTC):** the repo now matches the
Play-proven PC copy. The beta place build ships a real stock R6 `StarterCharacter` and sets
`StarterPlayer.LoadCharacterAppearance = false`; `BlockyBody` stays as the watcher/fallback that
copies the player's look onto R6 and swaps any loaded non-R6 body for stock R6. The earlier repo
copy carried `cb4c835`'s remove-`StarterCharacter` / `LoadCharacterAppearance = true` code; that is
replaced. The mashup dressing (`HG_Collar`, `HG_Hair`, fixed colours) the owner saw in the build is
not in this repo copy, and the new `BlockyBody` does not paint or weld anything onto the rig.
**Repo-desk check at 03:05 UTC (`bf3381e`):** the beta project builds `StarterPlayer.StarterCharacter`
from `src/world/StarterCharacter.rbxmx` (7 parts, 6 linked `Motor6D`, no R15 parts) with
`LoadCharacterAppearance = false`; `BlockyBody` copies the look and swaps non-R6 as fallback; the
four owner-Play faults stay open until the build chat's next push lands and the owner checks Play.

Hidden Gems uses a **real stock R6 `StarterCharacter` with the player's own Roblox look copied onto it**.
`BetaServer/BlockyBody` is the watcher and fallback around that rig.

- **Real R6 starter in the place build.** `projects/hidden-gems-beta/default.project.json` ships
  `StarterPlayer.StarterCharacter` from `src/world/StarterCharacter.rbxmx`: a stock R6 `Model` with
  `Humanoid` (`RigType = R6`, `HipHeight = 0`), seven parts (`HumanoidRootPart`, `Torso`, `Head`,
  `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg`) and six linked `Motor6D` joints (`RootJoint`,
  `Neck`, `Left Shoulder`, `Right Shoulder`, `Left Hip`, `Right Hip`). No R15 parts are present.
- **No auto appearance overlay.** The build sets `StarterPlayer.LoadCharacterAppearance = false`, so
  the platform does not replace the R6 starter or stack another appearance on it. The first frame is
  already R6, with no swap flash.
- **Look copied on every spawn and respawn.** `BlockyBody.start()` hooks `Players.PlayerAdded` and
  `player.CharacterAdded`. On each character, `descriptionFor` reads the player's
  `HumanoidDescription` from `Players:GetHumanoidDescriptionFromUserIdAsync(player.UserId)` (with
  `Humanoid:GetAppliedDescription()` and a stock `HumanoidDescription` as fallbacks), then
  `Humanoid:ApplyDescription` copies the shirt, pants, skin, torso and accessories onto the R6 body.
  No `Humanoid.HipHeight` write is made; R6 uses 0.
- **Loaded non-R6 body is a fallback swap.** If a saved place still loads a non-R6 body,
  `BlockyBody.swap(character)` builds stock R6 with the same look through
  `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`, keeps the root CFrame,
  sets `player.Character = model`, parents the new model and destroys the old body. No branch leaves a
  non-R6 body in place.
- **Started early and idempotent.** `UltimateBoot` starts `BlockyBody` before the rest of server boot,
  and `GirlCards.start()` keeps the call. `Config.BLOCKY_BODY.enabled = false` still switches the guard off.
- **R6-only swing and stance.** The pickaxe grip uses `Right Arm` only; `PickaxeMotorChain` and
  `PickaxeIK` are R6-only disabled stubs; `RigPart` and `MovePoseRunner` accept `Motor6D` R6 joints only;
  `PickaxeSwing` writes the `Right Shoulder` `Motor6D` on the R6 rig. The old R15 routes are gone.
- **Walk 18 and sprint 26 stay.** The body numbers in `Config.BLOCKY_BODY` stay as they were; only the
  R6 body path reads them.
- **For Boofy / the saved place:** keep `StarterPlayer.StarterCharacter` as the real R6 rig and
  `LoadCharacterAppearance = false`; do not delete the template. Do not build on the mashup dressing
  (`HG_Collar`, `HG_Hair`, fixed colours) if it still exists in the saved place.
- **Open owner-Play faults (all four stay open until the build chat's next push lands):** the mashup
  dressing the owner saw in the build/place (`HG_Collar`, `HG_Hair`, fixed colours; not in this repo
  copy, must not be added); legs lifting into the torso from `MovePoseRunner.luau` `joint.C0` writes;
  the yellow swing trail in `MineLifeClient.luau` `swingArm` and `PickaxeJuiceClient.luau`; and the
  pickaxe not swinging in live play (`PickaxeSwing.luau` / `MineLifeClient.luau`). See
  `docs/MAP-AUDIT-20.md`.
