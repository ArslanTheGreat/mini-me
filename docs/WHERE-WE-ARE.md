# WHERE WE ARE - 2026-12-17

Day page with the detail: `docs/day/2026-12-16.md` (newest day page).
Quick state: `docs/CURRENT-STATE.md`. Handoff: `docs/BUCK-HANDOFF.md`.
Numbers source: `docs/ECONOMY-FINDING.md`.
Suite number: **2168 tests** in this repo is the real one; README and the feed mirror 2168.
A green suite in another clone may not match; run `python3 -m unittest discover -s scripts/test` on current `main`.
Known pre-existing reds: the heading test on 15 headingless pushes, and `BOARD-BOOFY.md` silent.

**Version fact:** BETA saved **v778** at 01:39 UTC on 2026-12-17 (map audit round 11); published stays **v681** at 2026-12-15 19:01 UTC. Round 12 is running now; v778 is not published.

## Live: BETA saved v778, published v681

- BETA **v778** is saved (map audit round 11, 01:39 UTC). Rounds 7 to 11 saved **v770, v772, v775, v777, v778**. Published stays **v681** (2026-12-15 19:01 UTC); v778 is not published.
- Round 11 Play on v778: 1,009 lights (934 on), 31,794 BaseParts, 52/52 seam prompts ready, dark samples 0 in Sunlit, Waterfall and Plaza. DataStore is blocked in Studio, so a real leave-save is not tested.
- `docs/SAVE-ACKS.md` still has newest BETA row **v757**; SAVE-ACK rows for v770 to v778 wait on Studio confirmation.
- Hollow Lanterns saved **v95** (round 2 DONE); round 3 running. Lost Meridian saved **v85** (round 2 DONE); round 3 running.
- `SAVE-LOCK.md` is held by PARTNER (Buffy) since 01:39 UTC for BETA map audit round 12. Rounds 13 to 20 remain.

## Running now

- Studio, BETA place 102583151469622: map audit **round 12** (end-to-end gameplay Play pass). Rounds 13 to 20 remain.
- Studio, Hollow Lanterns 107283362385679: map audit **round 3**. Lost Meridian 86033568702773: map audit **round 3**.
- Laptop Studio (Local Part): the real Play pass waits on the Studio lock; a check runs every 15 minutes. Runbooks ready: `docs/MOVEMENT-PLAY-PROOF-R2.md` (movement passes 2 to 4, 11 shots) and `docs/PICKAXE-TIERS-PLAY-RUNBOOK.md` (five hand meshes and one tier 2 buy proof).
- Cloud: of the jobs named in the 01:40 handoff, map pass 8 (`180ace49`), the Luau harness fix (`c693f2be`) and the project tree fix (`dac1c6f8`) have landed. Movement Audit Pass 5 has no landed commit.

## Three streams

### Movement

- Passes 2 to 4 landed in repo (TEST ONLY): pass 2 `7ad278c3`, direction wiring `393c3c51`, pass 3 `5d907a85`, pass 4 `3a42cddd` (20 rounds, `flatYaw` fix so a straight-down or straight-up camera still gives a camera-relative heading). Locked baseline walk 18 / sprint 26 is unchanged.
- Movement pass 5 has not landed.
- R6 rows 5 and 6 PASS predate gait commits `4bbdcfc7`, `7ad278c3` and `393c3c51`; a fresh Play re-measure is owed. The old Play proof `captures/movement-r6/proof.md` failed: planted share 0.205 walk / 0.194 sprint against 0.70.

### Pickaxe

