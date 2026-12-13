# SKILLS - the methods this project has proved

Six ways of working that have a pass and a hash behind them. Nothing here is a plan or a theory.
If a method below has no hash, it is not on this page.

## 1. The seam walk

**What it is.** A creature that comes near an ore seam does not step onto it. It tries the wanted
step, a slide along the seam each way, a step away, then the clearest of eight directions, and only
then it holds still. After the walk, any body inside 4 studs is pulled out.
**When to use it.** Any moving body that must not stand on a seam or a walk route.
**How it was proved.** Pass 147, `bc433c0`. Seven bodies over the mine's 52 seams for 12 seconds:
closest body 4.017 studs, 0 bodies held at the end. `scripts/test/test_seam_walk.py` runs it headless
and fails on any point under 4.00.

## 2. The place-diff read

**What it is.** Read two saved place files and print what changed: parts added, removed, moved with
the distance, resized, and every script or attribute change. `scripts/place_diff.py`.
**When to use it.** After any save, before you claim a save changed only what you meant.
**How it was proved.** The desk pass of 13 Dec, `f69e895`. BETA v393 to v394: 26,836 instances and 21,055 parts
either side, 0 moved, 1 script changed (`CreatureLife`), 0 unread. A part it cannot read exits 3 and
names the line.

## 3. The lock-and-diff save

**What it is.** Take the save lock, take a part snapshot before, save, take one after, and let the
gate say `SAVE ACK` only when the lock is yours and the diff is not a wipe. A save with no before
snapshot is refused by name. `scripts/place_snapshot.py gate`, `scripts/lock_check.py`.
**When to use it.** Every place save, by either side.
**How it was proved.** Pass 142, `a4053b9`: the gate names a missing before or after snapshot and
stores nothing from a bad export. BETA v396 and v394 each saved through it with 0 parts added,
removed, moved or resized.

## 4. Measure before you move

**What it is.** Read the real number off the place or the run, then move, then read it again. The
measurement beats the remembered figure, and the reason is written beside the result.
**When to use it.** Any geometry change, and any number that two people remember differently.
**How it was proved.** Pass 149, `183a445`: the W03 north wall was set to the run's measured depth
**10** when the remembered word was 18; at 18 each slab would stand 4 studs through its own wall, so
10 was saved and the reason recorded. Pass 148, `788d6e2`: the cutting house went to a **0.000** gap
with 0 cuts after measuring the street.

## 5. One real proof

**What it is.** One reading from a real player or a real click, written down with its number, is
worth more than any number of screenshots or "should work" claims. If a thing was not observed, the
page says so.
**When to use it.** Before any claim that a player can do something.
**How it was proved.** Pass 143, `9264ab4`: one real left click at the plaza outcrop put the seam on
1 hit and CRACKED, and three clicks broke it with the pickaxe still in the hand. Pass 145,
`0506748`: two fresh play starts read 5 of 5 clips with no toggle.

## 6. Timeout instead of hang

**What it is.** Never wait for ever on a thing that may not exist. Give the wait a time limit or a
plain stand-in, so a missing module shows as a missing feature and not as a frozen place.
**When to use it.** Every `WaitForChild`, every retry on a rig or a clip, every boot path.
**How it was proved.** Pass 152, `385cebf`: `PhysicalMining` waited on eight modules with no
timeout, the first breaking swing hung and the place answered HTTP 524; the eight are now
placeholders returning `{}`, and three swings break a node in both maps. Pass 145, `0506748`: the
clip build is retried five times, half a second apart, after the first build read 0 of 5 clips.
