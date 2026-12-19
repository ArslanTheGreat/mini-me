# NPC pass 55 round 06

## Fault
Rest expiry animates one idle frame at the turn point.

## Fix
Call animateWalk with entry.moving == true.

TEST ONLY, 0 Studio Play frames.
