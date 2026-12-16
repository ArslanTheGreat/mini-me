# Round 15 — sprint wind streaks along the sides of the body, not straight behind

## Fault (round 14 Play, wind passes; baseline rounds 11-14 code, `.tmp_move/base12/b12-wind-wind-live.txt`)
All 32 streaks ran straight back, parallel, directly behind the body:
- every emitter was hardcoded `emitter.EmissionDirection = Enum.NormalId.Back` and
  `SpreadAngle = Vector2.new(0, 0)`;
- live dump during the burst: host travelLookDot 1.000, 12 emitters, total=32, alongTravel 0, side 0,
  straightBack 32 (every emitter dirLocal Back, angleToTravel 180, spread (0,0)).
The 12 emit points were already side-heavy in count (Head 1/4/4/1, Chest 1/4/4/1, Waist 1/5/5/1 =
13 left + 13 right + 3 front + 3 back), but the emission direction ignored the point.

## Fix (SprintWind.luau — own LocalScript in BetaClient, Character +9 module untouched)
- `pointEmission(ring, point)`: per-point emission direction in the host frame (host LookVector
  follows travel, so Back is straight behind, Left/Right are out to the body's sides):
  - Left point (13 streaks): `Enum.NormalId.Left`, attachment yawed `sideSweep = 20` deg toward the
    back -> stream leaves outward left and sweeps back; front 26 deg cone spread.
  - Right point (13): `Enum.NormalId.Right`, attachment yawed -20 deg -> outward right + back;
    spread 26.
  - Front point (3): leaves to one side and back, `frontSweep = 25` deg: Head left, Chest right,
    Waist left; spread 26.
  - Back point (3): keeps `Back` (straight behind) with `backSpread = 24` deg cone.
- New CONFIG fields: `spread = 26`, `backSpread = 24`, `sideSweep = 20`, `frontSweep = 25`,
  `rings[].frontEmit` (Head Left, Chest Right, Waist Left). Attachment CFrame = offset *
  CFrame.Angles(0, rad(yaw), 0); attachment attributes `Yaw`, `Spread`.
- Kept: 32 streaks, 12 points, 3 rings, 1 host part, 1 sound, 0 GUI, same speeds/life/colour
  (side 52..68 studs/s 0.52..0.68 s bright white, front/back 42..58 studs/s 0.42..0.58 s), squash
  -8, 0.25 s burst sound at 0.25 volume / 0.82 pitch, gale reuses the same emitters. No camera, no
  new asset.

## Measured angles (real Play, `r15-wind-wind-live.txt`, `r15-windside-wind-live.txt`, `r15-angles.txt`)
- Burst follow view (`wind`): host travelLookDot 1.000, 12 emitters enabled during the burst, burst
  rows 15 over 0.23 s, speed 26.8..29.0, lean 4.7..12.5. Live dump totals:
  `total=32 alongTravel(<50 deg)=0 side(50..130)=29 straightBack(>130)=3`.
  Per emitter (nominal direction, attachment yaw included):
  - Left points (Head 4, Chest 4, Waist 5): dirLocal Left, angleToTravel 110, sideDot -0.94,
    spread (26,26), speed 52..68, life 0.52..0.68, relRoot x -0.56..-0.78;
  - Right points (4/4/5): dirLocal Right, angleToTravel 110, sideDot +0.94, spread (26,26),
    relRoot x +0.56..+0.78;
  - Front points (3): dirLocal Left (Head, Waist) / Right (Chest), angleToTravel 115, sideDot
    -0.91 / +0.91, spread (26,26);
  - Back points (3): dirLocal Back, angleToTravel 180, spread (24,24), speed 42..58.
- Burst side view (`windside`): host travelLookDot 1.000, burst rows 15 over 0.23 s, speed
  26.6..29.0, same totals `total=32 alongTravel=0 side=29 straightBack=3`.
- Before the burst (setup dump): wind off, emitters disabled, rate 0.0 (host not following yet,
  travelLookDot -0.247, so the setup dump is an idle snapshot only).
- Console errors: 0. Studio back in Edit, Play stopped.

## Frames
- r15-wind-burst.jpg (burst, follow camera behind the runner: streaks fan out on both the left and
  the right side of the body, head/chest/waist height; none run straight behind the back center)
- r15-wind-burst-tail.jpg (same burst a few frames later, streaks fading at the sides)
- r15-windside-burst.jpg (burst, side camera: streaks sweep off the side of the runner, foreshortened
  toward the camera on the near side)
- r15-windside-burst-tail.jpg (side camera, fading)
- dumps r15-wind-wind-live.txt, r15-wind-wind-setup.txt, r15-windside-wind-live.txt,
  r15-windside-wind-setup.txt; probe r15-probe.txt, angles r15-angles.txt, console r15-console.txt,
  data r15-data.json, run log r15-run.log

## Contradictions / notes
- The owner's brief says "mostly along the sides of the body, not directly behind": 29 of 32 streaks
  (91%) now leave from the sides at 110..115 deg from travel with a 26 deg cone, 3 stay straight
  behind (Back points) and none run along the travel line.
- Streaks are emitted relative to the character's own travel frame (host LookVector follows flat
  velocity, travelLookDot 1.000 during the burst), so turning mid-burst keeps the fan on the sides.
- SprintWind.luau is a separate LocalScript in BetaClient (not in MoveR6Layer); no other movement
  file was touched. sync_move.py does not push SprintWind, so it was sent to Studio Edit with a
  one-off sync script (`same=true`, len 15968).
