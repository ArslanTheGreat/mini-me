# PROOF-CONTRACT - the jobs that landed, and what each one measured

The place contract (`docs/PLACE-CONTRACT.md`) holds numbers the code must keep. This file holds a
different thing: jobs that **landed and were measured in Play**, with the reading, the commit that
holds the code, and the part that is still unproven. A row is here only when the measurement exists.
A job with no number stays in its queue, not in this table.

`scripts/test/test_proof_contract.py` reads this table and fails when a row's commit is not in this
repo, when a row has no measurement, or when the "does not prove" cell is empty. A row whose commit
cannot be opened is a claim with no code behind it.

## Rows

| id | job | measured | commit | does not prove |
| --- | --- | --- | --- | --- |
| arm-carries-swing | The arm swings; the grip weld stays at rest | `RightShoulder` is an `AnimationConstraint`, and the arc is written in `PreSimulation`. At -70 deg the hand lifted from y **-0.954** to **+0.549** in torso space. The same write moved the hand **0.000** from `RenderStepped` or `Heartbeat`. Ten swings: hand 0.806 before and after, drift 0.493 deg, windup 74.08 deg, contact 84.03 deg | `6ce1848` | That the pickaxe reads in the hand. The weld is held at rest so the tool cannot float, and a still with the tool in frame is still missing |
| creature-walk | Six of the seven creatures walk | One Play, 3.0 s after boot: beetle 5.20 studs, moths 2.48 / 4.51 / 6.37, bats 13.68 each, lion 0.02. `HG_Walk` agreed with the model's own move | `53201eb` | A ceiling path. The bat and the moth keep their spawn height, so they glide at head height |
| lion-walk | The lion walks and calls | A `RootDrive` Motor6D in place of the animated `Root` joint, `EvaluateStateMachine` off, only the root written: **18.00 studs of path, 3.48 net, 0 of 30 still ticks, `HG_Walk` +18.00**. One `Sound` per creature, played only when `not IsPlaying`; `HG_Calls` counts it | `6efe6ba` | A leg animation. The root slides and the joints follow; the legs do not step. The call is one built-in sound for every kind, not a call per kind |
| lantern-up-first | A hanging lamp hangs from its hanger, and a standing lamp stands on its floor | The float rule now casts up first. On W03 three `LanternHang_*` chains grow to their ceiling at gaps **0.00**; 22 standing lanterns were set down on W03 and 7 on W02; **128 parts were lifted 0.02** in the saved place. The next pass (`533763f`) lifted the 9 flicker pairs that were left, and the flicker test now finds 3. Saved W02 v29, W03 v34 then v35, BETA v371 then v373, with a `SAVE ACK` each time | `7eccaf7` | The 10 W03 architraves, refused because the rule cannot reach them, and the 4 cutting-house seams nudged 0.02 in Play only, so the place does not hold them yet |
| movement-proven | Movement is proven at walk 18 and sprint 26 | Pass 192 read steady speed at 18 and 26 studs. Pass 196 held 26 studs, with foot slide ratios **run 0.95** and **walk 0.97**, idle shoulder **-86** and elbow **17**, and saved with a before-snapshot and a SAFE diff | `e619bc9` | Crouch, crawl, footsteps, jump and fall and the bank 4/7 have no reading in this commit; only walk 18 and sprint 26 with foot slide are measured |
| pickaxe-swing-proven | The pickaxe swing is proven, with the retimed clip | The clip is **20 frames at 30 fps**, contact at **frame 7 = 0.2333 s** (`PickaxeClip` vs the plan P3 row). `7c78295` makes the seam strike bind its own Swing remote, prints one line on every refusal, and ends every swing in the stand it started in | `7c78295` | A still of the tool in the hand and a swing on the new shorter R6 arc (`PITCH_CAP_DEG = 95`, not in this repo) have no capture here yet |
| seams-finder | The new `Seams` finder replaces the old `BETA_Nodes` lookups | Board record at `ef97d9e`: **0** lines of the finder are in this repo yet; the build chat's pass records that contact lands on the real seams and no map part or ore is moved | `ef97d9e` | The finder's code and any Play reading: the build chat has not pushed a commit for it, so this row stands on the board record only |
| board-answers | Boofy's five open questions are answered on both boards | Grade I pays **1** fragment and grade II pays **2**; duplicate ore triggers take the higher value; jump and fall clips are yes; draw calls come from the phone overlay; the play window is **720 x 1280** portrait; the push check is scoped from **2026-12-14 21:40** | `ef97d9e` | No game code changed in that commit: the jump/fall runner edit, the fragment payout table and the phone draw-call numbers still sit with the build chat and Boofy |
| wind-v666 | The heavier sprint wind | 32 streaks, speed 42-58, life 0.42-0.58 s, and a +4° field-of-view push that eases back. Studio reading | `9695ad5` | Build-chat commit, not in this repo. Studio numbers only; no phone frame, so the real frame cost and the phone feel are unproven |
| landing-mark-v666 | The new landing mark | 5.34-stud indentation ring plus 16 pooled Slate chunks, 8 thrown per landing, all anchored, non-colliding, no query, faded to zero. Studio reading | `9695ad5` | Build-chat commit, not in this repo. Studio numbers only; no phone frame, so the phone look and the real frame cost are unproven |
| sprint-arm-v666 | The sprint arm overlay | Extra 23-26° of shoulder swing, with walk near baseline. Studio reading | `9695ad5` | Build-chat commit, not in this repo. Studio numbers only; no phone frame, so the phone read and the real frame cost are unproven |

## Why the last one is not here

The pickaxe file from grab3d.com is a **source**, not a landed job: nothing has been imported into
Studio, so there is no number to measure in the place. It is recorded, with its licence and its
triangle count, in `docs/ASSET-REGISTER.md`. It moves into this table on the pass that grips it and
measures it in Play.

## What a row needs

1. A reading from the real place, in Play, or from the code that runs it - not a rig and not a mock.
2. The commit that holds the code the reading was taken on.
3. The part that is still unproven, in plain words. A row with nothing in that cell is not honest.
