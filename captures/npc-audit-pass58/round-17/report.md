# NPC pass 58 round 17

## Fault
Repeated calls within the interval must avoid a new workspace raycast.

## Fix
facingBlocked checks cached time, target and result before workspace:Raycast and stores new cache fields.

TEST ONLY, 0 Studio Play frames.
