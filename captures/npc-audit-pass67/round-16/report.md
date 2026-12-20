# NPC pass 67 round 16

## Fault
Source pins for travelWaitActive, HG_TravelLine TextLabel and Wait text match. could fail without the pass 67 gate.

## Fix
travelWaitActive reads live HG_TravelLine wait text in DeepWellClient.

TEST ONLY, 0 Studio Play frames.
