# The portal rifts in the two stone arches

Pass 141, 12 Dec 2026. One build, one rift per door, the colour of the place it leads to.

The owner's spec: an open rift inside a stone arch, a sill above ground, a glowing rim, and light
spilling on the floor. Gold for Wellmouth, green-teal for Hollow Lanterns (W02), blue-violet for Lost
Meridian (W03). The surface turns slowly and steps brighter at 12 studs. The glow is the same for
everyone, and it does not change the day and night.

## What was wrong in the live place

Read in Play at the server, before any change:

- Both arches were **gold** `#FFC460`: `Door_HollowLanterns` and `Door_LostMeridian`. The module took
  the colour of the place you stand in, so both Wellmouth arches took Wellmouth's gold.
- The three bands sat at the **same spot** as direct children of the door, with no `RiftSwirl`, so the
  turn loop found nothing to turn. Nothing moved on either rift.
- The brightness step read `Players:GetPlayers()[1]` only: the first player in the list lit the room
  for everyone, and every other player was invisible to it.
- The `Gem` on the lintel was a fixed gold, so a gold plate sat on every door.

## What changed

`projects/hidden-gems-beta/src/server/TravelDoors.luau`, three small edits:

1. The rift colour now comes from **the destination**: `Cfg.byPlace[Places[door.key]].colour`.
   Wellmouth is gold, Hollow Lanterns green-teal, Lost Meridian blue-violet. The two arches in
   Wellmouth therefore show green-teal and blue-violet, and every arch back to Wellmouth shows gold.
   Same build, one colour apart.
2. The lintel `Gem` takes the door's own colour, so gold is only on an arch that leads to Wellmouth.
3. The step reads the **nearest** player, not the first one. It is still set on the server, so every
   player sees one glow, and one player walking up lights it for the room.

Nothing else in the module changed: the frame, the 8.00 clear height, the 5.60 opening, the sill, the
spill, the prompt and the jump are as they were.

## The proof, in Play on BETA

Run in the live server after the change, player character in the town:

| what | read |
| --- | --- |
| Hollow Lanterns arch rift | `#40D6B0` green-teal, 5.60 x 8.00 opening |
| Lost Meridian arch rift | `#7E70FF` blue-violet, 5.60 x 8.00 opening |
| bands | 3, in one swirl, 5.2 x 0.22 x 0.20 |
| turn | band angle 62.43° to 124.20° in 3.5 s = **18° per second** |
| step at 13 studs | rim 1.20, floor 0.60 (the far values) |
| step at 7 studs | rim 3.00, floor 1.80 (the near values) |
| floor light | range 20 studs, brightness 0.60 far / 1.80 near |
| spill disc | 6.0 x 0.06 x 6.0, centre 4.5 studs out from the door |
| clear height | 8.00 under the lintel, 5.60 wide: unchanged |

Stills, camera 15 studs out, eye height 6:
`captures/p141/rift-door-hollowlanterns-1.jpg`, `captures/p141/rift-door-lostmeridian-1.jpg`.

## What the stills show that is still wrong

- **The three bands read as a white X**, not as a turning surface. Neon at 0.10 transparency goes
  white in daylight, so the colour is only on the centre.
- **The rift body barely reads.** The ellipsoid is thin and pale in daylight, so the arch still looks
  open to the street behind it.
- **The rim `Highlight` is not visible in daylight** at this distance.

These are look defects, not the colour rule, and they are not fixed in this pass. The next visual
pass should make the bands the rift colour at higher transparency, and give the surface a brighter
core or a darker backing so the opening reads as a hole.

## What is not proven

- **The saved place does not have this yet.** BETA runs the door module that was saved before this
  edit, so the fix shows after the next build and save from `src`. This pass proved the build by
  running it live; nothing was saved and no place version was published.
- **The W02 and W03 arches were not shot.** Those two Studio windows are open in Edit, not Play, so
  no character walk and no Play still was possible there. Their doors come from the same module and
  take gold and the other colour by the same rule.
- **Multiplayer is by design, not tested.** The brightness is set on the server for everyone, but only
  one client was in the session.
- **The edit is not compiled here.** This VM has no rojo and no luau binary, so `roblox_build.py`
  stops at "rojo not found". The change is three reviewed lines; it needs the build chat's compile.
