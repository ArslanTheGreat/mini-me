# Pickaxe contact study: stock R6 levers against clip 8860 row 7 (pass 334, TEST ONLY)

Repo-side study only. No Studio Play ran in this chat, every number here is a geometry prediction
from the pass 333 model, and `docs/R6-ACCEPTANCE.md` rows 7 and 10 stay OPEN. No game code was
changed and no locked value was changed. The question is: on a stock R6 rig, what could bring the
contact pick head to the clip 8860 row 7 target (`+0.64` studs above the planted sole, `+2.87`
studs ahead of the hip line, at the seam), testing each lever alone and in combination.

**Plain answer: stock R6 cannot reach row 7 with the locked values.** The rigid locked
arm+pick holds the head 2.247 studs from the shoulder pivot (2.592 at the farthest possible grip
slide). The row 7 target is 2.87 studs ahead of the hip line in the torso frame, and the shoulder
pivot sits on the hip line, so the target is at least **2.87 studs from the shoulder in the torso
frame**. That is farther than the rigid reach sphere, whatever the root pitch, root yaw, body lean
or crouch does. The closest locked-value pose is the shipped pass 332 pose itself (predicted
`5.14` above sole, `-0.04` ahead of hip in torso frame, `6.39` from the seam). Reaching row 7
needs locked-value changes (grip lean, shoulder pitch, shoulder roll) plus a deep body lean or
crouch, and even then the head cannot reach the recorded seam hit point (minimum about 3.03 studs
away under the old standoff).

## The model (same as pass 333)

Pass 333 started from the one real Play contact read on synced `6011ff69` and applied the pass
332 pose change as a rotation about the stock R6 shoulder pivot. This study uses the same model
and adds the grip decomposition needed to test the pick-in-grip and grip-lean levers.

- **Frame.** Torso-local `(right, up, back)`; ahead is `-z`. Root yaw is applied after the torso
  pose as `Rx(rootPitch) * Ry(yaw)`, the same multiply as `PickaxeSwing` (`CFrame.Angles(pitch, yaw, 0)`).
- **Old Play contact read (`6011ff69`).** Pick head relative torso: ahead `1.7800`, up `1.8054`,
  right `1.4189`. Handle centre relative torso: ahead `0.9609`, up `0.3783`, right `1.5414`.
  Old shoulder C0 pose pitch `-75` (`-30` shoulder plus `-45` elbow), roll `0`; root pitch `+8`,
  yaw `0`. Old height `4.98` above sole; seam distance `5.40`.
- **Shoulder pivot.** `(1.0, 0.5, 0.0)` in torso space (stock R6 `Right Shoulder` C0 position).
- **Locked grip.** `0` out / `45` forward, `HGGrip` C1 `+1.265` along the 3.30-stud handle
  (fist `0.385` from the butt), head end at `-1.65` from handle centre, so fist-to-head
  `2.915` studs. Handle-to-head measured in the old read is `1.65` studs; the old pick direction
  is `(-0.074, 0.703, 0.707)` in the base arm frame after rotating back by the old pitch `-75`.
- **Base geometry recovered from that read.** Head relative to shoulder pivot in the unrotated
  base pose is `(0.419, 2.057, 0.800)`, length `2.247`. Fist relative to pivot is
  `(0.635, 0.007, -1.261)`. The recovered base head `(right 1.419, up 2.557, ahead -0.800)` matches
  the Play start sample `(1.4182, 2.5551, -0.8059)` to `0.006` studs, which checks the decomposition.
- **Shoulder pose.** `V = Rx(pitch) * Rz(roll)` about the pivot; head torso-local =
  `pivot + V * (fist0 + L * u)`, with `L = 2.915 + slide` and `u` the pick direction. For the
  unchanged grip this is identical to pass 333: `pivot + V * r0` with `r0 = (0.419, 2.057, 0.800)`.
- **Root and height.** Head in the HumanoidRootPart frame = `Rx(rootPitch) * Ry(yaw) * torso`.
  Torso-origin height above sole is `2.9444` studs (`4.98 - Rx(8)*old_head.y`), calibrated to the
  old Play read, so height above sole = `2.9444 - crouch + hrp.y`.
