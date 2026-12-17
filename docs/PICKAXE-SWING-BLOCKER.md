# The pickaxe swing cannot be posed by script on this rig (pass 157)

The owner's second fault is that his hand swings backwards with the pickaxe. This page records why no key table
can change that yet, with the numbers that prove it. Nothing here is a guess.

## The rig's joints are AnimationConstraints, and they are kinematic

Measured in Play on the BETA character (`--dm Client`, then again on `--dm Server`):

- `RightShoulder`, `RightElbow` and `Waist` are `AnimationConstraint`, not `Motor6D`. The only `Motor6D` in the
  character is `HGGrip` (the pickaxe), and all 17 limb and spine joints are constraints.
- `RightShoulder.Enabled = true`, `IsKinematic = true`, `MaxForce = 0`.
- With `Animate.Disabled = true` and every animation track stopped (`track:Stop(0); track:Destroy()`, then
  `#Animator:GetPlayingAnimationTracks() == 0`), writing `RightShoulder.Transform = CFrame.Angles(90°, 0, 0)`
  gives: **write kept = false, hand moved 0.02 studs**. The Animator puts its own value back.
- Consequence: `PickaxeSwing`'s authored-keys path (`joint.Transform = base * target` in PreSimulation) cannot
  move this rig. The client still reports `HG_SwingSource` with the contact frame number on a click, so
  the path runs and prints - it just has no effect on the pose.

## What the owner actually sees

On one click (`tool:Activate()` on the client, read 0.18 s later) the Animator plays two tracks:

- `ToolNoneAnim`, weight 1.00, asset 507768375
- `Animation1`, weight 1.00, asset 507766388

Those are Roblox's default tool animations. The arc the owner judges is theirs, not a table in
`PickaxeClip.KEYS`.

## A keyframe sequence built from our keys does not load

Built in Play from `PickaxeClip.KEYS` and registered with `KeyframeSequenceProvider:RegisterKeyframeSequence`:

| structure | registered | track length |
| --- | --- | --- |
| Pose named by joint, Motor6D.Transform | `91c8f97c7cad1e02cb48b1009a22851b` | **0.000 s** |
| Pose named by joint, Motor6D.C0 | ok | **0.000 s** |
| Pose named by part, Motor6D.C0 | ok | **0.000 s** |

The same "0 keyframes" answer the uploaded asset 74454413073147 gave on 13 Dec 2026. So the clip cannot be
played from script either.

## The arc the keys wanted, measured anyway

Computed by walking the rig's own joint chain (Root -> Waist -> RightShoulder -> RightElbow -> RightWrist ->
HGGrip) with each key's transform over the idle base, the same multiply the Animator does. `ahead` is the dot
with the root's LookVector, `up` is over the root, and the blade is the wide head of the pickaxe.

| key | pass-156 keys (in BETA v406) | searched target table |
| --- | --- | --- |
| frame 4 chamber | -1.54 ahead, -0.32 up | -1.01 ahead, +2.52 up |
| the contact pose | +1.40 ahead, +0.41 up | +2.23 ahead, +0.44 up |
| frame 12 follow | +1.43 ahead, +0.23 up | +2.60 ahead, -0.44 up |

The target table is `105/40/-120/-40`, `15/20/-90/20`, `30/-20/-120/20` (pitch, roll, elbow, waist). It meets
the owner's aims on paper. It is **not** written into `PickaxeClip.KEYS`, because the rig would not show it and
the place would then hold a change nobody can see.

## What has to happen before the arc can change

One of these, in this order of preference:

1. An Animation asset that this Studio will load (the upload path and the register path both answer
   "0 keyframes"). A real keyframe sequence authored in Studio's Animation Editor and saved as an asset would do
   it; the code already plays `PickaxeClip.CLIP_ID` at `Action2` when the track comes back with a length.
2. If that cannot be had: stop the default `ToolNoneAnim` / `Animation1` tracks and accept a still arm, which is
   worse for the owner than what he has.

Do not write another key table and call the swing fixed until a track with a real length plays those keys.

## Pass 158: three routes, and route C is the one that works

Run in Play on BETA v406, one session each. No save.

**Route A - make the shoulder a motor.** `RightShoulder.IsKinematic = false`, `MaxForce = 10000`, then
`Transform = CFrame.Angles(60°, 0, 0)`, written once and left alone. Answer: **the Transform stayed written
(kept = true) but the hand moved 0.15 studs at the write and 0.11 one second later, and 0.12 after another half
second**. The joint does not drive the arm in that mode, so the key table still cannot move it. A clean walk in the
same session is 1.19 studs in 1.5 s with a WalkSpeed of 18, so the earlier "walking broke" reading was the
baseline, not the joint.

**Route B - a real asset from inside Studio.**
`AssetService:CreateAssetAsync(kfs, Enum.AssetType.Animation, {Name = "HG Pickaxe Swing", Description = "20
frames, contact at the 35% mark"})` answers **"CreateAssetAsync and CreateAssetVersionAsync are not available yet"**.
Route stopped there, as instructed.

