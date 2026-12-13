# The blocky body

One body for every player: the blocky R15 character from the owner's clips. `BetaServer/BlockyBody` keeps it,
and `Config.BLOCKY_BODY.enabled = false` gives the owner his own avatar back.

- **Same body for everyone.** The blocky R15 rig in `StarterPlayer.StarterCharacter`, every part at asset ID 0.
  A player's bundle, size or body type cannot change it.
- **No hats, no bought items.** `StarterPlayer.LoadCharacterAppearance = false` stops the platform from drawing
  the player's own avatar, and a fixed rig ignores a `HumanoidDescription` anyway.
- **The face is a decal.** A `Decal` named `face` on `Head`, set on every spawn and respawn. A description is
  never applied, because an apply puts the default face back.
- **The hip height is `Config.BLOCKY_BODY.hipHeight = 2.0`,** read off the shipped R15 rig. Confirm it on the
  real rig: the 1.35 in an old thread is not this body.
- **Walk 18 and sprint 26 stay.** The body changes what the character hits and where it stands, not its speed.
- **Cosmetics must come later as in-game items on our rig.** What a player buys on Roblox will not show, so the
  shop must say so, or players will think their items are broken.

The place runs it: `BetaServer/BlockyBody.start()` is wired, and BETA **v442** proved the body on the spawn deck
with four pictures in `captures/p161/p171-*.jpg`. The guard skips a character with no `Humanoid` or no
`RightHand` instead of refusing it by name, which is the one part of the earlier server half that was dropped.
