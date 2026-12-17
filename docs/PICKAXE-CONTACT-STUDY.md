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
crouch, and even then the head cannot reach the recorded seam hit point (minimum about 3.10 studs raw
(3.03 after the `-0.07` correction) away under the old standoff).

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
`3.09` studs above the planted sole in the proof read (`2.984` in the calibrated model above,
`0.04` above the root, root/torso origin `2.9444` above sole).
The row 7 target is `0.64` above the sole and `2.87` ahead of the hip. A point at the row 7
target is therefore at least **`3.10` studs raw** (`3.03` after the `-0.07` correction) from the
recorded seam hit point (best lateral placement, torso right `0.80`: raw `3.10`, `3.21`, `3.61`;
corrected `3.03`, `3.14`, `3.54` at lateral `0.80`, `0`, `2.64`), even with a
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

On the easier `aheadF` reading, locked yaw `+30` puts the shoulder `0.426` studs ahead of the hip
line and `0.565` studs up, so the target plane is `2.444` studs from the shoulder horizontally.
With the locked grip (`2.247`) the target is still outside the sphere; with the maximum butt
slide (`2.592`) it is inside only at the one height where the target and shoulder share `y`,
which needs a crouch of about `2.01` studs (below the existing `1.5` maximum) and a torso that
ignores the torso frame. With the existing `1.5` maximum crouch the separation is at least `2.80`
studs, still greater than `2.592`.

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
| result | h `0.64`, aheadT `+2.86`, aheadF `+3.56`, rightT `+1.92`, seam `3.07`, head above fist `+0.10` | matches row 7 height and torso ahead; seam still at the `3.10` raw (`3.03` corrected) minimum; head barely above hand |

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
  horizontal, seam hit `3.09` raw (`2.984` model) above sole) is itself incompatible with a head `0.64` above sole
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

## Pass 334 audit (pickaxe audit pass 4): code check and owner option costs (TEST ONLY)

Repo-side audit of this study (`c26b2204`) against `PickaxeClip.luau`, `PickaxeSwing.luau`,
`Pickaxe.luau`, `PhysicalMining.luau`, `Seams.luau` and `StarterCharacter.rbxmx`. No Studio
Play ran in this chat, no game code changed and no locked value changed. `docs/R6-ACCEPTANCE.md`
rows 7 and 10 stay OPEN. The study already carries `pass 334` in its title; this audit uses the
same pass number the owner asked for.

### 1. Study model against the pickaxe code

