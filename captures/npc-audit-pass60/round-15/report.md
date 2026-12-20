# NPC pass 60 round 15

## Fault
The click talk route used raw linesFor output without placeholder filtering.

## Fix
clickSpeak calls sanitizeTalkLines after the existing fallback.

TEST ONLY, 0 Studio Play frames.
