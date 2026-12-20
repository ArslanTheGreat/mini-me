# NPC pass 64 round 17

## Fault
Guard proof must cover another read-only file on a scratch copy only.

## Fix
Temp copy of Shop passes, one flipped byte fails, restore passes; real sha256 unchanged.

TEST ONLY, 0 Studio Play frames.