| check | code / source | audit result |
| --- | --- | --- |
| Shoulder pivot and hip line | `StarterCharacter.rbxmx`: `Right Shoulder` C0 position `(1, 0.5, 0)`, `RootJoint` C0 position `(0, 0, 0)` | matches the study pivot and the torso/hip line `z = 0` |
| Shoulder pose | `PickaxeSwing`: `state.visiblePose = CFrame.Angles(rad(pose.pitch), 0, rad(pose.roll))`, applied about `shoulderBaseC0.Position` | `Rx(pitch) * Rz(roll)` about the pivot, same as the study `V` |
| Root pose | `PickaxeSwing`: `state.rootPose = CFrame.Angles(rad(pose.rootPitch), rad(pose.twist or 0), 0)` about `rootBaseC0.Position` | `Rx(rootPitch) * Ry(yaw)`, same as the study |
| Contact keys | `PickaxeClip.KEYS` and `STRIKES` stage 1 frame 7: `RightShoulder -30`, roll `-40`, elbow `-45`, `Waist 30`; `WRIST_DEG[7] = 10`; `sampleR6Keys` clamps pitch +/-95, clamps `Waist` to `ROOT_CAP_DEG = 8` for `rootPitch`, keeps `twist = 30`, and carries elbow and wrist without a joint | matches the study baseline; locked values are unchanged |
| Locked grip | `Pickaxe.luau`: `GRIP_LEAN_OUT_DEG = 0`, `GRIP_LEAN_FORWARD_DEG = 45`; `GRIP_FROM_CENTRE = 0.3833`; 3.30-stud handle gives `C1 = 1.265`, head at `-1.65`, fist-to-head `2.915`; max slide toward the butt `+0.385` | matches the study `2.915` and `+0.385` |
| Reach sphere | recovered `r0 = (0.419, 2.057, 0.800)`, `|r0| = 2.247`; at slide `+0.385` radius `2.592` | reach proof holds: torso target plane `z = -2.87` is at least `2.87` from pivot `z = 0`, greater than `2.247` and `2.592`; root pitch, root yaw, lean and crouch only rotate or translate the sphere |
| Old Play seam read | `6011ff69`: root `(4006.58, 5.05, 804.09)`, seam hit `(4006.67, 5.09, 809.71)`: horizontal `5.62`, seam `0.04` above root, facing dot `0.93` | matches the study; model old contact gap `5.471` vs Play `5.40`, so the study `+0.07` correction is valid for that one reading |
| Row 7 to seam hit point | seam torso `(right 0.802, up -0.688, ahead 5.520)`; target torso `(lateral, 0.64 - 2.9444 = -2.3044, ahead 2.87)` | raw `3.104` at lateral `0.802`, `3.206` at lateral `0`, `3.608` at lateral `2.64`; minus the study `-0.07` correction gives `3.034 / 3.136 / 3.538`, their `3.03 / 3.14 / 3.54`. Raw minimum is `3.10`, not `3.03`; conclusion unchanged: at least 3 studs |
| Seam hit height | proof seam y `5.09` minus sole y `2.00` = `3.09` above sole; calibrated model torso origin `2.9444` plus `0.04` = `2.984` above sole | the study line "`3.04` above the sole" matches neither (`0.11` below raw proof, `0.06` above model). The gap from seam hit at root `+0.04` to row 7 target `0.64` above sole with root `2.9444` above sole is `2.344` studs. Conclusion unchanged |
| Easier `aheadF` reach | study says locked yaw `+30` puts the shoulder `0.50` ahead of the hip; exact pivot after `Rx(8) Ry(30)` is `aheadF 0.426`, up `0.565` | gap to the `aheadF 2.87` plane is `2.444`, not `2.37`; max slide `2.592` leaves `0.863` vertical room, so it needs crouch about `2.01` (not `2.8`); at crouch `1.5` the minimum separation is `2.80` > `2.592`. Study `2.70 / 2.8` is slightly off; conclusion (no reach with the `1.5` crouch and max slide) holds |

Reproduced model: baseline `5.136` above sole, `-0.0397` aheadT, `+0.992` aheadF, `2.643` rightT,
`6.387` seam corrected (`6.457` raw), matching the study `5.14 / -0.04 / +0.99 / +2.64 / 6.39`.
The lever tables reproduced (root pitch, root yaw, shoulder pitch, shoulder roll, grip slide,
grip lean), including the exact pose in section 4. No real bug found in `PickaxeClip`,
`PickaxeSwing` or `Pickaxe`.

### 2. Hit range and "at the seam" in the hit code

