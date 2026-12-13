# Pass 155 - grip and swing: measured, not guessed. BLOCKED on the bridge.

**Nothing in `Pickaxe.luau` or `PickaxeClip.luau` was changed this pass.** The two faults the owner
named are open:

- "why am i holding it on the opposite end" - the fist sits on the wrong end of the handle.
- "why does my hand swing backwards with it" - the swing arc runs behind the player.

No constant is touched until the placed mesh is measured in Play. The plan below is one Play
session, and it is written so the next pass runs it without thinking.

## The block, in one line

`screen_capture`/`execute_luau` answer `HTTP 530 from the bridge: error code: 1033` on the host in
`ROBLOX_MCP_BRIDGE_URL` (`fleece-jackie-arrives-exhaust.trycloudflare.com`), on `/health` too, so
this is the tunnel, not the tool call. The studio side hit the same wall in `ea41f3f` and parked its
crown plan. When the tunnel restarts the public URL changes and must go into Freebuff secrets as
`ROBLOX_MCP_BRIDGE_URL`; the token stays the same (`docs/MULTI-STUDIO.md`, the restart row).

## The capture call that must be used

The studio side's two real PNGs in `captures/p154/` came from the bridge's own `look` call, which
passes **only** `capture_id` and `studio_id`:

```bash
python3 scripts/playtest/mcp_http_bridge.py look --out captures/p155 --play --shots 1
```

Pass 154 called `screen_capture` with `camera_position` and `look_at_position` on every attempt, and
every attempt answered an empty string. That is the difference: no camera arguments.

## What is already known about the mesh

Read from `pickaxe.glb` by the owner: one mesh, X from -0.4285 to +0.4285, the |Z| width 0.028 at
the -X end and 0.289 at the +X end. So in the file the **butt is -X** and the **head is +X**.

`Pickaxe.gripFrames` puts the fist at `C1 = (-0.3833 * Size.X, 0, 0)`, which is 0.10 m in from the
-X end. That is right **only if the placed MeshPart carries the file's axes**. If the import baked a
180 turn about Y, the size stays 0.857 x 0.074 x 0.578 and nothing in `Size` shows it, while the head
ends up at -X: the fist then closes on the head and the head points down at the wrist. That is the
fault the owner sees.

## Step 1 - which end the fist is on (numeric, no eyes)

`AssetService:CreateEditableMeshAsync(handle)` reads the mesh the part actually draws. Take the
vertices, and for each X end measure the Z spread:

- vertices near `min X` and near `max X`;
- the end with the **wide** Z spread (about 0.29 of the length) is the head;
- print the head end sign, the X of the narrow end, and the handle length.

Run it in **Play** on the equipped tool, so the answer is about the part in the hand, and again in
Edit, so the same answer holds for the saved place.

## Step 2 - the markers and the picture

`tools/p155_grip.py measure` does this in one session:

- equips via `ToolOwn.equip`;
- welds `P155_Red_PlusX` at `handle.CFrame * CFrame.new(+Size.X/2, 0, 0)` and `P155_Blue_MinusX` at
  `-Size.X/2`, both Neon;
- calls `screen_capture` with `capture_id="P155_Grip"` and `studio_id` only;
- saves `captures/p155/grip-markers.png`;
- reads the two poses.

The marker on the wide head is the truth. Red at +X, blue at -X.

## Step 3 - the fix, then the same picture again

Whichever end is the head, `C1` moves the fist to the **narrow** end, 0.10 m in from it, and the
hand-to-handle matrix turns so the head points **away from the wrist and up**. Then delete both
markers (`tools/p155_grip.py clean`) and take one picture of the tool in the hand: narrow end in the
fist, head up.

## Step 4 - the swing, measured at frames 4 and 7

`tools/p155_grip.py pose 2` writes the chamber pose, `pose 3` the contact pose, and each returns:

- the player's facing vector;
- the world position of both handle ends;
- how far each end is **ahead** of the player (the dot product against facing);
- each end's height over the root.

The rule the owner gave: if the contact position is **further from** where the player faces than the
chamber position, the shoulder sign table in `PickaxeClip.KEYS` is inverted - flip the sign of
`RightShoulder` (and the matching `Waist`) on frames 4, 7 and 12. Keep the contact at frame 7,
0.2333 s.

Today's table: frame 4 `RightShoulder = +74`, frame 7 `RightShoulder = -84`. `PickaxeSwing` writes
`joint.Transform = base * CFrame.Angles(pitch, 0, 0)`, so the sign is the whole direction.

## Step 5 - save

Lock, `place_snapshot.py take before`, save, export, `take after`, `gate before after --holder`.
Never publish. The markers must be gone before the save, or they are in the parts export.
