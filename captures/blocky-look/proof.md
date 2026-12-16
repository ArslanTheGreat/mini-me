# Blocky look - Play proof

Tested tree: `origin/main` `02d0d2f` (includes `b1c3e11` BlockyLook, `5945e65` upright grip, `b34f752` one-hit-per-click three-swing pattern).
One complete Play pass (two earlier Play starts were capture-timing retries; the saved frames are from the final complete pass). No save, no publish. Studio returned to Edit.

## Frames in `captures/blocky-look/`

| File | What it shows |
| --- | --- |
| `01-standing-still.jpg` | Standing still: stock blocky R6 body, dark jacket with teal guitar tee, black jeans, white shoes, own head and hair. Pickaxe upright in the right fist. |
| `02-walk.jpg` | Walking: both legs below the torso, no flailing leg, pickaxe upright in the right fist. |
| `03-contact-1.jpg` | Swing contact 1, straight down, frame 7, at 6.889 s in the capture (`03-contact-1` frame from video at 1.707 s). Taken after walking and clicking once. |
| `04-contact-2.jpg` | Swing contact 2, left diagonal, frame 7, at 7.819 s (`04-contact-2` frame from video at 2.637 s). |
| `05-contact-3.jpg` | Swing contact 3, right diagonal, frame 7, at 8.701 s (`05-contact-3` frame from video at 3.519 s). |

## What I saw

- **Body and clothes:** `Humanoid.RigType = R6`, `HG_BodyRig = R6`. Seven stock parts only: `Head` 2x1x1, `Torso` 2x2x1, `HumanoidRootPart` 2x2x1, `Left Arm` / `Right Arm` / `Left Leg` / `Right Leg` 1x2x1. No extra base parts.
- **Applied look:** applied description Shirt `4047884046` and Pants `398633812` (`BlockyLook` config `4047884046/398633812`). Own head and hair stay; real accessories `Hat1` and `light_fae`. Shirt template resolves to `4047884003`; pants template resolves to `398633811`.
- **Arms and legs:** the clothes show on both. The dark jacket covers both arms, the teal guitar tee shows on the torso, the black jeans cover both legs and the white shoes show at the feet.
- **Walk and clicks:** click 1 was sent while walking; clicks 2 and 3 followed inside the pattern window. The console logged click 1 straight down, click 2 left diagonal, click 3 right diagonal, each `one hit`. Contacts were on frame 7 at 6.889 s, 7.819 s and 8.701 s. `HGGrip` stayed `Right Arm -> Handle` (`gripOk=true`).
- **No ragdoll:** states were `Running` only; health 100; `PlatformStand=false`; root `upY=1.00`; root/neck/hip C0 unchanged; `IKControl` count 0 (`MAXIK=0`); `RAGDOLL=false`. Play console errors: 0.

## Notes

- `origin/main` is one hit per click, so the first three swing contacts used three real clicks: click 1 during the walk, then clicks 2 and 3 inside the pattern window.
- Contact stills are real Play video frames extracted at the logged contact times; a temporary magenta sync marker calibrated video time to the client clock.
- No game code was changed in Play. No save, no publish.
