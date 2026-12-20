# NPC pass 68 round 07

## Fault
DW_Shards and BETA_TravelNote use safeConnect; missing method safe and quiet. could fail without the pass 68 safe connection fix.

## Fix
safeConnect prevents nil method Connect on player attributes.

TEST ONLY, 0 Studio Play frames.
