# NPC pass 59 round 02

## Fault
A denied NPC must wait its turn, not win on call order alone.

## Fix
facingTurnAdmit drops stale heads, enqueues once and returns true only for the queue head.

TEST ONLY, 0 Studio Play frames.