**Route C - a second joint chain - works.** Three `Motor6D`s beside the constraints: `HGShoulderMotor`
(UpperTorso -> RightUpperArm), `HGElbowMotor` (RightUpperArm -> RightLowerArm), `HGWaistMotor` (LowerTorso ->
UpperTorso), each with `C0 = parent.CFrame:Inverse() * child.CFrame` at the moment it is made, `C1` identity.
The three `AnimationConstraint`s are set `Enabled = false` while a swing runs. Measured: a 60 degree write on
`HGShoulderMotor` moves the hand **1.24 studs**, where the constraint moved it 0.02. A walk with the chain in place
reads **1.19 studs in 1.5 s**, the same as the clean baseline, so walking is not affected.

Poses driven through the motors and held for the picture, measured the same way as before:

| key | angles (pitch, roll, elbow, waist) | blade ahead / up | fist ahead / up |
| --- | --- | --- | --- |
| chamber | 60, 0, -45, 0 | +0.34, +2.55 | +0.05, +0.15 |
| contact | -30, -40, -45, 30 | +1.43, -0.82 | -1.11, 0.00 |
| follow | -30, 0, -90, 30 | +1.00, -1.38 | -0.75, +0.76 |

The pass record named three pose pictures (`rc2-chamber-1.jpg`, `rc2-contact-1.jpg`,
`rc2-follow-1.jpg`) and a strip (`swing-strip.png`), but they are not in this repo: `captures/p155`
holds only `captures/p155/GRIP-SWING-PLAN.md` and `captures/p155/RESULT-156.md`. The measured table
above is the evidence here for what route C had to prove; the arm difference was a session
observation and cannot be re-opened from the repo.

**The caveat, measured.** The motor's `C0` is taken from the pose the rig holds when the motor is made, and that
pose drifts by up to half a stud between sessions, so the same angles read about half a stud apart in a later
session (the same table read chamber -1.12 ahead, +2.66 up in the first session). Production code should take the
base from the rig's rest pose, not from the live pose, so the numbers stop moving.

**Cost in risk before it is built for real:** two joints on one pair of parts must never fight, so the constraint
must be switched off for the whole swing and back on in the same frame the swing ends, including on a respawn, a
tool drop or a death in the middle; a missed switch leaves an arm frozen or a limb snapping back. The idle and walk
tracks keep writing to the disabled constraint, so the arm stops following locomotion for 0.67 s. The motors also
add a second physics constraint to the same two parts, which can make the arm drift or the character slide under
load. Every one of those is a bug a player can see, and none of them exists today.


## Pass 159: route C built into the swing - and it does not move the arm in this build

The owner asked for route C for real: a `Motor6D` beside each `AnimationConstraint` for the length of a swing, the
constraints keeping the walk, the motors thrown away at the end, no orphan joints, and three pictures. It is built,
wired into the swing and covered by tests, and it fails its own bar: **the arm does not move.** It is switched off
(`PickaxeMotorChain.ENABLED = false`), so BETA behaves exactly as it did before this pass.

