# NPC pass 56 round 14

## Fault
Per-frame watch loop zeroed WalkSpeed again while riding.

## Fix
Watch loop skips save and zero while ridingNow is true.

TEST ONLY, 0 Studio Play frames.