- **Seam.** Same standoff as pass 333: root `5.62` horizontal from the seam hit point, facing dot
  `0.93`, seam `0.04` above root: seam `= (-2.066, 0.04, -5.227)` in the HRP frame. The model
  reads the old contact as `5.47`; the same `+0.07` correction as pass 333 is applied, so the old
  contact reads `5.40`.
- **Validation against pass 333.** Baseline (pitch `-30`, roll `-40`, root pitch `+8`, yaw `+30`,
  grip `0/45`): height `5.14`, ahead of hip in torso frame `-0.04`, ahead along root facing `+0.99`,
  right of torso centre `+2.64`, seam `6.39`. That is exactly the pass 333 prediction.
- **Head-up check.** The model also tracks head height minus fist height. Baseline is `+2.45`
  studs (head above fist). The old Play proof measured head above hand in all five samples
  (`2.82` at contact); any candidate pose with this number negative has the head below the hand
  and fails the "shaft in fist, head up" look. The model's arm-centre proxy reads `2.38` against
  the proof `2.82`, so treat the sign and the near-zero cases as approximate (`±0.3` studs).
- **Uncertainty.** Same as pass 333: about `+/-0.3` studs from the live arm base and root height.
  This is a prediction, not proof. The laptop Play read decides.

### Two meanings of "ahead of hip"

Pass 333 reported "ahead of hip line (torso frame)" and, separately, "ahead along character
facing". At yaw `+30` they differ: the pass 332 pose reads `-0.04` in the torso frame and `+0.99`
along root facing. The clip table says forward is "studs ahead of the hip line"; the reference rig
twists the chest `+30` while the hips stay facing forward, but stock R6 puts the twist on the
single `RootJoint`, which turns the hips too. This study gives **both** numbers everywhere:
`aheadT` = torso-frame ahead (`-torso.z`), `aheadF` = root-facing ahead (`-hrp.z`). The row 7
target `+2.87` is tested against both. Even on the easier `aheadF` reading the locked pose fails
(see the reach proof below).

### The seam itself

Under the old Play standoff, the seam hit point sits `5.62` studs horizontally from the root and
`3.04` studs above the planted sole (`0.04` above the root, root/torso origin `2.944` above sole).
The row 7 target is `0.64` above the sole and `2.87` ahead of the hip. A point at the row 7
target is therefore at least **`3.03` studs** from the recorded seam hit point (best lateral
placement, torso right `0.80`; `3.14` at lateral `0`, `3.54` at lateral `2.64`), even with a
perfect pose. So "at the seam" cannot mean touching the recorded hit point on the wall under this
standoff: the seam hit point is about `2.40` studs higher than the row 7 head target and `2.75`
studs farther forward horizontally. Touching the seam hit point needs a closer standoff or a
lower seam hit point (a stance or build change, not a pose lever). The seam-distance column below
is kept because it shows whether a pose moves toward or away from the seam direction.

## Which levers the locked values allow

Locked values (must not change): grip `0` out / `45` forward, timing 20 frames at 30 fps with
contact frame 7, one hit per click, shoulder pitch `+60 / -30 / -30`, contact roll `-40`, root
twist `+30`.

