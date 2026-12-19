# NPC pass 57 round 19

## Fault
Malformed vectors or raycast errors must not throw.

## Fix
Vector finite guard, short direction guard and pcall wrapper around raycast.

TEST ONLY, 0 Studio Play frames.
