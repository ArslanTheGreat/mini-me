# MOVEMENT-UPGRADE - angled stride, hips and follow-through

Spec only. No game code. Item 12. Master's words: "Angled & Dynamic Stride: the legs reach out at wider angles, kick higher on strides/sprints, and angle outward or inward depending on direction and momentum. Torso & Hip Coupling: the torso leans forward during sprints and shifts/rotates with the movement. Momentum & Follow-Through: the limbs don't snap or reverse abruptly like a sine-wave cycle; they build up momentum, extend further at full stride, and settle more gradually when stopping or changing pace."

## 1. Today

- `MoveClip.CYCLE`: walk **24 frames** at 30 fps (0.80 s); run **18 frames** at 30 fps (0.60 s).
- Walk: hip **±14°**, knee 18°, ankle 6°, arm swing **18°** on shoulder Z, drop 58°, elbow 70°, lean **4°**, bounce 0.10 studs. On a 2.0-stud leg, reach is **0.48 studs** per leg and 0.97 studs foot split.
- Sprint (run): hip **±34°**, knee 55°, ankle 10°, arm swing **32°** on shoulder Z, drop 58°, elbow 70°, lean **10°**, bounce 0.17 + flight 0.30 studs. Reach is **1.12 studs** per leg and 2.24 studs split.
- `MoveClip.pose`: hip and shoulder swing are plain `s = sin(2πp)`; knee and ankle are half-wave `max(0, sin(2πp ∓ π/2))`; bounce is `|cos|`. No ease-in, ease-out, overshoot or stop settle. `MovePose` has `SWING = 0`, direction bank/waist up to ±8°/±10°, speed lean 0/9/32, and eases 0.18/0.14/0.10/0.45 s, but `MovePoseRunner` zeroes `outLean` and `outBank` for walk/run and writes `MoveClip.pose`; the moving cycle is plain MoveClip.

## 2. Angled stride

- **Hip swing:** walk **±14° -> ±30°** (+16°); sprint **±34° -> ±44°** (+10°). Reach becomes **1.00 studs** per leg / 2.00 split at walk, **1.39 / 2.78** at sprint; 5% overshoot gives **±46.2°** at the peak.
- **Knee and ankle reach:** walk knee 18° -> **64°**, ankle 6° -> **14°**; sprint knee 55° -> **78°**, ankle 10° -> **22°**. See section 5 for the R6 fake.
- **Angle rule:** let `lat = dot(moveDir, right)` in [-1, 1] and `q = clamp(speed / 26, 0, 1)`. Then `A = 18° * lat * q`. Add `+A` to the leading hip Z (outward) and `-A` to the trailing hip Z (inward). `A` is 0 moving straight forward or back or at rest; it is **12.5°** at walk 18 and **18°** at sprint 26 in a full sideways move, flips sign with direction, and scales with momentum `q`.
- **Arms:** shoulder X swings **±28°** walk and **±40°** sprint, opposite signs left and right; shoulder Z swing drops to 0.

## 3. Torso and hips

- **Forward lean:** walk **4° -> 6°**; sprint **10° -> 16°**. `Neck` takes `-lean`, so the head stays level.
- **Torso against hips:** **±8° per step**: Root Y +8° at left contact and -8° at right contact; the hips counter-rotate -8°/+8° so the legs stay on the travel line.
- **Does not touch:** the locked camera (no read or write), camera roll/bank, the FOV kick (`MovePose.FOV` 70 -> 78 over 0.4 s), or walk 18 / sprint 26.

## 4. Momentum and follow-through

- **Phase stays fixed:** `p = (p + dt / CYCLE[clipState]) % 1`, so walk stays 24 frames at 30 fps and run 18 frames. No frame rate change.
- **NEEDS MASTER'S EYES BEFORE SHIP - ease in and out (walk risk):** warp the phase with `u = p + 0.029 * sin(4πp)`; this slows near full stride and speeds through contact. Use `s = sin(2πu) * (1 + 0.05 * abs(sin(2πu))^3)` for the swing, giving **5% overshoot** at full stride.
- **Pace change:** ease the phase rate between walk and run over **0.15 s** when the speed crosses 19 studs/s, so the limbs do not jump.
- **Stop settle:** freeze `p` at the stop frame and scale the swing amplitude by `(1 - t / 0.20)^2` over **0.20 s**, with one 5% overshoot past rest; idle takes over at 0.20 s. Walk and run hips, knees, shoulders and lean all use this curve.

## 5. Limits (R6)

- R6 has only Root, Neck, LeftHip/RightHip and LeftShoulder/RightShoulder. `MoveClip` knee, ankle and elbow rows are skipped; there is no knee, ankle or elbow joint.
- **Cost:** no bent knee for a high kick, no heel/ankle roll, no folded elbow. Legs stay straight from hip to foot; arms stay straight at drop 58°.
- **Fake reach:** hip X carries the whole step (30°/44°); root Y bounce sells the knee lift (walk 0.14, sprint 0.52 studs); hip Z `A` sells outward/inward ankle reach; root lean and shoulder X swing sell the torso and arm drive. Add no joints or parts.
- **Locked-walk risk (NEEDS MASTER'S EYES BEFORE SHIP):** the change most likely to break the locked walk is the eased walk phase curve. Do not touch `MovePoseRunner.turn`, `walkReverse`, `turnAlign.RigidityEnabled` or the walk clip id.

## 6. Proof

- Three frames at the same phase as Master's clips: **contact** (`p = 0.0/0.5`), **full stride** (`p = 0.25/0.75`), and **stop** (0.20 s after stopping).
- Print `HG_HipSwing=30/44`, `HG_FootReach=1.00/1.39`, `HG_HipZ=12.5/18`, `HG_Lean=6/16`, `HG_Twist=±8`, `HG_Settle=0.20`, `HG_CycleFrames=24/18`, and clean Output.
- Keep the three frames and the print in the repo.