- `PhysicalMining.luau` has `local REACH = 13`, and `Pickaxe.build` stamps the tool with
  `Reach = 13`. `nearestSeam` takes `eye = root.Position`, `pos = Seams.closestOnBox(box, size, eye)`
  (the nearest point on the seam's box), `delta = pos - eye`, `d = delta.Magnitude`, and accepts
  the seam when `d <= REACH` and `facing = delta.Unit:Dot(dir) > 0.1`. The returned hit point is
  that box point; `strike` then moves the chip/crack/dust point `0.4` studs out along `-aim`.
  The tier check (`pick >= seam Pick`) and cooldown also gate the blow.
- There is no minimum standoff and no seam-height constant in the hit path. The old `5.62`
  standoff is where the player stood in the `6011ff69` session, not a code value. A player can
  stand as close to the seam as collision allows, and a hit still lands out to `13` studs from
  the nearest seam surface point while the facing dot is above `0.1`. `MineLife.SWING_REACH = 11`
  is for creature combat only, not seams.
- The hit path never tests the pick head position. Like The Forge note in
  `docs/FORGE-PICKAXE-RESEARCH.md`, the damage gate is separate from the visual swing: the reach
  study affects the look against clip 8860 row 7, not whether hits land. At the old `5.62`
  standoff `d = 5.62 <= 13` and facing dot `0.93 > 0.1`, so the hit lands.

### 3. Standoff and seam hit height tuning option (no locked pose or grip change)

**Standoff only (no code change; the player stands closer).** At normal root height `2.9444`
above sole, the seam hit point on a vertical face sits at root height (about root `+0.04`). The
row 7 target is `0.64` above sole, which is `2.304` below the root, so the vertical gap is
`2.344` studs. With standoff `S` directly ahead and lateral aligned, the smallest row 7 target
to seam hit distance is `sqrt(2.344^2 + (S - 2.87)^2)`:

| standoff S ahead of root | min row 7 target to seam hit | hit still lands? |
| --- | --- | --- |
| `5.23` (old proof ahead with lateral `0.80`) | `3.10` raw (`3.03` corrected) | yes |
| `4.00` | `2.60` | yes |
| `2.87` | `2.344` | yes (`d = 2.87 <= 13`, facing dot ~`1`) |
| `2.00` | `2.50` | yes |
| `1.00` | `3.00` | yes |
| `5.62` directly ahead, lateral 0 | `3.66` | yes |

So standing closer is free in the hit logic and cuts the old gap from `3.10` to `2.34`, but it
cannot remove the `2.344`-stud vertical gap: the hit point stays near root height while the row 7
target is low near the sole.

**Seam hit height tuning (code change in `PhysicalMining` / `Seams`).** The hit point could be
returned lower (for example row 7 height `0.64` above sole, or the nearest point to the pick
head) instead of the nearest point to the root. If the seam box reaches that low, at standoff
`2.87` the row 7 point could coincide with the hit point (`0` studs). But this only moves the
marker, cracks and chips. It does not move the locked pose pick head (predicted `5.14` above
sole, `-0.04` aheadT / `+0.99` aheadF, `+2.31` right along facing). Placing the hit point at the
locked predicted head would need about `2.19` above the root and `2.51` horizontally off to the
right (`facing dot ~0.30 > 0.1`, still in range), and the pose would still miss clip row 7 by
`4.50` studs up and `1.88` aheadF / `2.91` aheadT. That is not a real fix: it only moves the
problem from "seam too far/high" to "the pick pose is still not row 7". A real fix still needs
owner option (a) or (b).

### 4. Owner option (a): relax locked pose values with deep lean/crouch

The exact row 7 paper pose from the study section 4, re-run here:

| item | current locked / code | exact row 7 pose | change |
| --- | --- | --- | --- |
| Shoulder pitch at frame 7 (stage 1) | `-30` | `-45` | `-15` deg (locked value changes) |
| Shoulder roll at frame 7 | `-40` | `-10` | `+30` deg (locked value changes) |
| Grip forward lean | `45` | `0` | `-45` deg (locked value changes; out lean stays `0`) |
| Root yaw / torso twist | `+30` | `+30` | kept locked |
| Root pitch | `+8` from `Waist 30` clamped by `ROOT_CAP_DEG = 8` | `-45` | `53` deg more forward; `45` deg past the cap; also needs a separate root pitch key or mapping because `rootPitch` and `twist` both read `Waist` today |
| Crouch / root drop | `0` | `1.0` stud | new root-height code; clip row 7 hip drop is only `0.10`, so `0.90` deeper |
| Grip slide | `0` (`C1 = 1.265`) | `0` | kept |
| Elbow / wrist / twist | carried only (`-45 / +10 / +30`) | same | stock R6 still has no elbow or wrist joint |
| Result | baseline `5.14 / -0.04 / +0.99 / 2.64 / 6.39` | `0.64` above sole, `+2.86` aheadT, `+3.56` aheadF, `+1.92` rightT, `3.07` seam, head above fist `+0.10` | matches row 7 height and torso ahead; `aheadF` overshoots by `0.69`; seam still `3.07`; head almost level with fist |

Code and test cost: stage 2 and 3 contact rolls `+55` and `-55` in `STRIKES` would need the
same `+30` shift if the pattern keeps its diagonal offsets; `test_pickaxe_pose_8860` pins the
exact rows and the no-overhead band (`pitch >= -30`), so `-45` fails it; `test_pickaxe_pass333_audit`,
`test_pickaxe_upright_grip`, `test_r6_only_rig`, `test_pickaxe_motor_chain` and `test_clip_spec`
pin the current values and would need owner-approved updates. `Pickaxe.grip` changes basis
(forward `45 -> 0`), so the accepted `bf3381e` upright grip proof and look change.

Trade-off: it breaks three locked values (shoulder pitch `-15` deg, shoulder roll `+30` deg, grip
forward lean `-45` deg), pushes root pitch `45` deg past the cap with a separate mapping, and
adds a `1.0`-stud crouch that fights `StancePoseRunner` (Character `+11` after `PickaxeSwing`
`+10`) and `FootIK`. The body bows `45` deg, the pick head is only `+0.10` above the fist
(within the `+/-0.3` uncertainty, so the "head up" look can fail), `aheadF` overshoots the facing
target by `0.69`, and the seam is still `3.07` from the old hit point (`2.34` at the best closer
standoff). It is a paper match to the row 7 numbers, not proof, and it changes the owner's locked
contact look.

Body-only alternative that keeps shoulder pitch, roll, yaw and grip locked (root pitch `-80`,
crouch `1.5`, slide `+0.385`): height `0.62`, aheadT `-0.16` (`3.03` short of torso target),
aheadF `+2.55` (`0.32` short), rightT `+2.80`, seam `5.30`, head above fist `+0.75`. Trade-off:
torso bent `80` deg, full existing `1.5` crouch, fist at the butt end (breaks the accepted
`fist-to-handle 1.398` proof), and still misses. Not recommended as a swing pose.

### 5. Owner option (b): reopen the rig with elbow/wrist joints

**Rig.** Stock R6 in `StarterCharacter.rbxmx` is 7 parts and 6 `Motor6D` (`RootJoint`, `Neck`,
`Left Shoulder`, `Right Shoulder`, `Left Hip`, `Right Hip`); `Right Arm` is one 1 x 2 x 1 block
and stock R6 has no elbow or wrist. Real elbow and wrist joints need new arm parts (split the
right arm into upper/lower parts, or add forearm/hand segments) and at least 2 new `Motor6D`:
parts `7 -> 8-9+`, joints `6 -> 8+`. That is Studio/build work on `StarterCharacter.rbxmx` and a
new rig, not stock R6. Pass 158 and 159 also showed that extra motors beside the stock joints
were overwritten by the Animator in a live swing (the arm stayed at idle), so the animation path
must change too, not just add joints.

**BlockyBody.** `BlockyBody.swap` calls `humanoid:ApplyDescription(desc)` on every R6 spawn and
respawn, and `swapBody` builds `Players:CreateHumanoidModelFromDescription(desc, R6)` and
destroys the old character. Both paths target the stock 7-part / 6-joint body: a rebuild drops
extra arm parts and joints, and `ApplyDescription` can reset limb state. `test_blocky_body.py`
pins exactly 7 parts and 6 joints, stock sizes, no R15 parts, and forbids `Motor6D`,
`Instance.new("Part")`, `.Size` and `.Color` writes in `BlockyBody` or any beta source naming a
rig part; the look is only the classic Shirt and Pants. Reopening the rig means rewriting
`BlockyBody` to build, keep and restore the extra parts and joints on every spawn and respawn
(and on the swap path), plus new tests. The class is no longer "stock R6 body with flat clothes".

**R6 animation tests.** These pin the stock R6 assumption and need updates or new guards:

- `test_r6_only_rig.py`: forbids `RightElbow`, `Waist`, R15 names and `AnimationConstraint` in
  `PickaxeSwing`; pins `R6_SHOULDER = "Right Shoulder"`, `R6_ROOT = "RootJoint"`, the exact frame 7
  key string and R6-only stance. New elbow/wrist joints break the forbidden list and the stock
  R6 assumption.
- `test_pickaxe_pose_8860.py`: pins the stage 1 keys, the shoulder pitch (not shoulder plus
  elbow), `state.visiblePose = CFrame.Angles(rad(pitch), 0, rad(roll))`, the shoulder C0 writer,
  grip `0/45` and the no-overhead band; must change to drive and check real elbow/wrist joints.
- `test_pickaxe_pass333_audit.py`, `test_pickaxe_motor_chain.py`, `test_pickaxe_ik.py`,
  `test_pickaxe_upright_grip.py`, `test_pickaxe_grip_swing.py`, `test_clip_spec.py`,
  `test_pickaxe_combo.py`, `test_pickaxe_retime.py`: pin R6-only joints, keys, grip, stance or the
  IK stub; each needs an update or new guard. `test_pickaxe_motor_chain.py` also forbids
  `RightElbow` and `Waist`.
- `test_blocky_body.py`, `test_r6_audit_round4.py`, `test_r6_audit_round8.py`,
  `test_stance_pose.py`, `test_move_stride.py`: pin the 7 parts, 6 joints, stock C0 frames,
  `Neck`, leg size 2 and the stock joint names for stance and stride. They need an arm exception
  that keeps the rest of the body stock.

**Acceptance sheet (`docs/R6-ACCEPTANCE.md`).** Row 1 PASS ("stock R6 body, 7 stock parts, no
extra blocks") is contradicted by extra arm parts; row 2 (classic 7-part R6 body, black jacket
and pants), rows 3 and 4 (no fake blocks, welds or dressing) need new wording and an owner
decision for the arm segments; rows 5 and 6 (stock R6 walk and run) need the new arm parts to
follow the stock animation or stay held; row 7 pass look says "one full swing on `Right Arm`" and
would need elbow and wrist checks; row 9 grip "in `Right Arm`" moves to the new hand/forearm part;
row 10 respawn and re-equip must rebuild the new parts and joints. Rows 7 and 10 stay OPEN, the
milestone is not closed, and the sheet needs an owner design-change note, updated pass looks and
new Play frames. No Studio work was done here.

**Gain vs cost.** Clip row 7 elbow `-45` and wrist `+10` could finally bend real joints (the R6
sample already carries them), and the folded arm is the reference-rig way to reach the low
forward target. The cost is a custom right arm, a no-longer-stock R6 rig, a `BlockyBody` rewrite,
many R6 animation test updates, a rewritten acceptance sheet, Studio rig work and a new Play
proof. Still TEST ONLY.

### Pass 334 audit checks

- Reproduced the study baseline, exact pose and body-only pose numbers from the documented model.
- Re-ran the reach proof, seam target distances, seam height and `aheadF` reach proof from the
  code's own pivot, `Rx * Rz` shoulder and `Rx * Ry` root transforms; flagged the `3.03` (raw
  `3.10`), `3.04` seam height and `0.50` shoulder ahead offsets as small study inaccuracies, none
  changing the conclusion.
