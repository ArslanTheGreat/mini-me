# NPC pass 57 round 14

## Fault
Q_NpcHint change must reach the hint queue.

## Fix
AttributeChangedSignal appends distinct nonempty hint text and starts the next show.

TEST ONLY, 0 Studio Play frames.