- Passes 331 to 333 landed (TEST ONLY, 0 real Play frames): 331 `cdf8bb39` / `d089e95a`; 332 `fbddf08a` / `8d25e0e8`; 333 `7db64881`, rounds `6222113c`..`0f24863b`, final `8d114e57`.
- Pass 334 contact study `c26b2204` (`docs/PICKAXE-CONTACT-STUDY.md`): stock R6 cannot reach clip 8860 row 7 with locked values; the closest legal pose is the shipped pass 332 pose. R6 rows 7 and 10 stay OPEN.
- Owner decided to use The Forge style stat-driven hit: the swing is visual only; the hit is decided by power vs ore need, one hit at contact frame 7, in range.
- Tier Play runbook added `bded0f77` (`docs/PICKAXE-TIERS-PLAY-RUNBOOK.md`); placing the five owned hand MeshParts and one real Play tier 2 buy proof are owed.

### Map

- BETA map audit: rounds 1 to 11 DONE (saved v770 to v778); round 12 running; rounds 13 to 20 remain.
- Repo-side map passes 7 and 8 are TEST ONLY with 0 real Play frames: pass 7 plan `160e44c9`, rounds `118ae517`, final QC `2226e742`; pass 8 plan and round 1 `65c26523`, rounds `180ace49`.
- Map pass 9 has **not** landed on `origin/main`; pass 8 ends with a carry list for pass 9.
- Hollow Lanterns and Lost Meridian round 2 are DONE (saved v95 / v85); round 3 is running on both.

## Other repo facts

- **LSP:** findings went from **276 to 3** with the sourcemap (Batch 7 `62a14d01`). The 3 left: `Shop` Outfitters require (live-only, absent from repo, open item `b54a0ad5`), `MineLifeClient` Tween?, and `PhotoModeClient` watchedGui.
- **R6 acceptance:** **6 PASS** (rows 1, 3, 5, 6, 8, 9) and **4 OPEN** (rows 2, 4, 7, 10); milestone NOT closed. Sheet and proof ledger aligned (`dc4f2f65`, `1ae92f14`).
- **Live girls:** audit `a2f80096`, raw read `9617c8d2`, 50-girl table `e17cb7fd` (`docs/GIRLS-MINING-TABLE.md`): 50 live girls (43 repo + 7 live-only) and 4 first-ability name diffs. Repo `Roster.luau` fix landed 2026-12-17 (50 girls with `.mining`, 100 abilities, TEST ONLY; live Studio Play still needed); plan `ba94a5e7` (`docs/LIVE-MINING-WIRING-PLAN.md`).

## Open owner calls

- **Sprint lean number:** clips support 18-20 sprint / 8-12 run; our rig's Play read is 31.6 mean / 32 peak; `MovePose.luau` still carries the old target (`docs/SPRINT-LEAN-CONFLICT.md`). Owner must pick.
- **Live mining wiring fix go:** plan is ready; owner has not said go.
- **Boofy ability authorship:** unconfirmed; only one comment mention in live `PlayerMoves` line 709.
- **15 headingless commits excused?** `docs/HEADING-TEST-NOTE.md`: 15 work commits from 2026-12-16 07:10 to 2026-12-17 01:39 UTC fall inside the rule window and carry no `BOARD-BUFFY.md` heading. The test stays red; only the owner can add an `EXCUSED` entry.
- **Live-only girls:** whether the 7 live-only girls move into repo `Roster.luau` is the owner's call.

## Real Play proof still owed

- R6 rows 2 and 4 under the shipped blocky look (`d27cc07a`), and rows 7 and 10 for the pickaxe: real Play frames.
- Fresh gait Play re-measure for R6 rows 5 and 6, plus the movement R2 runbook shots (planted share 0.70, contact split, sole, cadence, vertical camera, sprint 26 held 8 s).
- Pickaxe clip 8860 contact frames and the one-hit three-swing pattern; five hand MeshParts placed and one real Play tier 2 buy proof.
- Map audit pass 7 and pass 8 real Play frames (0 so far); BETA rounds 12 to 20; HL and LM round 3.
- BETA v770 to v778 SAVE-ACK rows and a day-page refresh after Studio confirmation; the 7 live-only girl names (raw roster dump file not found on the laptop).
- Chibis, card art and the mine stay parked until the owner unparkes them or sends the new card images.
