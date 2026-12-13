# Pickaxe - grab3d Cozy Adventure Kit (CC0)

The pickaxe the player holds from pass 142. Imported, not modelled.

| | |
|---|---|
| source page | https://grab3d.com/models/tools/pickaxe |
| direct file | https://grab3d.com/dl/pickaxe/pickaxe.glb |
| licence | **CC0 1.0** - no login, no attribution required (given by the owner, 13 Dec 2026) |
| file | `pickaxe.glb`, 526,068 bytes, sha256 `4d4934af2674233f166d2ebbbdd43626e9677f2da9ba426a3e551fd51282b3ff` |
| shape | stylised low-poly pickaxe: curved steel head, honey-wood handle, leather grip, thin gold ring |
| triangles | 5,640 |
| textures | PBR 2048 px, embedded: base colour, roughness, metallic, normal |
| size | 0.857 m long, 0.578 m across the head, 0.074 m thick; handle along +X, head at +X, tips at ±Z |
| set | Cozy Adventure Kit, created 2026-09-26 |

## How it reached the place

1. `curl -L -o pickaxe.glb https://grab3d.com/dl/pickaxe/pickaxe.glb` - HTTP 200, `model/gltf-binary`, 526,068 bytes.
2. `python3 scripts/roblox_upload_asset.py --file ... --name "HG Pickaxe grab3d CC0 timber" --creator-user-id 12141030203`
   - Model asset **90558398660798**, Approved, record in `upload.json`.
3. The Studio asset insert of that id, once, by hand: `Workspace.starter.pickaxe.pickaxe_body_Node.pickaxe_body`
   is a MeshPart (MeshId `rbxassetid://135832411190704`, size 0.857 x 0.074 x 0.578) with a SurfaceAppearance.
   It was cloned into `ReplicatedStorage.ToolMeshes.starter` and the scratch insert was deleted.
4. `Pickaxe.build` clones that part as the tool's `Handle`; `Pickaxe.fit` scales it to 3.3 studs.

A script cannot write `MeshPart.MeshId` here ("lacking capability NotAccessible"), which is why step 3 exists.

## The swing animation: answered, do not retry

The swing is our own clip, `Shared/PickaxeClip` in `projects/hidden-gems-beta/src`: five keys at 30 fps
(0, 6, 12, 20, 33) over 1.10 s, the contact on frame 12 (0.4000 s), played at `Action2`.

It was uploaded as Animation asset **74454413073147** and read back with **0 keyframes**. The owner
asked for exactly one more try through Studio, and then a stop. On 13 Dec 2026 the retry was built
in Studio Edit and registered with `KeyframeSequenceProvider:RegisterKeyframeSequence`: 5 keyframes
sent, asset **02b4da28de1c9c01cd093d0417428647**, **0 keyframes read back** by
`GetKeyframeSequenceAsync`. That is the second 0-key answer, so the upload route is closed.

**The answer: keep the authored clip and drive it directly.** `PickaxeSwing` writes the same five
keys into `RightShoulder`, `RightElbow` and `Waist` in `PreSimulation` when the track comes back
empty, on the same 30 fps clock, and the contact frame is the same. Do not spend another hour on
an upload. `HG_SwingSource` on the character says which writer ran.

## Fallbacks, if this asset ever has to be replaced

- Quaternius Stone Pickaxe on poly.pizza (CC0).
- dglopez mining pack: https://dglopez.itch.io/low-poly-mining-cave-asset-pack-30-free-3d-models