- Verified the hit gate in `PhysicalMining.luau` (`REACH = 13`, `Seams.closestOnBox`, facing dot
  `> 0.1`, no minimum standoff, no pick-head check) and the Forge-style split between the visual
  swing and the damage gate.
- No game code changed and no locked value changed. Full suite on rebased origin/main
  (`d63b8c83`): `Ran 2168 tests in 164.789s`, `FAILED (failures=2, skipped=247)`; the 2 failures
  are pre-existing (`test_every_push_posts` lists 15 older in-window headingless pushes, and
  `test_standing_rules` BOARD-BOOFY.md silence, newest 2026-12-16 22:22). `test_project_tree`
  now passes on origin/main. Focused `test_pickaxe_pose_8860` and `test_pickaxe_pass333_audit`:
  8 tests pass.

## Pass 336: owner decision - Forge-style stat-driven hit (TEST ONLY)

The owner's decision on the pass 334 trade-off: "copy how the forge does the swing if your having
problems with it". In The Forge the swing is visual only and the hit is stat-driven (see
`docs/FORGE-PICKAXE-RESEARCH.md`): one hit per swing when the pickaxe power meets the rock
requirement, one hit per click, and the pick head does not have to physically touch the rock.

**What was already true in the repo.** Inspected `PhysicalMining.strike`, `MineLifeClient`,
`PickaxeSwing` and `PickaxeClip`: the server hit never read the pick head's world position. It
used the player root to nearest seam point distance (REACH 13), a forward arc `facing > 0.1`, and
the existing power gate: player pick level (equipped Tool `Tier` through `PickaxeLadder`, else
`BETA_Pick`) against the seam/ore `Pick` attribute (default 1). The client sent the swing remote
once from the contact callback at frame 7 (7/30 s), and `PickaxeClip`'s pattern state machine
allows one hit per click. No close standoff or pick-head contact check existed to remove.

