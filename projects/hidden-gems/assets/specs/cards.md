# Inspectable card

Runtime: `src/client/CardDeck.luau` draws the UI and one 3D character inside a
`ViewportFrame`; `src/shared/Cards.luau` owns every number. The card is a **window onto a
living gem**, not a flat trading card: the character is built from primitives and the frame
is a holographic border.

## Three views

| View | Extent | Read |
| --- | --- | --- |
| Front | 306 × 392 viewport, avatar 5.8 tall | face, crest, chest crystal |
| Side | profile at ±35° orbit | hair mass and aura depth |
| Top | camera raised 2.6 studs | shoulder span versus head |

## Seven landmark points (3D avatar, local space)

1. **Foot contact** — `(0, −1.9, 0)`; the model stands on the viewport's lower third.
2. **Torso centre** — `(0, 0.2, 0)`, size **3.2 × 4.2 × 1.7**.
3. **Collar** — `(0, 2.2, 0)`, **2.1 × 0.5 × 1.9**, Neon in the gem's colour.
4. **Head centre** — `(0, 3.25, 0)`, **2.1³**.
5. **Hair / silhouette** — `(0, 4.1, 0)`, **2.45 × 1.0 × 2.35**, tilted −5°.
6. **Chest crest** — `(0, 2.35, +0.95)`, **0.7 × 0.7 × 0.35**, the elemental read.
7. **Aura** — `(0, 1.1, −0.8)`, **4.8 × 5.8 × 4.8**, 93% transparent; its colour is the card colour.

## Hero view

Front three-quarter inside the 306 × 392 viewport: face, crest and chest crystal are the
read. The avatar stands on the lower third with the aura behind the shoulders, never
covering the face.

## Turnaround view

| View | Camera | Read |
| --- | --- | --- |
| Front | `(0, 2.1, 12)` looking at `(0, 1.8, 0)` | face, crest, torso |
| Side | ±35° orbit, 12-stud radius | hair mass and aura depth |
| Top | camera raised 2.6 studs | shoulder span versus head |

## Exploded structural view

The torso is the root. Collar, head, hair, crest and aura are separate anchored parts.
The viewport PointLight is a VFX node, not part of the avatar mesh.

## Seven-point numerical build

1. **Overview** — `CardAvatar_<id>`, inspectable character, **4.8 × 5.8 × 4.8 studs**
   including the aura; the body alone is **3.2 × 4.2 × 1.7** at the torso.
2. **Proportions** — torso **38%**, head **18%**, hair **20%**, collar/crest **8%**,
   aura **16%** of the bounding volume.
3. **Parts** — exactly **6 BaseParts** (Torso, Collar, Head, Hair, Crest, Aura) plus
   **1 PointLight**. Total **7 instances**; one avatar model exists at a time.
4. **Palette** — torso `#D8E2EA` SmoothPlastic; collar/crest in the gem colour Neon;
   head `#EACAB2`; hair 28% darkened gem colour; aura 93% transparent gem colour.
5. **Emissive** — collar, crest and aura use Neon; the torso PointLight range 12,
   brightness 1.2, colour is the gem palette entry.
6. **Articulation** — the avatar is a rigid assembly. The camera orbits ±0.55 rad and
   the holofoil gradient rotates 25° + 50° × angle; the model itself does not animate.
7. **Conflict rule** — the Hero front view fixes the face/crest alignment; the top or
   side view may not move the chest crest off the centreline.

## Frame and interaction

- Frame: **920 × 590** at full size, scaled by the smaller of both viewport axes to a minimum
  **0.30** on phones. Left 306-wide viewport, right 236-wide detail column, bottom 12-card
  grid and three party slots.
- The viewport camera orbits with the pointer: ±0.55 rad, look-at `(0, 1.8, 0)`, FOV 32.
- Holofoil gradient rotates with the orbit (25° + 50° × angle) and uses cyan → gold → violet.
- The UI never builds its own reward. **SetDeck**, **UpgradeCard**, **FuseCard** and
  **UseActive** are the only client actions; the server re-validates ownership, cost,
  cooldown and deck size.
- Locked cards show `?` and the label `UNDISCOVERED`; they cannot be selected into a party.

## Card data contract

`CardData = "id|level|fusion;..."`, `DeckData = "id,id,id"`, `CardCount`, `Gems`,
`DropBonus`, `LuckBonus`, `SpeedBonus`, `ActiveName`, `ActiveReady` and `ActiveUntil`.
Levels are **1–100**; fusion is 0–5; a rank-5 card displays **Transcendent**. The owned
instance carries `instanceId` (deterministic `id:01` because the roster has one instance
per living gem), while the deck validates distinct owned ids. Slot one is leader (100%
stats/active), slots two and three are supports (50% stats/passive). The default deck is
the strongest discovered cards, leader first.

## 3D/VFX budget

- One avatar model at a time; destroy the previous before building the next.
- One `PointLight` at the torso; no particle systems inside the viewport.
- Card grid uses gradients and text only, no image assets.
- The modal is local UI; it never creates a world part or a server reward.