**What was built.** `ReplicatedStorage.Shared.PickaxeMotorChain` adds `HGRightShoulderMotor`, `HGRightElbowMotor` and
`HGWaistMotor` (Part0 the parent part, Part1 the child, `C0` the constraint's own rest offset, `C1` empty), switches
those three constraints off, drives the clip into the motors once per frame from `PickaxeClip.sampleInto`, blends the
last pose back to the pose the rig stood in over two frames, destroys the motors and gives each constraint back the
`Enabled` it had. `PickaxeSwing` calls it in the authored-keys path and tears it down on the end of the clip, on
`release`, on `stop`, on `detach`, on `Humanoid.Died`, on the character leaving the world and on the player leaving;
`attach` clears first so an interrupted swing cannot leave a motor behind, and the loop finishes any chain older than
the clip plus 0.4 s. Measured in Play: 3 motors during a swing, 0 after `release`, and all three constraints back to
`Enabled = true`.

**What it costs.** `apply` is **1.2 us per frame** (0.007% of a 16.667 ms frame) with three motor writes and no table
allocated per frame (`sampleInto` fills one table that the swing keeps). `attach` plus `clear` is **94.4 us per
swing**, so three `Instance.new` calls and six property writes. On a phone that is not visible in a frame.

**Why the arm does not move.** The motor is there and the value goes in, and something rewrites it: a 90 degree write
read back 1.57 at the write and **0.63 two tenths of a second later**, and the upper arm moved **0.01 studs**. Writing
the same transform every frame from `PreRender` instead moved it **0.06 studs**. A sweep of twenty poses (pitch 0 to
180, roll -45 to 90) read **+0.3 ahead, -1.3 up for every one of them, to the decimal**: the pose never arrives.
Four ways of building the motor, measured in the same session against an idle read of -1.82 ahead / +0.04 up:

| motor `C0` / `Transform` | blade ahead | blade up |
| --- | --- | --- |
| constraint's rest offset, `Transform` = key | -0.64 | -1.25 |
| the live part offset, `Transform` = key | -1.99 | +0.28 |
| rest offset, `Transform` = the pose it stood in times the key | -0.50 | -1.31 |
| idle, nothing attached | -1.82 | +0.04 |

That table is the opposite of pass 158, where the same motor moved the hand 1.24 studs. The difference between the two
sessions is the build, not the code: pass 158 posed a rig with every animation track stopped and `Animate` disabled in
one place, and this pass ran the swing with the character's own tracks alive. The likely reader of these joints is the
animator, which writes the joint every frame after anything the script does.

**What was not done.** No BETA save, so the version stays where it was. No pictures of the three poses are in this
repo (`captures/p159` is absent): the frames taken in pass 159 (`rc3-frame*.jpg`) show the arm at the idle and are
not proof of a swing, and the two attempts at a held chamber (`prerender-1.jpg`) show the pickaxe across the chest,
not cocked behind the shoulder.

**What to try next, in this order.**
1. Write the motor in the same frame the animator writes and after it: hold the three joints' `Transform` from a
   `Humanoid.AnimationPlayed`-free path, or set the three constraints' `IsKinematic = false` with a real `MaxForce`
   on the motor and check the pose on screen rather than by number.
2. Stop the tool's own animation track for the 0.67 s of the swing (it is the one that holds the arm) and let the walk
   keep its legs, then see whether the motor's pose survives.
3. If neither holds, the honest answer is Studio's Animation Editor: one real animation asset, which route B shows
   this Studio will not create for us by script.

## Pass 330: the R6 pose curve follows clip 8860

The real Studio Play proof in `captures/pickaxe-clip-8860/` (commit `321abb99`, synced source
`6011ff69`) measured one click chop on the stock R6 rig at StarterRock. Grip passed (`Right Arm` ->
`Handle`, fist-to-handle 1.398 studs, head above the hand in all five samples). Timing and hit
passed (one click, contact frame 7 at 0.2333 s, `MineStr` 0 -> 1, Stage INTACT -> CRACKED). The
pose failed the clip:

| reading | Play proof (before) | clip 8860 | after this pass |
| --- | --- | --- | --- |
| shoulder C0 pitch at windup frame 4 | +15 deg | +60 deg | +60 deg |
| shoulder C0 pitch at contact frame 7 | -75 deg | -30 deg | -30 deg |
| shoulder C0 pitch at follow frame 12 | -95 deg | -30 deg | -30 deg |
| shoulder C0 roll at contact | 1.45 deg | -40 deg | -40 deg |
| pick head above sole at contact | +4.98 studs | +0.64 studs (row 7) | clip row 7 pose; Studio re-read owed |
| pick head ahead of hip at contact | +1.78 studs | +2.87 studs (row 7) | clip row 7 pose; Studio re-read owed |

Why it read +15 / -75 / -95: `PickaxeClip.sampleR6Keys` added `RightElbow` to `RightShoulder` for
the R6 shoulder pitch, and the stage 1 contact key carried roll 0 instead of the clip's -40.
The fix keeps the clip table's elbow in the keys (the Blender table and the spec carry it) but
the R6 shoulder C0 takes `RightShoulder` directly, and stage 1 frame 7 now carries the row-7
roll -40. The timing, hit, grip and the 20-frame clip are unchanged.

**Not proven yet:** this is a repo-side pose change with tests only (`scripts/test/test_pickaxe_pose_8860.py`
plus the updated pickaxe tests). No Studio Play pass was run in this chat, so rows 7 and 10 of
`docs/R6-ACCEPTANCE.md` stay OPEN until the next PC Play frame read. The clip's +0.64 above sole /
+2.87 ahead of hip is the clip-table row-7 target on the reference rig; on the stock R6 rig the
fixed grip puts the pick head on a shorter reach sphere around the shoulder pivot, so the exact
contact position still needs the real Play measurement before it can be called matched.

## Pass 331: pickaxe audit pass 2, round 1 of 20 - clip 8860 pose re-check (TEST ONLY)

Repo-side audit of the pass 330 clip 8860 fix (`db177a50`). No Studio Play was run in this chat,
so every row that needs the rig stays OPEN with `TEST ONLY`.

**Roasted.** `PickaxeClip.sampleR6Keys` now takes `RightShoulder` directly, so the R6 shoulder C0
pitch is the clip's **+60** at frame 4, **-30** at frame 7 and **-30** at frame 12, and stage 1
frame 7 carries the clip row-7 roll **-40**; the earlier Play proof read 0 / +15 / -75 / -95 / 0
and roll 1.45 because the sampler added `RightElbow` and stage 1 had roll 0. The locked values did
not move: `db177a50` changed only comments in `PickaxeSwing.luau` and no code in `Pickaxe.luau`;
timing stays 20 frames at 30 fps with contact frame 7 (7/30 s), follow frame 12, hold frames
{0, 0, 0}, one hit per click, reset 1.0 s, and the grip stays the accepted bf3381e R6 basis
(0 degrees out, 45 degrees forward, `HGGrip` on `Right Arm`).

**Fixed (test only).** `scripts/test/test_pickaxe_pose_8860.py` sampled a Python copy of the
smoothstep and regexed only the pitch line, so a change to the Lua roll, root pitch or
interpolation could still pass. The test now also checks the real Lua sampler body (roll line,
root pitch line, smoothstep, `sampleStrikeR6` route), executes the real module when a `luau`
binary is present, and adds `test_locked_grip_timing_and_hit_are_unchanged`. The docstring and
comment that read as if the repo proved the contact pick head at +0.64 / +2.87 now say plainly
that those are the recorded clip-table targets in `plans/CLIP-SPEC-v2.md` and
`captures/pickaxe-clip-8860/proof.json`, not a measured R6 pose.

**Checked in the repo.** The R6 shoulder pitch/roll curve matches clip 8860 rows 4, 7 and 12;
the grip constants and the one-hit timing/hit path are unchanged from the locked values; all
focused pickaxe tests pass. No `luau` binary is installed in this workspace, so the Luau
execution branch of the new test skips here (the existing Luau specs skip for the same reason).

**New problems.**
1. **Open, needs Studio:** the contact pick head height above sole (+0.64 target, Play read
   +4.98), ahead of hip (+2.87 target, Play read +1.78), seam distance (5.40 studs) and the
   in-hand shaft grip and head-up angle at contact cannot be measured from the repo. The R6
   route also drops the clip's elbow -45, wrist +10 and torso twist +30 (the waist becomes a
   RootJoint pitch capped at 8), so the pitch/roll fix alone does not guarantee the clip row-7
   pick head position. Rows 7 and 10 of `docs/R6-ACCEPTANCE.md` stay OPEN until the PC Play
   re-capture lands.
