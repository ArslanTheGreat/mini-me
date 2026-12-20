# NPC pass 60 round 08

## Fault
A held press could stay pending after the player walked out of range.

## Fix
applyPendingTalkPress clears pending and returns false before InputHoldBegin.

TEST ONLY, 0 Studio Play frames.
