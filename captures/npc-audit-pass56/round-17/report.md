# NPC pass 56 round 17

## Fault
Walker can pause forever when a player stands on its target.

## Fix
Count playerWait while target busy; after 1.2 s advance waypoint and MoveTo next.

TEST ONLY, 0 Studio Play frames.
