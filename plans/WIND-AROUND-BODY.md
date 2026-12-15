# WIND-AROUND-BODY - burst wind around the whole body

Master played v666: "the srpitn is still comein flike from or througth the back of the arms". The burst must read as air passing the whole body, not from two points behind the arms.

## 1. Why it reads that way

- Current `SprintWind`: two emitters at the arm offsets, `X = +2.2` and `-2.2`, `Y = +0.6` (`plans/SPRINT-WIND.md:20`), 16 streaks each. They start 5 studs ahead along movement with one 0.4-stud spread (`:20`) and fire backward at 42-58 studs/s, opposite travel (`:21`).
- Both lanes share the same height, the same direction and the same spread, and there are no front, side or back emitters. The eye reads one source behind the arms, not a field around the body.

## 2. The fix as numbers

- Use a ring of emit points around the body at three heights from the root: head (`Y = +2.6`), chest (`Y = +1.7`) and waist (`Y = +0.8`).
- Each ring has points at front, front-side, sides, back-side and back: 8 points at the head, 12 at the chest and 12 at the waist. Each point fires 1 streak: 8 + 12 + 12 = **32** total, same cost as v666.
- Ring radius: head 1.3, chest 1.7, waist 1.9 studs. Spread 0.7 studs around each point, so the streaks fill a shell, not a line.
- Keep the streak look: size `0.12 -> 0.18 -> 0.04`, transparency `0 -> 0.7 -> 1`, `Rate = 0`, `Orientation = VelocityParallel`, `Squash = -8`, colour `#EEF8FF`, `LightEmission = 0.25`, `LightInfluence = 0`.
- From the chase camera behind the player: streaks start at the head, chest and waist, on both sides and over the back, then pass backward past the shoulders and hips. No side of the body is empty.
- From the side: streaks start at the front, top, sides and back and run backward as parallel lines past the whole silhouette. No radial cone and no single source.

## 3. The feel

- All points fire backward along flat `-MoveDirection`, parallel to each other. No point fires outward from the body. The streaks move past the player; they do not move away from a point.
- Speed stays 42-58 studs/s backward. At walk speed 26 the closing speed is 68-84 studs/s; at the burst 29 it is 71-87 studs/s.
- Lifetime stays 0.42-0.58 s at speed 26 and at the burst. The last particle dies at 0.58 s, so the burst is gone under 0.6 s. Steady sprint emits nothing.

## 4. Keep

- The whoosh (`rbxasset://sounds/swordslash.wav`, volume 0.25, playback 0.7), the +4° field-of-view push that eases back, walk 18, sprint 26, the burst time 29 for 0.53 s, and the locked turn.
- No camera roll read or write. No camera write except the existing FOV push.
- No HUD change. No edit to Boofy's files: `HudLayout`, `Shop`, `Outfitters`, `HudNotices`, `FieldBag`, `FootDust`, `Boot`.
- No new part per burst: reuse the same 1 invisible anchored host part. No `Instance.new` on the press.

## 5. Proof

- One chase-camera frame during a burst (about 0.1 s after the press): streaks pass both shoulders, the chest, the waist and the back, with no empty side. Print the active particle count (32) and the emit heights (head, chest, waist).
- One side-camera frame at the same beat: parallel streaks pass from front to back over the whole body. Print the same 32 count and the body points that emit.
- Print `HG_WindBursts == 1` after one press and still 1 after a 2 s hold; print the +4° FOV push.
- At 0.6 s after the press: 0 live particles, steady sprint, no wind.
