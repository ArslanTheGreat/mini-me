# NPC pass 68 round 09

## Fault
GearOpen uses a late getter through safeConnect; no raw nil Connect. could fail without the pass 68 safe connection fix.

## Fix
GearOpen connection retries from a getter and stays quiet when missing.

TEST ONLY, 0 Studio Play frames.