**What changed (smallest honest change).**
- New pure shared module `src/shared/PickaxeHit.luau` owns the stat-driven gate:
  `PickaxeHit.inRange(distance, facing, reach)` (same 13-stud reach and facing > 0.1 arc),
  `PickaxeHit.powerMeets(power, required)` (same pick level vs `Pick` requirement, min 1) and
  `PickaxeHit.canHit(...)`; timing constants come from `PickaxeClip` (30 fps, 20 frames,
  contact frame 7 = 7/30 s).
- `PhysicalMining.strike` / `nearestSeam` call `PickaxeHit.inRange` and `PickaxeHit.powerMeets`
  instead of the inline copies; `REACH` is `PickaxeHit.REACH` (still 13). No new stat, no balance
  number changed, refusal text unchanged.
- Locked values untouched: shoulder pitch +60 / -30 / -30, contact roll -40, grip 0 out / 45
  forward, twist +30, 20 frames at 30 fps, contact frame 7, one hit per click. No BlockyBody
  change, no new joints, no pose value relaxed.
- `scripts/test/test_pickaxe_forge_hit.py` runs the real `PickaxeHit` and `PickaxeClip` in
  Luau: hit lands with enough power, refused without it, out of range / behind the arc refused,
  13 studs accepted and 13.01 refused, pattern one hit per click, contact frame 7 at 7/30 s,
  locked pose values. `test_bare_hands.py`'s headless `PhysicalMining.strike` spec now also
  proves a tier-2 pick lands one hit on a tier-2 seam, a second click inside the gap is refused
  and a seam past 13 studs is refused.

