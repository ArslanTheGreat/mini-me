# NPC pass 60 round 03

## Fault
A dead walker removed in Heartbeat could keep a stale queue entry.

## Fix
Dead walker drops its facing turn; exact old cleanup line remains.

TEST ONLY, 0 Studio Play frames.
