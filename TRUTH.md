# Where the truth lives

`origin/main` in `ArslanTheGreat/mini-me` is the single source of truth for Hidden Gems. Not the Roblox place. Not a Studio save. Not anyone's local folder. Not a chat.

- If a Roblox place, a Studio save or a local file disagrees with the repo, the repo wins. The place gets fixed from the repo. Never the other way round.
- The rule holds because the tooling enforces it, not because anyone said so. Nothing in a `.rbxlx`, a place version or a cloud save counts as real until it is a file in `origin/main`.
- A save is allowed only after the manifest gate (`tools/place_manifest.py` with `manifests/SHARED.json`) and the 20-minute `SAVE-LOCK.md` rule. A save that removes something the repo has is a failed save, not a new truth.
- This covers code, config, `TASKS.md`, the boards, the manifest, the build scripts, the Blender pipeline and the asset ids. The only things that live outside the repo are Roblox-side state (place ids, live data) and the capture tunnel. Both are recorded in the repo.
- Anyone, human or agent, who finds the repo out of date records the real state in the repo first, then fixes the place.

Check it with:

```
python3 tools/truth_check.py
```

It prints what the place list has that the repo does not (drift), what the repo has that the place list does not (missing), and ends with `TRUTH OK` or `TRUTH DRIFT`. The save gate reads the same answer and refuses a save on drift.
