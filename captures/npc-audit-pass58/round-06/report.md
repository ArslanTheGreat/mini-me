# NPC pass 58 round 06

## Fault
Empty clear changes were ignored by the client queue.

## Fix
queueHintText now calls clearHints when text is empty and only ignores non-strings.

TEST ONLY, 0 Studio Play frames.