| lever | status against the locked values | owner decision? |
| --- | --- | --- |
| Root pitch | Not in the locked list. Today `PickaxeClip.sampleR6Keys` clamps `Waist = 30` to `ROOT_CAP_DEG = 8`, so contact root pitch is `+8`. Changing it means changing `ROOT_CAP_DEG` (or the mapping); no listed locked number changes. | Code change to a documented cap. A large lean is a visible body pose, so owner sign-off is needed for the cap and look. Alone it cannot reach target. |
| Body / hip lean | Stock R6 has no waist joint. Any torso lean is `RootJoint` pitch, the same lever as root pitch. | Same as root pitch. A new waist joint is rig/Studio work, outside this study. |
| Crouch at contact | Not in the locked list. Clip row 7 drops the hips only `0.10` studs below idle (`1.83` vs `1.94`), but the swing writes no root height. The existing crouch stance drops the root `1.5` studs (`rootY 1.55` vs `3.05`), and `StancePoseRunner` runs at `Character + 11` after `PickaxeSwing` (`Character + 10`), so a swing crouch would fight the stance system and FootIK. | Owner decision and new code. Even the full existing `1.5`-stud crouch leaves the head `3.64` above sole, not `0.64`. |
| Root yaw | Locked at `+30`. | Owner decision to change. Alone it still cannot reach target. |
| Shoulder pitch offsets | Locked: `+60` chamber, `-30` contact, `-30` follow. `PITCH_CAP_DEG = 95` also limits the shoulder below `-95`. | Owner decision. Even the `-95` cap only reaches height `4.47`, `aheadT +1.37`. |
| Shoulder roll offsets | Locked at `-40` contact. | Owner decision. Roll mostly changes lateral position and height, not enough alone. |
| Pick position in grip (slide C1) | The locked list names the `0` out / `45` forward lean, not C1. But the accepted grip proof records `Right Arm -> Handle`, fist-to-handle `1.398` studs constant and head above hand; sliding the fist along the shaft changes those readings. | Owner decision, because it changes the accepted grip. Moving the fist to the butt is only `+0.385` studs more reach. |
| Grip lean out / forward | Locked at `0` out / `45` forward. | Owner decision. A large lean change was the only lever that got close in torso-frame push; it breaks the accepted grip and can put the head below the hand. |
| Elbow `-45`, wrist `+10` | No elbow or wrist joint on stock R6; they stay in the sample and proof attributes only. | Needs a rig change (Studio work) or a different rig; not a stock R6 pose lever. |

**Summary of what the locked values allow:** the only levers not literally in the locked list are
root pitch, a crouch at contact and the pick slide along the shaft (plus grip lean only if the
owner reopens the grip). All of them need a code or stance change and none of them reaches target.

## Reach proof for the locked values

With the shoulder pitch, roll and grip locked, rotating the shoulder about the pivot keeps the
head on a sphere of radius `|r0| = |(0.419, 2.057, 0.800)| = 2.247` studs. Root pitch and root
yaw rotate the whole torso, and a crouch translates it vertically; neither changes the head's
distance from the shoulder pivot. The torso-frame target plane is `2.87` studs ahead of the hip
line (torso `z = -2.87`), and the shoulder pivot sits on `z = 0`, so every point on that target
plane is at least `2.87` studs horizontally from the shoulder. `2.87 > 2.247`, so the torso-frame
target is outside the reach sphere for **any** root pitch, root yaw, lean or crouch. Even sliding
the fist to the butt end of the handle (`+0.385`) only raises the radius to `2.592` studs, still
short of `2.87`.

On the easier `aheadF` reading, locked yaw `+30` puts the shoulder `0.50` studs ahead of the hip
line, so the target plane is `2.37` studs from the shoulder horizontally. With the locked grip
(`2.247`) the target is still outside the sphere; with the maximum butt slide (`2.592`) it is
inside only at the one height where the target and shoulder share `y`, which needs a crouch of
about `2.8` studs or more (below the existing `1.5` maximum) and a torso that ignores the torso
frame. With the existing `1.5` maximum crouch the separation is at least `2.70` studs, still
greater than `2.592`.

That is the geometric reason pass 332 predicted the contact head goes up and right: on stock R6
the clip's elbow `-45` and wrist `+10` cannot fold the pick down; the rigid `0/45` grip at
shoulder pitch `-30` and roll `-40` points the head up and out to the right, near the shoulder
radius, while the reference rig reaches the low forward target with the folded arm.

## Levers one at a time (all other values at the locked / shipped setting)

Baseline pass 332 pose: shoulder pitch `-30`, roll `-40`, root pitch `+8`, yaw `+30`, grip
`0/45`, no slide, no crouch.

| reading at contact frame 7 | h above sole | aheadT | aheadF | rightT | seam |
| --- | --- | --- | --- | --- | --- |
| old Play `6011ff69` (real read) | 4.98 | +1.78 | +1.78 (yaw 0) | +1.42 | 5.40 |
| predicted pass 332 baseline | **5.14** | **-0.04** | **+0.99** | **+2.64** | **6.39** |
| clip 8860 row 7 target | **+0.64** | **+2.87** | **+2.87** | not given | seam direction |

### Root pitch (current code cap `+8`; locked list does not name it)

