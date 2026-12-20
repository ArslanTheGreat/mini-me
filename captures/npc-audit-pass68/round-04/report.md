# NPC pass 68 round 04

## Fault
InputEnded uses safeConnect; missing service safe and quiet. could fail without the pass 68 safe connection fix.

## Fix
safeConnect prevents nil Connect when UserInputService has no InputEnded.

TEST ONLY, 0 Studio Play frames.