2. **Open, environment:** no `luau` binary in this workspace, so the real-module execution
   check in `test_pickaxe_pose_8860.py` skips here; the source checks still run.

## Pass 332: pickaxe audit pass 2, round 2 - clip 8860 elbow, wrist and torso twist (TEST ONLY)

Repo-side pass on the pass 331 gap. No Studio Play ran in this chat, so rows 7 and 10 of
`docs/R6-ACCEPTANCE.md` stay OPEN with `TEST ONLY`.

**Clip data checked.** `docs/CLIP-POSES.md` says the clip tool claims no joint angles; the
recorded clip data is `plans/CLIP-SPEC-v2.md` section 4, whose rows 4 / 7 / 12 carry shoulder
+60 / -30 / -30, roll 0 / -40 / 0, elbow -45 / -45 / -65, wrist -15 / +10 / +16 and torso
twist 0 / +30 / +30 (0 at rows 0 and 20). Row 7 therefore supports elbow **-45**, wrist
**+10** and torso twist **+30**; those are the values named in pass 331. `PickaxeClip.KEYS`
already carried elbow and twist; the wrist column was missing from the code and is now
`PickaxeClip.WRIST_DEG` with the same five frames.

**Fixed (repo code and tests).** `PickaxeClip.sampleR6Keys` now samples `twist` (the clip's
`Waist`, uncapped) and `wrist` beside the existing `elbow`, interpolating all three with the
same smoothstep; the shoulder pitch +60 / -30 / -30, roll 0 / -40 / 0 and the capped root
pitch 8 are unchanged. `PickaxeSwing` puts the torso twist on `RootJoint` as yaw beside the
capped pitch (`state.rootPose = CFrame.Angles(math.rad(pose.rootPitch), math.rad(pose.twist or 0), 0)`)
and publishes `HG_SwingRootTwist`, `HG_SwingElbow` and `HG_SwingWrist` for the next Play
read-back, clearing all three on release. The locked grip (0 out / 45 forward), timing (20
frames at 30 fps, contact frame 7) and one hit per click are unchanged.

**Still open.** Stock R6 has no elbow or wrist joint: the elbow -45 and wrist +10 are in the
R6 sample and the proof attributes, but they cannot bend a separate joint without changing
the shoulder pitch or the locked grip, so they do not move the R6 `Right Arm`. The contact
pick head position (+0.64 above sole, +2.87 ahead of hip) and the seam distance still need
the real Studio Play re-read. Rows 7 and 10 stay OPEN. No `luau` binary is installed here, so
the Luau execution branch of `test_pickaxe_pose_8860.py` skips; the Python mirror and source
checks run.


## Pass 333: pickaxe audit pass 3 - pass 332 twist and attribute audit, and predicted contact pick head (TEST ONLY)

Repo-side audit of the pass 332 code (`fbddf08a`, `8d25e0e8`). No Studio Play ran in this chat,
so rows 7 and 10 of `docs/R6-ACCEPTANCE.md` stay OPEN and every number below is TEST ONLY.

**Pass 332 code audit (no real bug found; no game code changed).**
- RootJoint yaw twist does not fight the capped pitch: `rootPitch` stays clamped to +/-8
  (`ROOT_CAP_DEG = 8`), `twist` is the clip's uncapped `Waist`, and the render line composes
  them in one rotation `CFrame.Angles(rad(rootPitch), rad(twist), 0)` about the RootJoint
  pivot. Contact frame 7 gives pitch 8 and yaw 30; frames 0 and 20 give 0 and 0.
