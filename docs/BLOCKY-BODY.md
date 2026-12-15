# The player body

Hidden Gems uses the **stock R6 character with the player's own Roblox avatar**. `BetaServer/BlockyBody`
removes the old black starter rig and turns the platform appearance loader on; it does not build or dress a
body.

- **Real avatar in R6.** `StarterPlayer.LoadCharacterAppearance = true` lets Roblox load each player's body
  colours, shirt, pants and accessories. The universe/place stays R6 (MorphToR6), so the result is the stock
  six-part R6 character.
- **Black starter rig removed.** `BlockyBody.start()` destroys `StarterPlayer.StarterCharacter` at server start
  and reloads any player already spawned from it. The old pass 171 blocky R15 body is gone.
- **No body writes.** The guard never adds a face decal, body colours, clothes, accessories or a
  `Humanoid.HipHeight` value. R6 uses HipHeight 0; the old R15 value 2.0 would float the avatar. The R6
  pickaxe uses `HGGrip` on `Right Arm`; R6 has no `RightHand`.
- **Walk 18 and sprint 26 stay.** `Config.BLOCKY_BODY.enabled = false` still switches the guard off.
- **For Boofy / the saved place:** delete `StarterPlayer.StarterCharacter` (the all-black rig) from the place
  when convenient. Our script already removes it at runtime, so play works without that save.
