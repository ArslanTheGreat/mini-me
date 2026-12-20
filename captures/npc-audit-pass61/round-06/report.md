# NPC pass 61 round 06

## Fault
Talk open and close had no explicit ride snapshot guard.

## Fix
Added RIDE_ATTRIBUTES, captureRideState and restoreRideState.

TEST ONLY, 0 Studio Play frames.