- The rig is not left twisted: `release` restores `rootJoint.C0 = rootBaseC0`, clears
  `rootPose`, and clears `HG_SwingRootTwist`, `HG_SwingElbow` and `HG_SwingWrist`; release is
  reached at clip end (20 frames), on stop/idle/detach, on `Humanoid.Died`, on
  `AncestryChanged` when the character leaves, on `CharacterRemoving` and on `PlayerRemoving`.
  PreSimulation sets all three attributes each frame; contact and hold see the row-7 values.
- Curves match clip 8860 rows 4/7/12: elbow -45 / -45 / -65, wrist -15 / +10 / +16, twist
  0 / +30 / +30; shoulder pitch +60 / -30 / -30, roll 0 / -40 / 0, grip, timing and one hit
  per click are unchanged.
- New test `scripts/test/test_pickaxe_pass333_audit.py` pins the attribute set/clear and
  respawn paths, the capped pitch with uncapped yaw, and the prediction below.

**Predicted contact pick head (prediction, not proof).** Model: start from the one real Play
contact read on synced `6011ff69` (head relative torso: ahead 1.78, up 1.8054, right 1.4189)
and apply the pass 332 pose change as a rotation about the R6 shoulder pivot `(1, 0.5, 0)`:
old shoulder pose pitch -75 (shoulder -30 plus elbow -45), roll 0, to the new pose pitch -30,
roll -40, with the locked 0 out / 45 forward grip and the 2.915-stud fist-to-head length.
The RootJoint pose keeps pitch 8 and adds yaw 0 -> +30. Height is calibrated to the old Play
4.98 above sole; seam distance uses the same standoff as that session (root 5.62 horizontal
from the seam hit point, facing dot 0.93, seam 0.04 above root), which reproduces the old
read as 5.47 against the Play 5.40.

| reading at contact frame 7 | old Play 6011ff69 (pitch -75, roll 0) | predicted pass 332 pose (pitch -30, roll -40, twist +30) | clip 8860 row 7 target |
| --- | --- | --- | --- |
| pick head above planted sole | 4.98 studs | ~5.1 studs (5.14) | +0.64 studs |
| ahead of hip line (torso frame) | 1.78 studs | ~0.0 studs (-0.04) | +2.87 studs |
| ahead along character facing | 1.78 studs | ~1.0 studs (0.99) | - |
| right of body centre | 1.42 studs | ~2.3 studs along facing (2.31; 2.64 in torso frame) | - |
| distance from seam hit point | 5.40 studs | ~6.4 studs (6.39) | - |

Read it plainly: this predicts the contact head goes UP, loses forward reach (about at the
hip line in the torso frame), swings out to the right, and ends further from the seam than
the old -75 read. On stock R6 the rigid grip turns shoulder pitch -30 into a shallower swing
than -75, and roll -40 moves the head out to the right. The numbers carry about +/-0.3 studs
of uncertainty (live arm base, root height); the laptop Play read decides. This is a
prediction from geometry, not proof, and it is not a reason to change locked values here.

## Pass 334: pickaxe audit pass 4 - contact study audit and owner option costs (TEST ONLY)

Repo-side audit of the pass 334 contact study (`c26b2204`, `docs/PICKAXE-CONTACT-STUDY.md`)
against the pickaxe code. No Studio Play ran in this chat, no game code changed, no locked
value changed; `docs/R6-ACCEPTANCE.md` rows 7 and 10 stay OPEN. The study already carries
`pass 334` in its title; this audit pass 4 uses the same pass number the owner asked for.

**Code audit (no real bug found).** The study model matches the code: stock pivot `(1, 0.5, 0)`
in `StarterCharacter.rbxmx`, shoulder pose `Rx(pitch) * Rz(roll)` about `shoulderBaseC0.Position`,
root pose `Rx(rootPitch) * Ry(twist)` about `rootBaseC0.Position`, frame 7 keys `-30 / -40 / -45`
with `Waist 30` clamped to root pitch `+8` and carried elbow `-45` / wrist `+10`. The reach proof
holds: locked head radius `2.247` studs (max butt slide `2.592`) is smaller than the `2.87`-stud
torso target plane from the pivot on the hip line, so no root pitch, yaw, lean or crouch reaches
it. Reproducing the model gives baseline `5.136` above sole, `-0.0397` aheadT, `+0.992` aheadF,
`2.643` rightT, `6.387` seam, matching the study `5.14 / -0.04 / +0.99 / +2.64 / 6.39`.

**Small study inaccuracies (conclusion unchanged).** The `3.03` minimum row 7 target to seam hit
distance is the raw `3.104` minus the study's `-0.07` correction; raw minimum is `3.10` (`3.21` at
lateral 0, `3.61` at lateral `2.64`). The seam hit is `3.09` above sole in the raw proof and
`2.984` in the calibrated model, not `3.04`; the vertical gap to the `0.64` row 7 target is
`2.344` studs. On the easier `aheadF` reading the locked shoulder sits `0.426` ahead of the hip
line after root pitch 8 (not `0.50`), so the gap is `2.444`, the max-slide crouch needed is about
`2.0` (not `2.8`), and the minimum separation at crouch `1.5` is `2.80` > `2.592`. The study's
conclusions stand.

