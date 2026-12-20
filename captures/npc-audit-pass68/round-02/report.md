# NPC pass 68 round 02

## Fault
PromptShown handlers use safeConnect; missing service safe and quiet. could fail without the pass 68 safe connection fix.

## Fix
safeConnect prevents nil Connect when ProximityPromptService has no PromptShown.

TEST ONLY, 0 Studio Play frames.
