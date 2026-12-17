# SPRINT-WIND-SIDES - the simple sprint wind

Short note for the simplified sprint burst wind in `projects/hidden-gems-beta/src/client/SprintWind.luau`
(place path `StarterPlayer.StarterPlayerScripts.BetaClient.SprintWind`). Also copied byte-identical to
`projects/hidden-gems/Client/SprintWind.luau` for the HL/LM map tree parity check.

## Final look

- **Trigger:** the rising edge of `HG_SprintBurst` (PlayerMoves sets it when sprint starts and clears it
  when sprint stops). The wind stops as soon as the burst ends or sprint stops; steady sprinting emits
  nothing. Gale - Long Wind still reuses the same emitters at full strength for its 6.0 s window.
- **Lines:** 8 thin air lines per burst. 3 come from the left side, 3 from the right side and 2 from
  behind the chest. No front point.
- **Where:** one chest row on the body. Side points sit at `x = -1.15` and `x = +1.15`, `y = 0.45`; the
  back point sits at `z = +0.55`, `y = 0.45`. Lines travel straight back parallel to one another along
  the flat movement direction, so they rush past the left and right sides of the R6 body.
- **Speed and fade:** 55-75 studs/s backward, life 0.16-0.24 s, transparency 0.10 -> 1.00 across the
  short life. The last line is gone in under 0.3 s.
- **Thin, no glow:** size 0.08 -> 0.14 -> 0.03, squash -8 stretched along travel, pale blue-white
  `#F0F8FF`, `LightEmission = 0`, zero spread.
- **Sound:** one short low-volume one-shot whoosh (`rbxasset://sounds/swordslash.wav`, volume 0.25).
- **Cheap and safe:** one invisible anchored host part on the character, 3 attachments, 3 emitters,
  1 sound, 0 GUI, no camera read/write. Nothing ticks while idle; the follow loop runs only while a
  burst or Gale is active. The host is cleared and published on `CharacterRemoving`, `Humanoid.Died`
  and leaving, and on the next `CharacterAdded`.

## Removed from the old wind

The 3 rings (head, chest, waist), the front emit point, 32 streaks, the separate brighter/faster side
style with `LightEmission` 0.95/1.0, and the long 0.42-0.68 s life. There is no aura, trail, beam,
highlight, light, decal or extra particle system.

## Test and Play status

`scripts/test/test_sprint_wind.py` checks the simple side-line spawn, the thin quick fade, the off
path when the burst/sprint stops, and the safe respawn/death/leave cleanup. This is TEST ONLY: no
Studio Play ran and no Play frame is claimed.

A Play check on Master's PC still needs: the burst shows a few thin lines mainly along both sides of
the R6 body with a couple behind; they fade in under 0.3 s; steady sprinting stays clean; respawn,
death and sprint stop leave no lingering wind or host part; and one frame at about 0.1 s after the
burst press plus one at 0.4 s.