**Hit range in code.** `PhysicalMining.luau` has `REACH = 13`; `nearestSeam` measures the root to
the nearest point on the seam box (`Seams.closestOnBox`), accepts when `d <= 13` and facing dot
`> 0.1`, and returns that box point as the hit point (effects pushed `0.4` out along `-aim`).
There is no minimum standoff and no seam-height constant; the old `5.62` standoff is a player
stance from the Play session, not a code value. `MineLife.SWING_REACH = 11` is creature combat
only. The hit path never checks the pick head. As in The Forge note, the damage gate is separate
from the visual swing: at `5.62` the hit lands (`d = 5.62`, facing `0.93`), and the reach study
affects the look against clip row 7, not hit logic.

**Standoff / seam hit height option.** Standing closer is free: at normal root height the seam
hit point sits near root height and the row 7 target is `2.304` below the root, so the minimum
target-to-hit distance is `sqrt(2.344^2 + (S - 2.87)^2)`: `3.10` at the old standoff, `2.34` at
standoff `2.87`, `2.50` at `2.00`, `3.00` at `1.00`. It cannot remove the `2.344` vertical gap.
Tuning the seam hit height lower in hit logic could put the hit point on the row 7 target (0 studs
at standoff `2.87` if the box reaches that low), but it only moves the marker: it does not move
the locked predicted pick head (`5.14` above sole, `-0.04` aheadT / `+0.99` aheadF, `+2.31`
right) and the pose still misses row 7 by `4.50` up and `1.88` aheadF / `2.91` aheadT. Not a real
fix; it only moves the problem.

**Owner option (a) cost (relax locked values + deep lean/crouch).** Exact paper row 7 pose:
shoulder pitch `-30 -> -45` (`-15` deg, locked), shoulder roll `-40 -> -10` (`+30` deg, locked),
grip forward lean `45 -> 0` (`-45` deg, locked), root yaw `+30` kept, root pitch `+8 -> -45`
(`53` deg more forward, `45` deg past the cap, and needs a separate root pitch key because
`rootPitch` and `twist` both read `Waist`), crouch `0 -> 1.0` stud (clip row 7 drops `0.10`,
and it fights `StancePoseRunner` / `FootIK`), slide `0` kept. Result: `0.64` above sole, `+2.86`
aheadT, `+3.56` aheadF (`+0.69` overshoot), `+1.92` rightT, `3.07` seam, head above fist `+0.10`
(within `+/-0.3`, so the head-up look can fail). `test_pickaxe_pose_8860` (no-overhead band
`pitch >= -30`), `test_pickaxe_pass333_audit`, `test_pickaxe_upright_grip`, `test_r6_only_rig`,
`test_pickaxe_motor_chain` and `test_clip_spec` pin the current values and need owner-approved
updates; the `bf3381e` upright grip proof changes. Body-only alternative (root pitch `-80`,
crouch `1.5`, slide `+0.385`): `0.62 / -0.16 aheadT / +2.55 aheadF / 5.30 seam / head +0.75`;
torso bent `80` deg, full crouch, butt-end grip, still misses. Not recommended.

**Owner option (b) cost (reopen rig with elbow/wrist joints).** Stock R6 is 7 parts and 6
`Motor6D`; a real elbow and wrist need extra right-arm parts and at least 2 extra joints
(`7 -> 8-9+` parts, `6 -> 8+` joints), so it is a Studio change to `StarterCharacter.rbxmx` and
no longer stock R6. Pass 158/159 showed extra motors beside the stock joints were overwritten by
the Animator in a live swing, so the animation path must change too. `BlockyBody` applies a stock
`HumanoidDescription` on every spawn and its swap path builds a stock R6 model with
`CreateHumanoidModelFromDescription` and destroys the old character, so it would drop extra arm
parts/joints; `test_blocky_body.py` pins 7 parts, 6 joints, stock sizes, no R15 parts and forbids
`Motor6D` / `Part` / `.Size` / `.Color` writes, and needs a rewrite. `test_r6_only_rig.py`,
`test_pickaxe_pose_8860.py`, `test_pickaxe_pass333_audit.py`, `test_pickaxe_motor_chain.py`,
`test_pickaxe_ik.py`, `test_pickaxe_upright_grip.py`, `test_pickaxe_grip_swing.py`,
`test_clip_spec.py`, `test_blocky_body.py`, `test_r6_audit_round4.py`, `test_r6_audit_round8.py`,
`test_stance_pose.py` and `test_move_stride.py` pin stock R6 joints/parts and need updates. On
`docs/R6-ACCEPTANCE.md`, row 1 PASS (7 stock parts, no extra blocks) is contradicted; rows 2, 3,
4, 5, 6, 7, 9 and 10 need new wording or a design-change note (new arm parts, stock walk/run,
`Right Arm` grip wording, respawn rebuild). Rows 7 and 10 stay OPEN; the milestone is not closed.
Gain: clip row 7 elbow `-45` and wrist `+10` can bend real joints. Cost: custom arm, BlockyBody
rewrite, many test updates, acceptance sheet rewrite, Studio work and a new Play proof.

