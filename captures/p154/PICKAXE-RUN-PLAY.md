# Pass 154 - the pickaxe in BETA, and a run that is not the old run

Place: **BETA**, `102583151469622`. Saved by BUFFY as **version 401** through the gate:
21,045 parts before and 21,045 after, 0 added, removed, moved or resized, **SAVE ACK**.
Not published. Lock released to `nobody` after the save.

Everything below was read in **Play** on the place saved as v401, on 13 Dec 2026.

## Fault 1 - the pickaxe

The mesh was in the place: `ReplicatedStorage.ToolMeshes.starter` was a `MeshPart`,
`rbxassetid://135832411190704`, size 0.857 x 0.074 x 0.578 studs, read in Edit before the save.
`Pickaxe.build` cloned it. What was missing was the rule that a missing mesh must not leave the
player empty-handed, so pass 154 added the fallback and proved both paths.

**At spawn, in the Backpack**, read on the client:

```
Starter Pickaxe[pickaxe], HG_Tool_sack[sack], HG_Tool_lantern[lantern],
HG_Tool_spyglass[spyglass], HG_Tool_shield[shield], HG_Tool_bandage[bandage]
```

**Equipped**, through the game's own `ToolOwn.equip`:

```
[ToolOwn] Mundane_Lion equip pickaxe -> in hand Starter Pickaxe
[Pick] Starter Pickaxe measured 3.30 x 0.28 x 2.23 studs, longest 3.30, scale x1.00 -> 3.30 x 0.28 x 2.23 studs (target 3.30)
[Pick] Starter Pickaxe equipped: 3.30 x 0.28 x 2.23 studs, joint on Handle, track 0.67 s
[Pick] gripped Starter Pickaxe: Motor6D RightHand -> Handle, C1 -1.265,0.000,0.000, handle 3.30 x 0.28 x 2.23 studs, 1 RightGrip weld(s) removed
```

**In the hand**, read on the client: `in hand Starter Pickaxe Handle 3.30, 0.28, 2.23 HGGrip=true
Part1=Workspace.Mundane_Lion.Starter Pickaxe.Handle`.

**A tap swings it.** One real left click at 1277,596:

```
[Swing] swing: authored keys, 5 of them, frame 7
[Swing] contact: frame 7 at 0.2333 s (authored keys, 5 of them, frame 7)
[Swing] arc aim -1.00,0.01,0.06 tier 1 reach 10.0
[Mining] Mundane_Lion swing 3/3 stage=BROKEN tier=village pick=1
[Mining] seam broke in 3 hits, stage=BROKEN, tier=village
[Mining] core pops out for Mundane_Lion, cut prompt E, take prompt Q, GemCore
```

**Both build paths, in the same Play session** (the mesh folder was renamed inside Play only and
renamed back; nothing was saved from that session):

| path | the console line | the tool |
|---|---|---|
| mesh present | `[Pick] Starter Pickaxe: mesh template ReplicatedStorage.ToolMeshes.starter` | `HandleKind=mesh`, `Handle(MeshPart)` 0.857 x 0.074 x 0.578 |
| mesh missing | `[Pick] Starter Pickaxe: no mesh in ReplicatedStorage.ToolMeshes.starter, part fallback stands in (shaft 3.30 x 0.18 x 0.18, head 2.20)` | `HandleKind=parts`, `Handle(Part)+Head(Part)`, Handle 3.30 x 0.18 x 0.18 |

## Fault 2 - the run

Path 1 of the three: Roblox's own Ninja Animation Package (bundle 75), all five clips, used by
asset id. No upload was tried, so the "0 keyframes" route was not touched.

| state | id | clip length |
|---|---|---|
| idle | 656117400 | - |
| walk | 656121766 | 0.625 s |
| run | 656118852 | 0.625 s |
| jump | 656117878 | - |
| fall | 656115606 | - |

In Play: `HG_idle[rbxassetid://656117400] w=1.00` was the track on the character at idle, and
`HG_MoveClips` read **5**.

Rates, from the foot travel measured against the body over one loop the way pass 144 did:

- walk: one foot travels **1.46** studs (1.34 left, 1.56 right), so a loop carries **2.92** and the
  clip's own ground speed is 4.67 studs/s -> **rate 3.85**
- run: one foot travels **2.65** studs (2.69 left, 2.61 right), so a loop carries **5.30** and the
  clip's own ground speed is 8.48 studs/s -> **rate 3.07**

**Drift in Play, held W and W + Shift:**

| state | distance | whole loops | studs a loop | clip | drift |
|---|---|---|---|---|---|
| run | 53.79 studs | 10 | 5.379 | 5.30 | **1.49%** |
| walk | 42.59 studs | 14 | 3.042 | 2.92 | 4.19% |

The walk number over-states the drift because only whole loops are counted: 42.59 studs at
2.92 a loop is 14.6 loops, and the read says 14, so the loop count is short by up to one loop and
the per-loop distance is high by up to 7%. The run read has the same rounding, and its 10 loops match
53.79/5.30 = 10.15. **The walk needs one more read that counts the clip's phase, not whole loops,
and that read did not happen: the bridge went down with `HTTP 530 from the bridge: error code: 1033`
(a dead tunnel to Studio) before it could be taken.**

## What broke

- `screen_capture` answered an empty string on every attempt, the same as pass 147, so there is no
  picture file from this pass. The numbers above are the proof.
- The bridge dropped twice: once between Play sessions, and once for good at 05:38 with HTTP 530
  and Cloudflare error 1033. Nothing was saved after that, and no further read was possible.
- `Humanoid:Move` from the server, and from a client script, does not move the player: the player's
  own control module owns the humanoid. Only real key input moves the character here.