| root pitch | h | aheadT | aheadF | rightT | seam |
| --- | --- | --- | --- | --- | --- |
| +30 | 5.35 | -0.04 | +0.10 | 2.64 | 7.07 |
| +8 (shipped) | 5.14 | -0.04 | +0.99 | 2.64 | 6.39 |
| 0 | 4.98 | -0.04 | +1.29 | 2.64 | 6.14 |
| -30 | 4.06 | -0.04 | +2.13 | 2.64 | 5.40 |
| -45 | 3.47 | -0.04 | +2.35 | 2.64 | 5.19 |
| -60 | 2.85 | -0.04 | +2.40 | 2.64 | 5.14 |
| -90 | 1.66 | -0.04 | +2.03 | 2.64 | 5.51 |

Root pitch never changes `aheadT` (`-0.04`): the torso rotates with the root, so a torso-frame
point keeps its torso coordinates. Forward root tilt (negative pitch in this model) lowers the
head and improves `aheadF` and seam distance up to about `-60`, then pushes it down and back. It
cannot reach height `0.64` without an extreme near-horizontal torso (`-90` is still `1.66`) and
never reaches `aheadT 2.87`.

### Root yaw (LOCKED at `+30`)

| yaw | h | aheadT | aheadF | rightF | seam |
| --- | --- | --- | --- | --- | --- |
| 0 | 4.95 | -0.04 | -0.32 | 2.64 | 7.47 |
| +10 | 5.01 | -0.04 | +0.13 | 2.61 | 7.14 |
| +20 | 5.08 | -0.04 | +0.58 | 2.50 | 6.77 |
| **+30 (locked)** | **5.14** | **-0.04** | **+0.99** | **2.31** | **6.39** |
| +45 | 5.21 | -0.04 | +1.54 | 1.90 | 5.78 |
| +60 | 5.27 | -0.04 | +1.96 | 1.36 | 5.18 |
| +90 | 5.32 | -0.04 | +2.33 | 0.04 | 4.20 |

Yaw swings the head around horizontally and helps seam distance at large values, but height
stays `4.95` to `5.32` and `aheadT` stays `-0.04`. Changing `+30` needs an owner decision and still
does not reach the target.

### Shoulder pitch offset (LOCKED at `-30`; cap `-95`)

| shoulder pitch | h | aheadT | aheadF | rightT | seam |
| --- | --- | --- | --- | --- | --- |
| 0 | 4.82 | -0.80 | +0.37 | 2.64 | 6.97 |
| -15 | 5.03 | -0.43 | +0.66 | 2.64 | 6.71 |
| **-30 (locked)** | **5.14** | **-0.04** | **+0.99** | **2.64** | **6.39** |
| -45 | 5.14 | +0.36 | +1.34 | 2.64 | 6.03 |
| -60 | 5.04 | +0.73 | +1.68 | 2.64 | 5.65 |
| -75 | 4.85 | +1.06 | +1.99 | 2.64 | 5.28 |
| -90 | 4.57 | +1.31 | +2.25 | 2.64 | 4.94 |
| -95 (cap) | 4.47 | +1.37 | +2.32 | 2.64 | 4.84 |

More negative pitch lowers the head and pushes it forward, but at the `-95` cap height is still
`4.47` (`3.83` too high) and `aheadT` is `+1.37` (`1.50` short). Changing the locked `-30` and
raising the cap both need owner decisions, and pitch alone still misses.

### Shoulder roll offset (LOCKED at `-40`)

| shoulder roll | h | aheadT | aheadF | rightT | seam |
| --- | --- | --- | --- | --- | --- |
| -90 | 3.58 | -0.90 | +0.66 | 3.06 | 6.85 |
| -60 | 4.57 | -0.36 | +0.97 | 2.99 | 6.57 |
| **-40 (locked)** | **5.14** | **-0.04** | **+0.99** | **2.64** | **6.39** |
| -20 | 5.54 | +0.20 | +0.87 | 2.10 | 6.24 |
| 0 | 5.74 | +0.34 | +0.62 | 1.42 | 6.14 |
| +20 | 5.71 | +0.35 | +0.26 | 0.69 | 6.11 |
| +40 | 5.45 | +0.23 | -0.15 | 0.00 | 6.16 |

Roll mostly trades lateral reach for height. Positive roll brings the head back toward the body
centre (and nearer the seam side) and gives the best `aheadT +0.35`, but height rises to `5.71`
and seam barely moves. Locked `-40` needs an owner decision, and roll alone misses.

### Body / hip lean and crouch at contact

