# NPC pass 60 round 01

## Fault
The facing queue had no dense cleanup, single entry removal, clear or global prune helper.

## Fix
Added compact, remove, clear and prune helpers; BETA and map copies equal.

TEST ONLY, 0 Studio Play frames.
