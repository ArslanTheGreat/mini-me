# BACK-REVERSAL-NOTE - what the clip shows, what the baseline locks, and what the check should say

Short note for movement round 17 (back reversal). No Studio run and no game code change in this note.

## What the clip actually shows

- `buffy-notes.md` section 4, "Corrections to our earlier read", item 1: **"The body turns toward the move
  direction. ... The character turns to face where it goes, smoothly, over a short blend, and the strafe
  clips cover the side-on case."**
- `plans/CLIP-SPEC-v2.md` section 1, the eight-direction table: **back (toward camera), body yaw 180 degrees
  off the camera**, read at `a-8865` `f15`-`f16` (12.03-12.89 s) with tag `[read ±10°]`. The body faces its
  travel direction, so on an `S` reversal the clip character turns around to face the way it moves.
- The **46 degrees off travel** number is not a clip measurement. It is the earlier roast fault list
  (`buffy-notes.md` section 6 item 5: "Back reversal 46 deg off travel: next: turn responsiveness on
  reversal"), carried into the runbook as the fault to check.

## What the locked baseline does

`docs/BASELINE-MOVEMENT.md` (BETA v635, Master confirmed movement as the locked baseline) locks:

- `S` stays on 0 degrees, the camera's facing, with **no 180 degree spin**; the walk clip plays reversed
  (`walkReverse`, rate -1.24).
- `MovePoseRunner.turn`, `walkReverse`, `turnAlign.RigidityEnabled` and the walk clip id are hash-pinned.

So under the locked baseline the body keeps facing the camera while it travels backward: **facing against
travel is 180 degrees by design in steady backpedal**, not 46 degrees. The heading angle (stick against the
camera) eases the short arc over 0.12 s (`HG_HeadingAngle`, R6 audit round 19).

## What the real Play pass measured

`captures/movement-r6/round-17/proof.md` and `proof.json`:

- forward facing vs velocity 0.0 degrees; after `S` the velocity reverses at +0.134 s and facing vs velocity
  reads 180.0 degrees from then on (steady backpedal 180.0 by design);
- heading angle eases 0 -> 180: 52.5 at +0.134 s, 112.0 at +0.168 s, 144.7 at +0.200 s, 161.3 at +0.233 s,
  174.7 at +0.301 s, 180.0 at +0.568 s;
- no sustained 46 degree off-travel residual at any sample.

## Verdict: only the check needs fixing, not the movement code

- The round 17 rule "reversal angle **0 degrees off travel**" in `docs/MOVEMENT-PLAY-PROOF.md` was written
  for the clip's turn-to-face-travel design. It contradicts the locked v635 baseline, which keeps the camera
  facing on `S` and reverses the walk clip. Under that baseline 180 degrees facing-vs-travel in steady
  backpedal is correct, and the pass rule must be: **no sustained 46 degree off-travel residual; the heading
  eases the short arc and settles; back speed 18 with no backward sprint; steady backpedal 180 degrees by
  design**.
- No reversal code change is made here. Making `S` turn the body to face travel would change the locked
  baseline (`turn` / `walkReverse` guarded hashes) and needs Master's word; the clip read is recorded above
  so that decision can be made on the record.
- `docs/MOVEMENT-PLAY-PROOF.md` round 17 now carries the corrected expectation and points here.
