# NPC pass 60 round 11

## Fault
The edge entry condition needed to accept exactly the talk radius and one inside.

## Fix
Enter branch d <= maxDist marks inside and returns true at 10 and 9 studs.

TEST ONLY, 0 Studio Play frames.