**Still open.** The visual pose rows 7 and 10 of `docs/R6-ACCEPTANCE.md` stay OPEN: the locked
stock R6 pose cannot reach clip 8860 row 7 (this study), and the real Studio Play read of the
contact pose and respawn/re-equip pattern is still owed. The hit logic is now proven by tests
(TEST ONLY until Play); no Studio Play ran in this pass.

## Pass 337: Play R2 shot 11 root cause, rig-based prediction, facing and bloom fixes (TEST ONLY)

Real Play pass R2 on `97a3d8bf` (proof commit `1d98f4fa`, BETA place 102583151469622) measured
the pickaxe contact at **3.2781 above sole, 1.7699 aheadT / 2.6635 aheadF, 7.2219 nearest seam /
7.6291 face** against clip 8860 row 7 targets `+0.64 +/-0.15`, `+2.87 +/-0.15`, `<5.40`. Grip
1.398, head up, shoulder/elbow/wrist/twist attributes, timing frame 7 and one-click hit all
PASSED; frames were washed out by white bloom and the body faced away from the seam
(body dot seam `-0.1653`, camera aim `0.94`).

**Root cause of the contact miss: the study base pose was animation-dependent.** The swing
rotates `Right Shoulder.C0` by `V = Rx(pitch) * Rz(roll)` around the shoulder pivot `(1, 0.5, 0)`,
but the R6 Animator still writes `Right Shoulder.Transform` on top of C0, so the visible pick
head is `pivot + V * r0` where `r0` is the live arm+pick vector from the pivot. The study
recovered `r0 = (0.419, 2.057, 0.800)` (radius 2.247, head up and behind the shoulder) from the
old Play `6011ff69` read, where the animation held the arm raised. From the actual stock rig
(`StarterCharacter.rbxmx`: arm centre `(1.5, 0, 0)` in torso space) and the accepted grip
(`Pickaxe.luau`: 45 deg forward lean, 3.30-stud handle, grip centre 0.3833, hand offset
`(0, -0.82, 0)`) the stock base vector is **`r0 = (0.500, 0.741, ahead 2.061)`**, same radius
2.247, not `(0.419, 2.057, -0.800)`. Both reduce to the old numbers: same `V` on the old base
gives `5.136 / -0.040 / +0.992` (the study's 5.14 / -0.04 / +0.99), while on the stock rig base
the same locked frame-7 pose gives:

| contact pick head (no animation Transform) | old study base | stock rig base (this pass) | new Play measured | target |
| --- | --- | --- | --- | --- |
| above sole | 5.136 | **2.990** | **3.2781** | +0.64 +/-0.15 |
| ahead of hip, torso frame | -0.040 | **1.908** | **1.7699** | +2.87 +/-0.15 |
| ahead of hip, root-facing | +0.992 | **2.601** | **2.6635** | +2.87 +/-0.15 |
| right of torso centre | +2.643 | 1.859 | - | - |
| head above fist (model) | +2.45 | +0.34 | 1.2552 (Play) | > 0 |

So the new Play pose is the locked clip 8860 pose applied to the stock arm; the 13.8 deg /
< 0.5 stud residual is the live idle Transform (idle clip 507766388) and calibration. The old
study/PROOF BLOCKER prediction of 5.14 / -0.04 was taken from the old Play's animation base,
not from the rig. Stock R6 still cannot reach row 7: the rigid arm+pick radius is 2.247 from a
pivot on the hip line, less than the 2.87 torso target (pass 334 reach proof), so per the
owner's decision the stat-driven `PickaxeHit` stays and the swing visual does the work.

**What changed (smallest honest edits, locked pose/grip/timing untouched).**
- `PickaxeSwing.luau`: new `flatAimYaw(aim)` and `faceAim(character, aim)` helpers; `faceAim`
  sets the existing `HG_Turn` AlignOrientation target and the root yaw to the flat camera aim
  on the click, and stamps `HG_SwingFaceYaw`. `MineLifeClient.startStrike` calls
  `PickaxeSwing.faceAim(ch, aim)` before `swingArm`, so the body faces the seam the server
  hit uses (camera aim) instead of keeping its old idle facing.
- `PickaxeJuice.luau`: `CONFIG.flash = false`. The white contact bloom source was the pooled
  `HG_HitFlash` part in `PickaxeJuiceClient`: a `Neon` ball of `flashSize = 1.6` studs (tween
  to `3.04`), starting at `Transparency = 0.15` at the seam hit point, under the `GemGrade`
  `BloomEffect` (`Intensity 0.32`, `Size 22`, `Threshold 1.35`) in `VillageCavern.applyPalette`.
  No trail, Beam, ParticleEmitter or Highlight was created by the hit juice; seam `Core` is Neon
  with its own `PointLight` and `Rim` Highlight but they are not contact-triggered. The `Juice.on("flash")`
  guard now returns before the ball is shown.
- Tests: new `scripts/test/test_pickaxe_contact_pass337.py` parses `StarterCharacter.rbxmx` +
  `Pickaxe.luau` + `PickaxeClip.luau`, recomputes the stock-rig contact numbers (2.990 / 1.908 /
  2.601), checks them against the real Play R2 read (3.2781 / 1.7699 / 2.6635, <= 0.5 stud),
  reproduces the stale old-base 5.136 / -0.040 / 0.992 and asserts the base vectors differ, pins
  the aim-facing helpers/call order, the flat-aim yaw dot=1 and `flash = false`. `test_pickaxe_juice.py`
  updated to expect `flash = false` with `Juice.on("flash")` still guarding the client.

**What is still off after this pass.** Height is 3.28 vs 0.64 (+2.64 high) and torso ahead is
1.77 vs 2.87 (1.1 studs short); along root facing the new pose is already 2.66 vs 2.87 (-0.21).
Stock R6 cannot close the height/torso gap without changing locked values (pitch/roll/grip)
and a deep bow/crouch (pass 334 section 4), so this stays the Forge pattern: the pick reads
forward and low with head up and shaft in the fist (head above hand 1.2552, grip 1.398), the
hit is stat-driven. Seam distance 7.22 depends on the Play standoff (target at 7.7 studs) and
lateral alignment; facing the aim turns the body toward the seam and should cut the lateral
error, but the next Play must confirm the new distance. `docs/R6-ACCEPTANCE.md` rows 7 and 10
stay OPEN; no Studio Play ran here. Next Play must confirm: readable contact still with no
bloom, body faces the seam (facing dot near aim > 0.9), pick head near 2.99 above sole /
1.91 aheadT / 2.60 aheadF, grip 1.398, head up, frame 7 one-click hit unchanged, and the
respawn/re-equip path.
