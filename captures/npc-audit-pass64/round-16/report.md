# NPC pass 64 round 16

## Fault
Hash guard must bite on a scratch copy without touching the real read-only file.

## Fix
Temp copy of HudLayout passes, one flipped byte fails the guard for that path, restore passes; real sha256 unchanged.

TEST ONLY, 0 Studio Play frames.
