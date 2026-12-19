# NPC pass 55 round 07

## Fault
Turn point must reset rest, stuck and nudge state before resuming.

## Fix
Keep rest nil, counters zero and MoveTo(next waypoint) in the rest branch.

TEST ONLY, 0 Studio Play frames.
