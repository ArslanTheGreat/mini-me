# Hidden Gems work streams (20-round cycles)

Handoff written from `buffy-notes.pdf` section 1 (extracted to `buffy-notes.md` on 2026-12-16), with the
where-we-stand notes and the review findings added from the repo on 2026-12-16.

## 1. The three work streams

Master's order: three separate chats, one per stream.

| stream | what | chat |
| --- | --- | --- |
| Pickaxe 20-round cycle | swing matched to Master's MP4s | desk chat `d0c02c65-6465-41aa-8265-0e35db0f604c` (mini me, cloud) |
| Map pass 5 | plan + rounds 1 and 2 first | build chat `d32c52c7-3d65-4182-979b-59c681beb7aa` (mini me, cloud) |
| Movement | rounds 16 to 20, final check, then more 20-round passes until it matches the MP4s | PC chat `bd05c537-30ca-4afd-8ebb-1484a736bfc5` (mini me, local) |

Start of the streams: 15:40 Chicago on 2026-12-16. At 08:00 on 2026-12-16 both work chats were blocked
by the free-model daily limit and nothing was running.

At the start of its pickaxe turn the desk chat must also: update `BOARD-BUFFY.md` with the three
streams, read Boofy's board, `SAVE-LOCK.md` and the commits since 2026-12-16 03:40, and fold his
information in.

## 2. The 20-round / 20-pass method

Rule from Master:

- The 20-round cycle applies to map, movement and pickaxe.
- Each round is proved with real Studio Play frames compared with Master's MP4 clips.
- The proof goes in the repo.
- A final check runs at the end of the pass.
- After a pass closes, another 20-round pass starts for the next milestone.
- Never stop. Never fake progress. Never touch Boofy's 13 read-only files.

Repo tools that hold this method:

- `docs/PLAY-PROOF-PROTOCOL.md` - one Studio call at a time, one Play pass per proof, 5 frames per clip, `captures/<name>/` with `proof.md` and `proof.json`; a proof that stops on a timeout is "blocked", never PASS.
- `docs/PROOF-LEDGER.md` - the proof rows; `PLAY FRAME`, `PC ONLY` and `TEST ONLY` are kept apart.
- `docs/MAP-AUDIT-PASS5.md` - the pass 5 plan: one fault per round, and no round counts as done from a source read alone.

## 3. Where the work stands (2026-12-16, repo state)

### Pickaxe 20-round cycle

- R6 rebuild audit rounds 1 to 20 are recorded and verified (`docs/R6-REBUILD-AUDIT-20.md`); the R6 milestone was accepted on the 2026-12-16 Play session (`docs/R6-ACCEPTANCE.md`).
- Design change after that session: the pickaxe no longer plays a 3-hit combo on one click. One click plays one hit; repeated clicks go straight down, left diagonal, right diagonal, then straight down again, resetting after about 1 s, on respawn and on re-equip. Acceptance rows 7 and 10 are open for the next Play proof under this rule.
- Blocky look change (`2420d4c`): stock R6 body with the flat catalog shirt and pants. Acceptance rows 2 and 4 wait on Play frames in `captures/blocky-look/`.
- Two pickaxe faults Master reported are written in `buffy-notes.md` section 8: held at the wrong end, and the hand swings backwards. The proof Master wants is one real Play in BETA: held by the shaft with the head up, tap swings down and forward onto a seam, blade tip near the seam face, break counts 3 hits.
- The pickaxe stream itself (20 rounds, swing matched to the MP4s) has not started in the repo yet.

### Map pass 5

- Plan written: `docs/MAP-AUDIT-PASS5.md` (20 one-fault rounds). Status: STARTED, NO ROUND IS DONE.
- Round 1 skipped: it sits in Boofy's read-only `GuidanceHud` and `FieldBag`.
- Round 2 fixed with tests only (`MiningService` bag cap 24, refusal guards, `CuttingHouse.sellAll`), waiting on a Studio Play frame of a full bag and its sell result at 320 px.
- Round 3 is next. Rounds 4 to 20 are PLANNED.
- Separate map audit cycle on Studio (another chat, do not touch its files): round 5 is done and saved as BETA v752, round 6 is in progress.

