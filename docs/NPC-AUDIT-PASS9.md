# NPC audit - pass 9 on the v794 baseline (2026-12-18, BUCK)

**Status: IN PROGRESS - TEST ONLY, 0 Studio Play frames.** No save, no publish.
`SAVE-LOCK.md` read only, never edited. Pass 9 keeps R6 only, joint C0 only, never
`Right Shoulder.Transform`, no R15, no Boofy read-only file edit and no other lane edit.
Proof rows below are added per round; Studio Play stays owed on TahaLaptop.

## Rounds

## Round 1 - People.build keeps the caller cfg

- **Fault / gap:** People.build rewrote the caller's cfg table (`cfg.id = idText`, `cfg.accent = nil`, `cfg.hair = nil` and the fallback writes), so a shared folk config lost its original id and face colours after one build. Fix: keep trimmed id, accent and hair in locals; use idText for model name, PersonId and PersonName and resolved accent/hair in faceOn.
- **Test:** `scripts/test/test_npc_pass9_round01.py` failed first on old source, then passed; focused checks green.
- **Proof:** TEST ONLY, 0 Studio Play frames. Commit `70d8abef`.

<!-- NEXT-ROUND -->
