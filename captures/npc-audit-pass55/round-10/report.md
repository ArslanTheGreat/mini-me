# NPC pass 55 round 10

## Fault
BETA/map TownFolk copies must match and People must wrap waypoint index.

## Fix
Keep both copies identical and entry.index % #entry.waypoints + 1.

TEST ONLY, 0 Studio Play frames.
