# The player body

Hidden Gems uses the **stock R6 character with the player's own Roblox look**. `BetaServer/BlockyBody`
removes the old black starter rig, leaves stock R6 alone, and swaps any loaded R15 body for stock R6.

- **Real avatar in R6.** `StarterPlayer.LoadCharacterAppearance = true` lets Roblox load each player's
  body colours, shirt, pants and accessories. The saved place is still R6; the module never expects
  R15 joints.
- **Black starter rig removed.** `BlockyBody.start()` destroys `StarterPlayer.StarterCharacter` at
  server start and reloads any player already spawned from it. The old pass 171 blocky R15 body is gone.
- **Loaded R15 swap.** If the place still loads a body as R15, `BlockyBody.swap(character)` reads
  `Humanoid:GetAppliedDescription()` (with the user-id description as fallback),
  gets a stock R6 model from `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`,
  keeps the root CFrame, sets `player.Character = model`, parents the model and destroys the old body.
- **No body writes on R6.** A stock R6 body is returned unchanged: no face decal, body colours,
  clothes, accessories or `Humanoid.HipHeight` write. R6 uses HipHeight 0; the old R15 value 2.0
  would float the avatar. The R6 pickaxe uses `HGGrip` on `Right Arm`; R6 has no `RightHand`.
- **Walk 18 and sprint 26 stay.** `Config.BLOCKY_BODY.enabled = false` still switches the guard off.
- **For Boofy / the saved place:** delete `StarterPlayer.StarterCharacter` (the all-black rig) from the
  place when convenient. Our script already removes it at runtime, so play works without that save.