Full numbers are in the new section at the end of `docs/PICKAXE-CONTACT-STUDY.md`. No game code
changed. Full suite on rebased origin/main (`d63b8c83`): `Ran 2168 tests in 164.789s`,
`FAILED (failures=2, skipped=247)`; both failures are pre-existing (`test_every_push_posts`
15 older in-window headingless pushes; `test_standing_rules` BOARD-BOOFY.md silence).
`test_project_tree` now passes on origin/main; focused pickaxe pose/audit tests: 8 pass.

## Pass 335: pickaxe chop audit pass 335 - Forge hit audited, swing clock frame 7 and NaN clamp fixed (TEST ONLY)

Repo-side 20-round audit (see `docs/PICKAXE-AUDIT-PASS335.md` and
`scripts/test/test_pickaxe_pass335.py`). No Studio Play ran in this chat; rows 7 and 10 of
`docs/R6-ACCEPTANCE.md` stay OPEN for the laptop Play frames.

**Forge hit verified.** `Shared/PickaxeHit` (called by `PhysicalMining.strike` and
`nearestSeam`): reach 13 to the nearest seam box point (pivot far, face at 13 hits, 13.01
refused), facing dot strictly `> 0.1`, pick level vs seam `Pick` attribute with default 1 and
whole-number clamp, timing from `PickaxeClip` (30 fps, 20 frames, contact frame 7 = 7/30 s),
one hit per gap and one hit per click, refusal texts and locked pose/grip values unchanged,
hit separate from the pick head.

**Two real fixes.** `PickaxeSwing.CLOCK_EPS = 1e-6` on the contact and length comparisons:
accumulating `dt = 1/30` seven times gave `0.2333333333333333 < 7/30`, so contact fired on tick
8 (frame 8 at 30 fps) instead of frame 7, with matching late ticks at 60/90/120 fps and a late
clip end at 90 fps; now contact fires once on frame 7 and the clip ends on frame 20 at
30/60/90/120 fps (144 fps lands on the first frame at/after 7/30). `PickaxeHit.powerOf` now
clamps NaN to 1 with `not (n >= 1)`, matching the old `math.max(1, math.floor(...))` clamp
instead of returning NaN.

**Open debt (recorded, not changed).** Rows 7 and 10 need real Play frames; a fresh server's
first ~0.9 s can refuse the first swing as cooldown (`os.clock()` near zero vs
`lastSwing[player] or 0`); `Config.picks` has only two tier names so `Pick` 3+ refusals read
`better pick`; the contact study main text keeps pre-audit numbers beside the pass 334
corrections; the reach refusal prints `13.0` next to `reach is 13` for a 13.01 refusal.

Full suite on rebased origin/main (`a676bbe4`, keeping both sides of shared docs): `Ran 2415 tests`, 23 failures: 2 known pre-existing (`test_every_push_posts` older headingless pushes, `test_standing_rules` BOARD-BOOFY.md silence) plus 21 upstream regressions from map pass 10 (`7beb725a`) and the Round 12 close (17 map pass 4/5/7/8/9 specs, deploy walker, place contract bare-hands-mine, project tree lookup names, save safety place-only shadow); 14 skipped with `.tools/luau` installed; the upstream `test_day_cycle` CaveLight fix already landed. Focused pass 335: 20 pass; focused pickaxe/related 227 pass.

## Pass 336: Pickaxe audit pass 336 (pickaxe chop audit pass 336) - fresh-server cooldown, eight tier names, 13.01 range refusal, study main text (TEST ONLY)

Owner: pickaxe stream (Buffy), same chat as pass 335. Repo-side audit only, TEST ONLY, no Studio Play
ran in this chat; docs/R6-ACCEPTANCE.md rows 7 and 10 stay OPEN. Started from pass 335's four open
problems and fixed all four with the smallest honest change; pass 337 contact/bloom, locked pose and
grip, movement, RusticShapes.luau, SAVE-LOCK.md, BOARD-BOOFY.md and parked work untouched.

- **Fresh-server cooldown:** PhysicalMining.strike read `lastSwing[player] or 0`, so a fresh server
  near os.clock() 0 refused the first swing as cooldown for the first tool.gap (~0.9 s). It now uses
  `local last = lastSwing[player]` and `if last and now - last < tool.gap then`; first swing at
  0.02 s lands, clock 0 still arms the cooldown (0 is truthy), and a tier refusal sets no clock.
- **Tier names:** Config.picks had only Starter pick and Guild pick. It now names all eight
  PickaxeLadder tiers (Copper, Iron, Gold, Crystal, Obsidian, Uranium Pickaxe); PhysicalMining.strike
  and MiningService.onPrompt add the Iron/Obsidian `an` article; tier 9+ keeps `better pick`.
- **Range refusal precision:** nearestSeam's reach refusal now uses `%.2f`; 13.01 prints 13.01 next
  to `reach is 13`, 13.256 prints 13.26, and 13.00 still lands. Behind/Guild/cooldown texts unchanged.
