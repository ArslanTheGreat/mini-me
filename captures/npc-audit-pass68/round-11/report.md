# NPC pass 68 round 11

## Fault
Open remote, prompt ancestry and Enabled use safeConnect; no raw nil Connect. could fail without the pass 68 safe connection fix.

## Fix
Open remote and prompt child signals go through safeConnect.

TEST ONLY, 0 Studio Play frames.
