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
  move this rig. The client still reports `HG_SwingSource = "authored keys, 5 of them, frame 7"` on a click, so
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
| frame 7 contact | +1.40 ahead, +0.41 up | +2.23 ahead, +0.44 up |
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