- **Lean:** stock R6 has no waist joint. A torso lean is root pitch, already covered above; no
  separate lever exists without a rig change.
- **Crouch:** a vertical drop of the root/hip by `c` lowers height one-for-one and leaves
  `aheadT`, `aheadF` and lateral position unchanged. `c = 1.5` (the full existing crouch stance)
  gives height `3.64` (`3.00` too high), `aheadT -0.04`, `aheadF +0.99`, seam `6.39`. Hitting
  `0.64` by crouch alone needs `4.50` studs, which puts the torso origin below the sole. Crouch
  is not in the locked list, but it needs new code and fights the stance system and FootIK;
  owner decision. It does not fix `aheadT`.

### Pick position in the grip (slide C1 along the shaft)

Current fist is `1.265` from the handle centre (`0.385` from the butt), fist-to-head `2.915`.

| grip slide (studs toward butt +) | fist-to-head L | h | aheadT | aheadF | rightT | seam |
| --- | --- | --- | --- | --- | --- | --- |
| -1.265 (fist at handle centre) | 1.650 | 4.07 | +0.36 | +1.24 | 2.14 | 5.50 |
| -0.400 | 2.515 | 4.80 | +0.09 | +1.07 | 2.49 | 6.09 |
| **0 (shipped C1 = 1.265)** | **2.915** | **5.14** | **-0.04** | **+0.99** | **2.64** | **6.39** |
| +0.200 | 3.115 | 5.30 | -0.10 | +0.95 | 2.72 | 6.54 |
| +0.385 (fist at butt) | 3.300 | 5.46 | -0.16 | +0.92 | 2.80 | 6.68 |

The whole legal slide is only `0.385` studs toward the butt; even the full slide moves height only
`+0.32`, `aheadT` `-0.12`, and seam `+0.29` (worse). Sliding toward the handle centre shortens the
reach and gives `aheadT +0.36` at height `4.07`, still far from target. It also breaks the
accepted grip reading (`fist-to-handle 1.398`), so it needs an owner decision.

### Grip lean (LOCKED at `0` out / `45` forward) - included for completeness

Rotating the pick direction about the grip by `lean delta` from the locked `45` forward (`-` moves
the head forward/down, `+` more back in the recovered base frame):

| lean delta | h | aheadT | aheadF | rightT | seam |
| --- | --- | --- | --- | --- | --- |
| +30 | 4.45 | -1.19 | -0.34 | 1.80 | 7.07 |
| **0 (locked 45 forward)** | **5.14** | **-0.04** | **+0.99** | **2.64** | **6.39** |
| -30 | 5.19 | +1.38 | +2.47 | 3.13 | 5.33 |
| -45 | 4.97 | +2.07 | +3.13 | 3.19 | 4.70 |
| -60 | 4.61 | +2.68 | +3.69 | 3.13 | 4.03 |
| -90 | 3.54 | +3.52 | +4.34 | 2.65 | 2.73 |
| -120 | 2.27 | +3.68 | +4.23 | 1.81 | 2.10 |
| -150 | 1.14 | +3.11 | +3.40 | 0.85 | 2.81 |

Grip lean is the only lever that moves `aheadT` by more than a stud, because it changes the
direction the 2.915-stud pick points, not just the arm sphere. At `-45` to `-60` it passes the
row 7 forward target, but height is still `4.6` to `5.0`, and the head moves to torso right `3.1`.
It is locked, needs an owner decision, and alone still misses height.

### Grip out lean (LOCKED at `0`) - note only

Out lean rotates the head sideways: `-30` gives rightT `+1.63`, height `5.38`, `aheadT +0.13`;
`-60` gives rightT `+0.59`, height `5.12`, `aheadT +0.03`, seam `6.11`; `+60` gives rightT
`+3.55`, height `3.50`, seam `7.06`. It can move the head left toward the seam side, but it is
locked and alone it still misses height and `aheadT`.

## Levers in combination

Objective for the searches below: match `height 0.64` and `aheadT 2.87`; seam distance and
head-above-fist are reported as checks. `aheadF` is also reported because of the two readings of
hip line.

### 1. Locked values untouched; only root pitch, crouch and grip slide allowed

