# NPC pass 62 round 15

## Fault
TalkBox must not cancel a ride or write its speed directly.

## Fix
No direct HG_Ride/HG_RideSpeed writes in TalkBox; talkRideSnap restore present.

TEST ONLY, 0 Studio Play frames.