### Movement

- R6 rebuild rounds 1 to 20 landed; the R6 acceptance Play session passed 10 rows before the design changes above.
- Movement re-measured in Play: sprint lean 31.6 mean / 32 peak, hips ±6, torso ±10, stride separation walk 3.48 / sprint 3.83, walk real speed 17.0, sprint 26.1.
- Still open in the repo: the movement stream's rounds 16 to 20 on the new rig, then the final check, then the next 20-round passes until it matches the MP4s. Knee lift, stride, hip bounce, elbow angle and shoulder swing are not measured against the strip table yet, and the notes flag that the speed does not always hold (`plans/MOVEMENT-CLOSE-READ.md`).

## 4. Unclear or conflicting points found in review

1. **Sprint lean: 32 vs 18-20.**
   - `buffy-notes.pdf` section 4 says the lean is small: run 8 to 12, sprint "no more than about 18 to 20 ... and it does not grow past that. Our 32 degree sprint lean is too much and is not in the reference. Drop it."
   - The repo says the opposite and records it as passing: `plans/MOVEMENT-CLOSE-READ.md` targets a 30-35° sprint lean, `docs/R6-ACCEPTANCE.md` and `BOARD-BUFFY.md` record 31.6 mean / 32 peak as PASS, `MovePose.luau` carries 30 to 35 degrees, and `docs/BLENDER-KNOWLEDGE.md` notes that a 16° sprint lean breaks the fold lesson. This needs one ruling (Master) before the movement stream changes the number.

2. **Direction conflict: keep facing vs turn to move direction.**
   - Section 2 ("Master's movement order, 2026-12-13 04:32"): the body keeps its facing, a strafe or backpedal does not spin the character, and each of the eight directions is a different clip, not the forward walk turned round.
   - Sections 3 and 4 ("Ultimate R6 Movement System" and the second close read): there are NO left, right or backward walk clips; one forward walk clip plus `DirectionalTurn_R6.lua`; "The body turns toward the move direction ... smoothly, over a short blend".
   - The two reads in the same handoff point in opposite directions. Section 3's conclusion (stock walk plus the turn/tilt script) matches the current R6 build; the section 2 order does not.

3. **Missing prompts.**
   - The two prompt documents `clips/prompt1.txt` and `clips/prompt2.txt` have not been read by any build chat and are not in the repo. The notes say they must be read before the next animation pass, and that they are the source of truth together with the MP4s.
   - The reference frame strips (`clips/fine/`) and the 31 clip study sheets were in Buffy's workspace only. `clip-study-sheets-31-frames-pages.pdf` is now in the repo root; the strips and the prompt files are still missing.

4. **R15 vs R6 notes.**
   - The notes mix both rigs: section 2 and section 5 say "On R15 the forward and back swing is on X"; section 7 describes pass 131 forcing default R15 animation ids in `PlayerMoves.luau` and a Blender lane on an R15 rig; sections 3, 4 and 8 describe the R6 system, the R6 turn script and the R6 right-arm pickaxe swing.
   - The repo now ships the stock R6 rule (`docs/BLOCKY-BODY.md`, `docs/R6-ACCEPTANCE.md`), while `hidden-gems/AVATAR-BODIES.md` reads the owner's clips as blocky R15 and says Hidden Gems needs the bend. Which rig the animation pass targets needs one ruling before the movement stream edits pose code.

5. **Also noted.**
   - The notes say a pickaxe break still counts 3 hits. The repo now uses one click = one hit with a three-swing pattern (straight down, left diagonal, right diagonal); rows 7 and 10 of `docs/R6-ACCEPTANCE.md` are open on that rule.
   - The handoff line "mini me lcoal" is a typo for "local" and is kept as written in `buffy-notes.md`.
