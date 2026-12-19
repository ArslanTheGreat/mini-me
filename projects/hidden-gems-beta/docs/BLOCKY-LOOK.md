# Blocky look - stock R6 body with public catalog classic clothing

The player look is a **stock Roblox R6 blocky body** dressed with two **public Roblox catalog
classic clothing** assets. No custom texture upload is needed. No fake body parts are welded on. No
glove or shoe blocks are painted onto the body. No fake hair is added.

**Status (2026-12-16):** landed in code and bike-shed-free: the flat public catalog pair below is
the settled look, with no further asset choice open. The swap replaced the earlier pair Shirt
`4047884046` and Pants `398633812` (`b1c3e115`) with these two IDs on the stock R6 body and kept
the product-type check and the per-slot fallback. The R6-only reblock fix now stops `BlockyBody`
from reading or applying the player's own avatar description (which carried scale and accessories
and made the body look like a scaled R15 with lego hands); every spawn applies a clean stock R6
description with only these two clothes ids. It is still **NOT Play-verified for the look**:
`captures/blocky-look/` is not in this repo or origin, and the Studio place needs the R6
`StarterCharacter` and `LoadCharacterAppearance = false` set by hand first (see the Studio trap in
`docs/BLOCKY-BODY.md`). Real Studio Play proof is still owed: one Play screenshot of the classic
7-part R6 blocky body with this flat look on spawn and after one respawn.

## Brightness pass 1 (18 Dec 2026): both slots were blank

Master's brightness pass 1 found the white T-shirt front, white cuffs and white shoes of the two
catalog items below read as blown-out whites on the R6 body. A classic clothing texture cannot be
recoloured with a plain Color3, so `shirtAssetId` and `pantsAssetId` became `0`: `classicAssetOk`
refused 0, both slots stayed blank, and the stock R6 body kept its plain dark StarterCharacter
colours with no white clothing part.

## Brightness pass 2 (18 Dec 2026): a dark public catalog pair, no blank slots

The blank slots dropped the jacket look. Pass 2 picked two free classic clothing items made by
Roblox with no white areas, so no asset upload is needed:

| Garment | Catalog name | Asset ID | Type | What it gives the look |
| --- | --- | --- | --- | --- |
| Shirt | **ROBLOX Jacket** | `607785314` | Classic **Shirt** (AssetTypeId 11) | flat black jacket (black body and sleeves) with a small white ROBLOX logo on the chest |
| Pants | **Black Jeans** | `382537569` | Classic **Pants** (AssetTypeId 12) | flat black jeans with dark brown shoes, no white band |

Both are public catalog classic clothing items created by Roblox, `IsForSale: true`,
`PriceInRobux: 0`. Checked on 18 Dec 2026: `economy.roblox.com/v2/assets/607785314/details`
returned `AssetTypeId` 11 and `Name` "ROBLOX Jacket"; `economy.roblox.com/v2/assets/382537569/details`
returned `AssetTypeId` 12 and `Name` "Black Jeans". The 420 x 420 catalog renders show flat colours
and no white areas (only the small chest logo on the shirt). Applied in Studio Play on TahaLaptop:
`GetAppliedDescription()` returned `Shirt = 607785314`, `Pants = 382537569`, and the spawn frame
shows the dark jacket and dark jeans.

## Brightness pass 3 (18 Dec 2026): pants slot blank again for dark shoes and legs

The "Black Jeans" pants (`382537569`) rendered grey jeans with light tan shoes that read bright
at noon in Studio Play. The pants slot is `0` again, so the stock R6 legs and feet keep their
plain dark StarterCharacter colour and there is no bright shoe band. The shirt stays **ROBLOX
Jacket** `607785314`. Both BETA and map copies of `Shared/BlockyLook.luau` are byte-identical.

## History: the earlier pair (no longer worn)

| Garment | Catalog name | Asset ID | Type | What it gave the look |
| --- | --- | --- | --- | --- |
| Shirt | **Basic Black Jacket with White T-Shirt** | `122826810369690` | Classic **Shirt** (AssetTypeId 11) | flat solid black open jacket over a plain white tee, with simple white cuffs |
| Pants | **Black Pants White Shoes** | `8844410314` | Classic **Pants** (AssetTypeId 12) | flat solid black trousers with one plain white shoe band |

Both were public catalog classic clothing items, for sale at 5 Robux each (shirt by ayobeastie,
pants by Dynamic Outfits). Dropped in brightness pass 1, blanked, then replaced in pass 2.

## Why these assets

The first pair (`Guitar Tee with Black Jacket` and `Black Jeans with White Shoes`) looked realistic
in Play. It had painted jacket folds, a guitar graphic, denim texture, gradients and shaded shoes,
so the blocky body read like a realistic avatar instead of The Forge's flat blocky style.

These replacements use flat solid colours and simple blocky shapes. The shirt is a plain black open
jacket over a plain white tee. The pants are plain black legs with one white shoe band. There are no
gradients, no painted folds, no photo detail and no large graphic.

