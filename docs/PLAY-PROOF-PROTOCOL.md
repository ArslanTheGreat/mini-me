# PLAY-PROOF-PROTOCOL - fast, reliable Play proof

The fast, reliable way to prove a change in Play, learned from the 2026-12-16 Studio stalls.
Read this before a Play proof. Every chat follows it.

## Rules

1. **One Studio call at a time.** Wait for the reply before you send the next call. Do not queue calls or run calls in parallel.
2. **One Play pass per proof.** Test one change in one Play pass. Do not start a second pass to hunt for better frames; capture the proof frames in the one pass.
3. **Pull only 5 frames per clip.** Pick the five that show the claim: start, early motion, contact or key moment, late motion, rest or after. Name each file `f01-<what>.jpg` to `f05-<what>.jpg`.
4. **Stop and report "Studio not answering" after two timeouts instead of retrying.** A first timeout gets at most one more single call. If that call also times out, stop, write `Studio not answering` on the board or in the chat, mark the proof blocked, and do not retry again or ask another chat to try Studio.
5. **Never run two chats in Studio at once.** Before a Play pass, confirm no other chat owns Studio. The other chat waits or does repo-only work. Only one chat sends Studio calls for the proof.
6. **Save every proof under `captures/<name>/` with the clip name, frame names and a short JSON of what was seen.** No saved proof, no PASS.

## Folder shape

Use one folder per proof, named in short lowercase with hyphens:

```text
captures/r6-swing-01/
  proof.md
  proof.json
  f01-start.jpg
  f02-arm-up.jpg
  f03-contact.jpg
  f04-follow.jpg
  f05-rest.jpg
```

- `proof.md` is short: commit, place or build version, change tested, Play pass count, clip name, frame names, what was seen, what was not seen, and the result.
- `proof.json` is the short machine-readable record of what was seen. Keep the fields small and plain.
- Frame files use the clip name in the folder or in `proof.json`; use exactly 5 frames per clip.

## `proof.json` example

```json
{
  "proof": "r6-swing-01",
  "commit": "315a543",
  "date_utc": "2026-12-16T04:14:00Z",
  "change": "R6 swing after respawn",
  "clip": "swing-after-respawn",
  "frames": ["f01-start.jpg", "f02-arm-up.jpg", "f03-contact.jpg", "f04-follow.jpg", "f05-rest.jpg"],
  "saw": [
    "one click shows strikes 1 -> 2 -> 3 on Right Arm",
    "pickaxe stays in Right Arm",
    "no yellow trail or aura"
  ],
  "did_not_see": ["no leg through torso", "no fake hair or collar block"],
  "play_passes": 1,
  "studio_calls": 5,
  "timeouts": 0,
  "result": "pass",
  "notes": "One Play pass; five frames per clip."
}
```

If the proof stops on the timeout rule, use `"result": "blocked"` and `"blocked_reason": "Studio not answering"`. Do not write a PASS for a blocked proof.

## One proof, in order

1. Pick the proof name and create `captures/<name>/`.
2. Confirm one Studio owner. Check the board and chat so two chats are never in Studio at once.
3. Run one Play pass with one Studio call at a time.
4. Pull only 5 frames per clip and give each frame a clear name.
5. On the first timeout, make at most one more single call. On the second timeout, stop and report `Studio not answering`; do not retry.
6. Write `proof.md` and `proof.json` under `captures/<name>/`.
7. Post the result on `BOARD-BUFFY.md` with the commit, clip name, frame names and folder path. Mark only what the proof really shows. If it fails, open the next build-chat fix.

## What a good proof is

- It proves one change in one Play pass.
- It has only 5 frames per clip, saved under `captures/<name>/`.
- Its short JSON states what was seen and what was not seen.
- It stops cleanly after two timeouts and reports `Studio not answering` instead of retrying.
- It names the one chat that owned Studio for the pass.
- No game code is changed by the proof pass, and Boofy's 13 read-only files stay untouched.