- **Contact study main text:** now carries the pass 334 corrections: 3.10 raw / 3.03 corrected,
  3.09 proof / 2.984 model, shoulder 0.426 ahead and 0.565 up, plane 2.444, crouch ~2.01, crouch 1.5
  separation 2.80. The pass 334 audit record and pass 337 section stay as written.
- **New problem logged:** MiningService.onPrompt checks `(profile.pick or 1) < need` (saved profile
  level) while PhysicalMining.strike checks the equipped tool tier through PickaxeHit.powerMeets;
  left as recorded for the owner to pick the authoritative gate.

Report: docs/PICKAXE-AUDIT-PASS336.md (20 rounds). Tests: scripts/test/test_pickaxe_pass336.py (20).
Checks: 20 pass 336 tests pass with .tools/luau; pass 335 and pass 7 round 7 pins pass; final
full suite after rebase onto origin/main 8231eeb9: 2631 tests, 43 failures on the raw run (2
stale count-mirror tests passed after sync, leaving 41: test_every_push_posts,
test_standing_rules and 39 map specs under Luau, none pickaxe) and 14 skipped; maintain --check --tests 2631 and proof_ledger --check pass; board heading posted FROM:
BUCK with topic starting `claim holds;`. New problems: rows 7 and 10 OPEN, MiningService
profile-vs-tool tier gate, Config.picks duplicates six ladder names (test guarded), two-decimal
reach text rounds inside 13.005, and 39 map specs failing under Luau on origin/main 8231eeb9.
Final rebase onto b71eea92 (map pass 12, test-only) before push: mirror 2691 tests; focused pass 336/335/pass 7 round 7/count_mirror and maintain/ledger checks pass; full suite not rerun after that test-only rebase.

## Pass 337: Pickaxe audit pass 337 (pickaxe chop audit pass 337) - Config.picks derived, prompt need normalization, adaptive reach text (TEST ONLY)

Owner: pickaxe stream (Buffy), same chat as pass 336. Repo-side audit only, TEST ONLY, no Studio
Play ran in this chat; docs/R6-ACCEPTANCE.md rows 7 and 10 stay OPEN. Started from the pass 336
new problems and fixed the three repo-side ones with the smallest honest change; movement files,
RusticShapes.luau, SAVE-LOCK.md, BOARD-BOOFY.md, parked work, contact pose and Studio untouched.

- **Config.picks derived:** tiers 3-8 now come from PickaxeLadder.rows instead of six duplicated
  string literals; tier 1 Starter pick, tier 2 Guild pick, tier 9 nil -> better pick. Real Config +
  PickaxeLadder test confirms all eight names equal the ladder.
- **Prompt refusal text and normalization:** MiningService.onPrompt now normalizes the raw Pick
  attribute exactly like PhysicalMining.strike (tonumber, not (need >= 1), math.max(1,
  math.floor(need))) and shares Config.picks, the Iron/Obsidian `an` article and `better pick`
  fallback. The gate rule is unchanged: prompt still checks `(profile.pick or 1) < need`; strike
  still checks equipped tier through `PickaxeHit.powerMeets(tierPick, need)`. This is recorded as
  the owner call and this pass does not choose the authoritative gate.
- **Reach text precision:** adaptive decimals start at two and add places only while the printed
  value is not above REACH: 13.01 reads 13.01, 13.256 reads 13.26, 13.004 reads 13.004, 13.0004
  reads 13.0004, and 13.00 still lands. Behind text stays %.1f.
- **Re-verified:** pass 335 swing clock frame 7 at 30/60/90/120/144 fps and NaN clamp; pass 336
  fresh-server first swing, Pick 3+ names/articles and range precision; pass 337 flatAimYaw/faceAim
  and PickaxeJuice flash = false; PickaxeHit reach 13 / facing > 0.1 / level gate / one hit per
  click; locked pose/grip and contact study/Acceptance rows 7 and 10 OPEN.

Report: docs/PICKAXE-AUDIT-PASS337.md (20 rounds). Tests: scripts/test/test_pickaxe_pass337.py (20).
Baseline on rebased bef2a909: 2691 tests, 254.925 s, failures=41, skipped=14 (test_every_push_posts,
test_standing_rules and 39 map specs under .tools/luau; none pickaxe). Focused pass 337: 20 pass.
Final rebase onto 90a1067c (keeping both sides on shared docs, 40 remote commits during the pass;
map spec alignment 1967d5dd fixed 37 of the 39 baseline map failures and c7348dc3 fixed the last
two): full suite 2889 tests in 137.024s with 13 failures (test_every_push_posts, test_standing_rules,
ten stale map specs carried on main by map pass 13 under .tools/luau (pass 4 round10, pass6
round19/20, pass7 round19/2), and movement pass13 round19 because its movement report pins 2809;
movement pass12 round19 now keeps historical 2789 and passes; movement/map docs left untouched for
scope) and 14 skipped; no pickaxe or pass 337 test fails; maintain --check --tests 2889 and
proof_ledger --check pass; board heading posted FROM: BUCK with
topic starting `claim holds;`.
