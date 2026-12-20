# NPC pass 59 round 12

## Fault
A wrong zone must clear the queue; a valid zone must leave it alone.

## Fix
onHintZoneChanged calls clearHint only when hintZoneAllowed is false; watchHintZone binds both attributes.

TEST ONLY, 0 Studio Play frames.
