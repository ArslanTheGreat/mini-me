# NPC pass 55 round 04

## Fault
Walker can stop dead or move twice if resume does not target one valid waypoint.

## Fix
Guard entry.index and call MoveTo(entry.waypoints[idx]) once.

TEST ONLY, 0 Studio Play frames.
