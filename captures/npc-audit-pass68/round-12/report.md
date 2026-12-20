# NPC pass 68 round 12

## Fault
CurrentCamera and ViewportSize use safeConnect; old camera pin lines kept. could fail without the pass 68 safe connection fix.

## Fix
Camera and workspace property signals go through safeConnect.

TEST ONLY, 0 Studio Play frames.
