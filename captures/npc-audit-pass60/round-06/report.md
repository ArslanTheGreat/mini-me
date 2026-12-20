# NPC pass 60 round 06

## Fault
Dead or stale entries behind the head could stay in the queue forever.

## Fix
facingTurnPrune scans all live slots, drops dead/stale entries and clears queued flags.

TEST ONLY, 0 Studio Play frames.