No solution reaches target. Best to height `0.64` in the torso-frame objective:
root pitch `-90`, crouch `1.0`, slide `0` -> height `0.66`, `aheadT -0.04` (still `2.91` short),
`aheadF +2.03`, rightT `+2.64`, seam `5.51`. Best on the facing-frame reading would need root
pitch `-80`, crouch `1.5`, slide `+0.385`: height `0.62`, `aheadT -0.16`, `aheadF +2.55` (`0.32`
short), rightT `+2.80`, seam `5.30`. That is a torso bent almost horizontal plus a full crouch
and the butt-end grip; it is no longer a short low forward chop and it still misses `aheadF`.

### 2. Shoulder offsets within `±15°` of clip intent, plus root pitch, crouch, slide

Best found (pitch offset `-15`, roll offset `+15`, root pitch `-20`, crouch `1.5`, slide `0`):
height `3.00` (`2.36` too high), `aheadT +0.63` (`2.24` short), `aheadF +2.34`, rightT `+2.25`,
seam `4.86`. At `±30°`: height `2.80`, `aheadT +1.29`, `aheadF +2.62`, seam `4.08`, still
almost `2` studs too high and `1.58` short in the torso frame. Small offsets within the clip intent
do not reach target, and offsets are changes to locked values.

### 3. One locked value reopened at a time (plus root pitch, crouch `<=1.5`, slide `<=0.385`)

| reopened lever | best pose found | h | aheadT | aheadF | seam | head above fist |
| --- | --- | --- | --- | --- | --- | --- |
| Shoulder pitch to `-95` (cap), roll `-40`, yaw `+30`, grip `0/45`, root pitch `-75`, crouch `0`, slide `+0.385` | 0.61 | +1.62 | +2.11 | 5.30 | -1.86 |
| Shoulder pitch to `-95`, roll `-40`, yaw `+30`, grip `0/45`, root pitch `-45`, crouch `1.5`, slide `+0.385` | 0.48 | +1.62 | +2.99 | 4.35 | -0.24 |
| Roll to `+20`, pitch `-30`, yaw `+30`, grip `0/45`, root pitch `-90`, crouch `1.5`, slide `0` | 0.80 | +0.35 | +2.70 | 3.54 | +1.20 |
| Yaw `+30` unchanged is the best yaw result; other yaw values give no better | 0.66 | -0.04 | +2.03 | 5.51 | +0.23 |
| Grip lean `lean delta -60` (forward lean `45 -> -15`), pitch `-30`, roll `-40`, yaw `+30`, root pitch `-30`, crouch `1.5`, slide `+0.385` | 0.51 | +2.92 | +4.31 | 3.68 | +0.24 |
| Grip lean `lean delta -160`, pitch `-30`, roll `-40`, yaw `+30`, root pitch `+15`, crouch `0.5`, slide `+0.2` | 0.62 | +2.91 | +3.34 | 2.77 | -1.75 |

Only the grip-lean change approaches the row 7 height and forward target, and it needs the grip
lean moved `60°` or more, plus a deep crouch and root pitch past the cap. At `-60` the head is only
`0.24` above the fist and `aheadF +4.31` overshoots the seam direction; at `-160` the head is
below the fist (`-1.75`), which breaks the head-up grip. Neither is a clean fix.

### 4. All pose levers free, head above fist required

An exact row 7 position is reachable on stock R6 only by changing locked pose values and body
pose:

| lever | value in closest exact pose | against locked / current |
| --- | --- | --- |
| shoulder pitch | `-45` (offset `-15` at contact) | breaks locked `-30` |
| shoulder roll | `-10` (offset `+30` at contact) | breaks locked `-40` |
| root yaw | `+30` | **kept locked** |
| grip forward lean | `0` (delta `-45` from locked `45`) | breaks locked `45` forward |
| root pitch | `-45` | changes cap `8 -> 45` forward lean |
| crouch | `1.0` studs | new root-height drop |
| grip slide | `0` | kept |
| result | h `0.64`, aheadT `+2.86`, aheadF `+3.56`, rightT `+1.92`, seam `3.07`, head above fist `+0.10` | matches row 7 height and torso ahead; seam still at the `3.03` minimum; head barely above hand |

That pose is not a small tweak: it breaks three locked values, bends the body `45°` forward,
drops the root a stud, and leaves the pick head almost level with the fist. It also still ends
`3.07` studs from the seam hit point because of the seam geometry above.

