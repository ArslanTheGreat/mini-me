# NPC pass 59 round 14

## Fault
The queue must survive a valid zone change and cancel clean on a wrong zone without two banners.

## Fix
Model and source check prove valid zone keeps rest of queue, wrong zone clears queue and token, single banner.

TEST ONLY, 0 Studio Play frames.