## How I checked the assets

I checked each asset with Roblox's public web APIs and the public catalog page:

1. **Asset type and public sale.** `https://economy.roblox.com/v2/assets/<id>/details` returned
   `AssetTypeId` 11 for `122826810369690` (Shirt) and 12 for `8844410314` (Pants). Both rows
   returned `IsForSale: true` and `PriceInRobux: 5`. Asset type 11 is a classic 2D Shirt and type 12
   is classic 2D Pants. Layered clothing uses other asset types, so neither item is layered.
2. **Public catalog listing.** `https://www.roblox.com/catalog/122826810369690` and
   `https://www.roblox.com/catalog/8844410314` both returned HTTP 200 with the names above.
3. **Flat, simple art.** I looked at the catalog 420 x 420 renders from Roblox's thumbnail API for
   both assets. The shirt shows a solid black jacket with a plain white tee and simple outlines.
   The pants show solid black legs with one plain white band at the bottom. Neither render shows
   gradients, painted folds, denim texture or realistic detail.

## How the look is applied

1. The place ships a real stock R6 `StarterCharacter` (`src/world/StarterCharacter.rbxmx`, seven
   parts, six stock `Motor6D` joints, `Humanoid.RigType = R6`) and
   `StarterPlayer.LoadCharacterAppearance = false`.
2. On every spawn and respawn (`CharacterAdded`), `src/server/BlockyBody.luau` never reads the
   player's own avatar description, head, accessories or scale. It builds a fresh clean
   `HumanoidDescription` with stock R6 blocky scale (`HeightScale`, `WidthScale`, `DepthScale`,
   `HeadScale` = 1; `BodyTypeScale`, `ProportionScale` = 0), no accessories and no head mesh
   override.
3. `withBlockyLook` writes the two catalog IDs onto that clean description: `Shirt` (torso and
   arms) and `Pants` (torso and legs). It clears the T-shirt graphic when the shirt ID is used, so
   the white tee shows. It writes no other field.
4. `Humanoid:ApplyDescription(desc)` dresses the stock R6 body. If a loaded body is not R6,
   `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)` builds stock R6 from
   the same clean description and swaps it in, at stock R6 sizes. The module never writes a part
   size, colour, weld or joint (`Motor6D`), so the stock R6 sizes and joints stay.

## Fallback to the player's own clothes

Each catalog ID is checked before it is used. `classicAssetOk` calls
`MarketplaceService:GetProductInfo(assetId, Enum.InfoType.Asset)` and accepts the ID only when
Roblox returns the matching classic clothing type (`11` for Shirt, `12` for Pants). If the call
fails, the asset is missing or deleted, or the type is wrong, that slot stays blank on the clean
description so the rig stays stock R6 blocky. It never falls back to the player's own avatar clothes,
because that was the path that could bring back the player's own scale and accessories. A
successful check is cached; a failed check is retried on the next spawn.

If `Humanoid:ApplyDescription` fails with our IDs, `BlockyBody` builds a fresh stock R6 model from
the same clean description (`r6ModelFrom` / `swapBody`). The two slots are independent: a failed
shirt does not remove a working pants asset. The player's own `HumanoidDescription` is never read or
applied.

## Config keys

The one config table is `projects/hidden-gems-beta/src/shared/BlockyLook.luau`
(`ReplicatedStorage.Shared.BlockyLook`):

| Key | Value | Meaning |
| --- | --- | --- |
| `shirtAssetId` | `607785314` | Classic Shirt asset ID, ROBLOX Jacket (brightness pass 2) |
| `pantsAssetId` | `382537569` | Classic Pants asset ID, Black Jeans (brightness pass 2) |
| `shirtFile` | `assets/look/shirt-blocky-kid.png` | drawn reference texture, not uploaded |
| `pantsFile` | `assets/look/pants-blocky-kid.png` | drawn reference texture, not uploaded |

`Config.BLOCKY_BODY.enabled` stays the one switch for the body watcher. Do not put the IDs in
`Config.luau`; that file is read-only on Boofy's side.

## Reference textures

The drawn PNGs in `projects/hidden-gems-beta/assets/look/` are **reference art only**:

| File | Size | Use |
| --- | --- | --- |
| `shirt-blocky-kid.png` | 1024 x 512 | earlier sketch of a dark-jacket shirt with a teal tee, on the classic template layout |
| `pants-blocky-kid.png` | 1024 x 512 | reference pants, torso + both legs on the classic template layout |

They were drawn before the catalog search and are kept as reference. The catalog shirt now uses a
white tee, not the teal tee in the sketch. **Nothing is uploaded from these files.** The generator
draws them with Python's standard library:

```bash
python3 projects/hidden-gems-beta/scripts/make_blocky_look.py
```

## Nothing to upload

The two catalog assets already exist on Roblox. The look appears in Play after the updated
`BlockyLook` and `BlockyBody` scripts are saved or published to the place. **No new asset needs to
be uploaded.**
