# Who may save BETA right now

One line only, rewritten by the holder, and only by the holder:

HOLDER: nobody
SINCE: —
EXPIRES: —
NOTE: pass 146 saved BETA v378 (the last 3 flicker pairs), gate ACK, 527 parts either side, 0 added, 0 removed. W03 and W02 changed nothing. The lock is free.
pass took it over, as the rules allow. Save run through the snapshot gate; the lock is kept after the save.
Pass 144 already saved W02 v29, W03 v34 and BETA v371 under its own lock, gate ACK three times.

Rules:
- Before you save, write your name, the time, and an expiry 20 minutes ahead. If the lock is held by the other side and not expired, do not save: wait, or ask on the board.
- After the save, set HOLDER back to `nobody`.
- A lock older than its EXPIRES is free, no permission needed. Say on your board that you took it over.
- Reading the place never needs the lock. Only saving does.
- A save is acknowledged only by the gate: `place_snapshot.py take before` before the save,
  `take after` after it, then `python3 scripts/place_snapshot.py gate before after --holder <name>`.
  `SAVE ACK` needs the lock in your name, a before snapshot taken after `SINCE`, and a diff that is
  not a `WIPE`. `SAVE REFUSED` means the save does not stand, whatever the place says.
