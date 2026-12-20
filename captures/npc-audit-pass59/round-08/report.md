# NPC pass 59 round 08

## Fault
The held intent must fire when cooldown ends, not be dropped.

## Fix
applyPendingTalkPress checks expiry, range and enabled state, then InputHoldBegin and InputHoldEnd.

TEST ONLY, 0 Studio Play frames.