## Closest achievable pose and the trade-off

1. **With the locked values kept, the shipped pass 332 pose is the closest legal pose.**
   Predicted: height `5.14` above sole, `aheadT -0.04` (`+0.99` along root facing), rightT `+2.64`,
   `+2.31` right along facing, seam `6.39`. It is `4.50` studs too high and `2.91` short in the
   torso frame (`1.88` short along root facing). It cannot be improved with root pitch, root yaw,
   body lean, crouch or grip slide while keeping the locked shoulder pitch, roll, yaw and grip:
   the reach sphere is too small (reach proof above), and the locked roll `-40` also puts the head
   on the right side, away from the seam on the left-forward side.
2. **If the owner allows the non-locked body levers (root pitch beyond the 8° cap, a full crouch,
   a butt-end grip slide):** best match to height is root pitch `-80`, crouch `1.5`, slide
   `+0.385` -> height `0.62`, `aheadT -0.16`, `aheadF +2.55`, rightT `+2.80`, seam `5.30`, head
   above fist `+0.75`. **Trade-off:** the torso bends about `80°` forward (cap `8 -> 80`), the root
   drops the full `1.5`-stud crouch, and the fist slides to the butt end; the swing becomes a deep
   bow and crouch, fights `StancePoseRunner`/FootIK, and still misses the torso-frame target by
   `3.03` studs and the facing target by `0.32`. Not recommended as a swing pose.
3. **If the owner reopens the locked pose values:** the closest exact pose is the section 4 pose
   (pitch `-45`, roll `-10`, grip forward lean `0`, root pitch `-45`, crouch `1.0`, yaw `+30`
   kept): height `0.64`, aheadT `+2.86`, aheadF `+3.56`, seam `3.07`, head above fist `+0.10`.
   **Trade-off:** three locked values change, the body bows `45°` and crouches a stud, the head is
   almost level with the fist, and the seam hit point is still `3.07` studs away.

## What would change the answer (owner decisions, not done here)

- **A lower, folded arm needs a joint stock R6 does not have.** The clip row 7 uses elbow `-45`,
  wrist `+10` and chest-only torso twist `+30`. Stock R6 has no elbow, wrist or waist joint; the
  elbow and wrist are only sample/proof attributes. Reopening the rig (extra joints in Studio or
  a different rig) is the only way to fold the pick down and forward like the reference rig.
- **Changing the locked contact pose** (shoulder pitch, roll, grip forward lean) can bring the
  head near row 7 only with a large grip lean (`45 -> -15` or further), a deep crouch and a body
  lean well past the `8°` cap; the trade-off above applies.
- **If "at the seam" means touching the seam hit point**, the old Play standoff (`5.62`
  horizontal, seam hit `3.04` above sole) is itself incompatible with a head `0.64` above sole
  and `2.87` ahead of the hip. That needs a stance/standoff or seam-height decision, which is
  outside pose levers.
- **The laptop Play read is still needed** to replace these predictions with measured numbers.
  Rows 7 and 10 of `docs/R6-ACCEPTANCE.md` stay OPEN. This study changed no game code and no
  locked value; `docs/PICKAXE-SWING-BLOCKER.md` and the pass 332/333 code stand as they were.

## Checks

- Reproduced the pass 333 prediction with the pass 333 model: `5.14` above sole, `-0.04` ahead of
  hip (torso frame), `+0.99` along root facing, `+2.64` right (torso), `6.39` from seam.
- Reproduced the old Play read: `4.98` above sole, `1.78` ahead, `1.42` right, `5.40` seam
  (model `5.47` before the `+0.07` correction).
- Checked the recovered unrotated head against the Play start sample to `0.006` studs.
- Swept each lever alone and in combinations as listed above; no game source file was edited.
- Full suite on rebased origin/main: 2108 tests, 2 failures (`HG_Beta_PlaceInfo` name drift
  in the built tree from `ServerGuard.luau`, and the known `BOARD-BOOFY.md` silence
  failure), 238 skipped in this workspace. No failure is from this study or from a game
  source file edited here; the count mirror was already synced to 2108 on origin/main.
  Earlier, before those upstream commits, the same suite ran 2070 tests with only the
  BOARD-BOOFY.md silence failure (1 failure, 236 skipped).
