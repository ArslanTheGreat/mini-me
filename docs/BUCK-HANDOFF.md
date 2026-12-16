# BUCK-HANDOFF - repo-side state for the next model

Updated 2026-12-16 16:10 Chicago (22:10 UTC). Written by buck (Buffy) so another model can pick up at any save point.

## Standing rules
- origin/main is truth. Every work push posts a BOARD-BUFFY.md heading as FROM: BUCK in the same push (scripts/post_heading.py; topic starts "claim holds;" while plans/BOOFY-CLAIM.md exists).
- One Studio owner at a time; never publish; saves go through SAVE-LOCK.md and the gate.
- Never overwrite or delete anything you did not create. Do not touch Boofy's read-only files or parked work (mine, chibis, card art). Movement baseline speeds 18 / 26 are locked.
- Audit target is the owner's MP4s: movement clips 8865 to 8868, pickaxe clip 8860. Tests alone are TEST ONLY; real match needs Studio Play frames beside the clip strips.
- Credentials: working GitHub token in TahaLaptop git credential store; Roblox API key in repo .env works for BETA universe 10783977372 / place 102583151469622 (the .env ids are stale).
- Handoff files: buffy-notes.md (from buffy-notes.pdf), plans/hidden-gems-streams.md, clip-study-sheets-31-frames-pages.pdf.

## Streams as of this update
- Map audit: round 6 DONE, BETA saved v757 (published stays 681). Round 7 lock taken 21:37 UTC (cave/deep-vault walk blocker and mine audit), lock text in SAVE-LOCK.md. Rounds 8 to 20 remain.
- Pickaxe: pass 1 done, pass 2 reached round 20 on main (test only). Real Play chop capture against clip 8860 is running on the laptop (Local Part chat).
- Movement: repo-side Movement Audit Pass 1 chat running (test only); PC Play captures for rounds 16 to 20 against clips 8865 to 8868 running on the laptop (Local Part chat). Runbook: docs/MOVEMENT-PLAY-PROOF.md (if landed).
- Build items landed today: Landing wiring (accdea6), Landing Play proof runbook (9767ed4), pickaxe tier templates (df0a59a), LSP triage doc (d33d45f), LSP cleanup batch 1 (079584d2), handoff in repo (29df925). LSP cleanup batch 2 and Ore Node Config Reconcile were running.
- Open fix: R6 blocky player body. User wants the classic 7-part R6 blocky character with black jacket and pants, no R15-style lego hands or small R15 body. Code already ships stock R6 StarterCharacter and LoadCharacterAppearance=false; suspect BlockyBody copying the player's HumanoidDescription onto the body. Needs a repo fix chat and Studio Play proof.
- Open conflict for owner: sprint lean target. Repo plan says 30 to 35 (measured 31.6 mean / 32 peak PASS); handoff second close read says 18 to 20. Record both, do not pick.

## How to continue
- Check chat status (Freebuff), read BOARD-BUFFY.md top and SAVE-LOCK.md, then start/finish the next item in this order: R6 blocky body fix, movement + pickaxe Play capture results, map round 7, remaining build/cleanup items.
- Save point rule: update this file and the local plan (buck's plans/mini-me.md) before limits or at each good save point.
