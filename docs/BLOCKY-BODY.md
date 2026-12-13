# The blocky body

One body for every player: the blocky R15 character from the owner's clips. `Server/BlockyBody` keeps it, and
`Config.BLOCKY_BODY = false` gives the owner his own avatar back.

- **Same body for everyone.** The blocky R15 rig in `StarterPlayer.StarterCharacter`, every part at asset ID 0.
  A player's bundle, size or body type cannot change it.
- **No hats, no bought items.** `StarterPlayer.LoadCharacterAppearance = false` stops the platform from drawing
  the player's own avatar, and a fixed rig ignores a `HumanoidDescription` anyway.
- **The face is a decal.** A `Decal` named `face` on `Head`, set again after every respawn. A description is
  never applied, because an apply puts the default face back.
- **The hip height is `Config.body.hipHeight = 2.0`,** read off the shipped R15 rig. Confirm it on the real rig:
  the 1.35 in an old thread is not this body.
- **Walk 18 and sprint 26 stay.** The body changes what the character hits and where it stands, not its speed.
- **Cosmetics must come later as in-game items on our rig.** What a player buys on Roblox will not show, so the
  shop must say so, or players will think their items are broken.

The BETA chat puts it in the place: copy `projects/hidden-gems-beta/src/server/BlockyBody.luau` into
`ServerScriptService/Server`, call `BlockyBody.start()` once from the server boot, and set
`StarterPlayer.StarterCharacter` to the blocky R15 rig.
