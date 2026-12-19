# NPC pass 55 round 14

## Fault
Stale hold can survive when last[player] is already gone.

## Fix
Call the all-hold clear before the previous check.

TEST ONLY, 0 Studio Play frames.
