# Pickaxe feel pass 74 captures

All frames are source-based SVG mockups drawn from the pass 74 code values, not live Studio Play captures. Live look is owed on TahaLaptop. TEST ONLY, no save, no publish.

- `frames/idle-3-angles/` - Idle rest from 3 angles: head clearly up over the right shoulder: Looks right in the source mockup: head end rises about 2.8 studs above the grip to 3.15 up and x 1.77 right, clear of head block and shoulder. Confirm live in Play.
- `frames/idle-vs-hit/` - Idle pose matches the head-up hit pose: Looks right in the source mockup: both poses point the head up and slightly back over the shoulder; dot > 0.995. Confirm live in Play.
- `frames/slash-3-angles/` - Vertical white slash from 3 angles kept: Looks right in the source mockup: white vertical C sits right of the body from all three views. Confirm live in Play.
- `frames/impact-stronger/` - Stronger impact pop, frame, bar and hold kept: Looks right in the source mockup: first hit reads clearly larger than follow, both hold about 0.060 s. Confirm live in Play.
- `frames/r01-idle-head-match/` - Idle rest matches hit head direction: Looks right in the source mockup: idle and hit head axes agree and both point up. Confirm in Play.
- `frames/r02-torso-space/` - Carry basis built in torso space: Looks right in the source mockup: when the character turns, the sling turns with the torso and the head stays along world up. Confirm in Play.
- `frames/r03-shoulder-keep/` - Shoulder write keeps handle world pose: Looks right in the source mockup: no one-frame swing of the head when the carry arm pose eases in. Confirm in Play.
- `frames/r04-stray-rightgrip/` - Stray RightGrip weld cleared: Looks right in the source mockup: a late engine RightGrip weld cannot hold an old hand C0 over the carry pose. Confirm in Play and check Output.
- `frames/r05-idle-state/` - Idle rest state and weight snap: Looks right in the source mockup: idle settles at full carry weight with no half-blend hang. Confirm attributes in Play.
- `frames/r06-head-clearance/` - Head clear of cheek, shoulder and torso: Looks right in the source mockup: head end clears x > 1.5, y > 2.9 and z > 0.05. Confirm in Play from 3 angles.
- `frames/r07-gait-caps-print/` - Pass 73 gait caps kept plus pass 74 print: Looks right in the source mockup: walk, run, jump and land bounds stay tight; look for the pass 74 print. Confirm in Play.
- `frames/r08-slash-kept/` - Pass 73 vertical white slash kept: Looks right in the source mockup: slash is untouched. Confirm in Play.
- `frames/r09-impact-guard/` - Pass 73 stronger impact and world-up guard: Looks right in the source mockup: impact is untouched and the idle rest never drops the head below 0.45 up. Confirm in Play.
- `frames/r10-c0-only/` - R6 joint C0 only: Looks right in the source mockup: the fix uses C0 only. Confirm no red errors in Play.
- `frames/r11-copies-protected/` - BETA/map copies and protected Pickaxe unchanged: Looks right in the source mockup: copies match and the model/grip files were not edited. Confirm guardian push matches bytes.
- `frames/r12-pass74-ready/` - Pass 74 ready print and head-up attributes: Looks right in the source mockup: Play Output shows the pass 74 line and the attribute reads 1 at idle. Confirm in Play.
