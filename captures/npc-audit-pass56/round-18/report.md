# NPC pass 56 round 18

## Fault
Walker can rest inside a player already on the arrival spot.

## Fix
If playerAtPoint(target, 2.5) at arrival, move on at once without rest.

TEST ONLY, 0 Studio Play frames.
