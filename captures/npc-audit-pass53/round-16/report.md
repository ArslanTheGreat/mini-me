# NPC pass 53 round 16

## Fault
Toby's waypoint (4140,770) has floor top y=3.3 on the Brazier top while the other waypoints are at floor y=0, so the loop starts with a hover and drop.

## Fix
Move the Toby loop to flat street floor at z=778..794.

TEST ONLY, 0 Studio Play frames.
