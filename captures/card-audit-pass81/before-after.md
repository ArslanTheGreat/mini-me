# Drawn fallback output before and after Pass 81 (TEST ONLY)

Both JSON files come from the real `CardArt.draw` under Luau for all 43 girls with `CardArt.ART` all zero, `met = true`, `count = 3`, `bond = 0.5`. `drawn-before.json` was captured on base `1620d9e78` before any edit; `drawn-after.json` was captured after the Pass 81 fix in both CardArt copies.

## Summary before -> after

- `girls`: **43 -> 43**
- `drawn`: **43 -> 43**
- `visible_crest`: **0 -> 43**
- `crest_exact`: **0 -> 43**
- `family_colour_visible`: **0 -> 43**
- `letters_ok`: **0 -> 43**
- `names_full`: **43 -> 43**
- `edges_ok`: **0 -> 43**
- `text_min`: **5.42 -> 5.42**
- `edge_min`: **0 -> 3.08**
- `eye_low_before_outline`: **33 -> 33**
- `mouth_low_before_outline`: **20 -> 20**
- `hair_low_before_outline`: **40 -> 40**
- `collar_low_before_outline`: **39 -> 39**
- `scale132`: **[1.0] -> [1.0]**
- `scale264`: **[2.0] -> [2.0]**
- `duplicates`: **0 -> 0**

## Per-girl marks and outline contrast (before -> after)

| Girl | Crest | Family colour visible | First letter | Eye/mouth edge contrast | Hair/collar edge contrast | Text min contrast | 132 / 264 scale |
|---|---|---|---|---|---|---|---|
| `sable` | False -> True | False -> True | `-` -> `S` | none -> 13.51/13.51 | none -> 12.74/12.74 | 12.49 -> 12.49 | 1/2 -> 1/2 |
| `orla` | False -> True | False -> True | `-` -> `O` | none -> 14.49/14.49 | none -> 14.32/14.32 | 12.49 -> 12.49 | 1/2 -> 1/2 |
| `ines` | False -> True | False -> True | `-` -> `I` | none -> 8.73/8.73 | none -> 5.92/5.92 | 5.42 -> 5.42 | 1/2 -> 1/2 |
| `brannoc` | False -> True | False -> True | `-` -> `B` | none -> 14.18/14.18 | none -> 12.10/12.10 | 5.42 -> 5.42 | 1/2 -> 1/2 |
| `ysolde` | False -> True | False -> True | `-` -> `Y` | none -> 3.44/3.44 | none -> 5.72/5.72 | 5.42 -> 5.42 | 1/2 -> 1/2 |
| `corin` | False -> True | False -> True | `-` -> `C` | none -> 5.83/5.83 | none -> 6.27/6.27 | 5.42 -> 5.42 | 1/2 -> 1/2 |
| `wrenna` | False -> True | False -> True | `-` -> `W` | none -> 13.90/13.90 | none -> 7.46/7.46 | 9.57 -> 9.57 | 1/2 -> 1/2 |
| `cass` | False -> True | False -> True | `-` -> `C` | none -> 8.02/8.02 | none -> 6.40/6.40 | 9.57 -> 9.57 | 1/2 -> 1/2 |
| `nell` | False -> True | False -> True | `-` -> `N` | none -> 4.07/4.07 | none -> 4.67/4.67 | 9.57 -> 9.57 | 1/2 -> 1/2 |
| `ode` | False -> True | False -> True | `-` -> `O` | none -> 6.41/6.41 | none -> 11.44/11.44 | 9.57 -> 9.57 | 1/2 -> 1/2 |
| `tamsin` | False -> True | False -> True | `-` -> `T` | none -> 9.36/9.36 | none -> 10.62/10.62 | 9.57 -> 9.57 | 1/2 -> 1/2 |
| `rook` | False -> True | False -> True | `-` -> `R` | none -> 13.31/13.31 | none -> 13.15/13.15 | 9.57 -> 9.57 | 1/2 -> 1/2 |
| `mira` | False -> True | False -> True | `-` -> `M` | none -> 9.55/9.55 | none -> 3.26/3.26 | 9.57 -> 9.57 | 1/2 -> 1/2 |
| `pippa` | False -> True | False -> True | `-` -> `P` | none -> 14.04/14.04 | none -> 7.70/7.70 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `bess` | False -> True | False -> True | `-` -> `B` | none -> 11.43/11.43 | none -> 7.06/7.06 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `ivo` | False -> True | False -> True | `-` -> `I` | none -> 7.38/7.38 | none -> 7.90/7.90 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `lune` | False -> True | False -> True | `-` -> `L` | none -> 8.14/8.14 | none -> 6.61/6.61 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `sera` | False -> True | False -> True | `-` -> `S` | none -> 13.97/13.97 | none -> 9.87/9.87 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `odile` | False -> True | False -> True | `-` -> `O` | none -> 10.85/10.85 | none -> 11.66/11.66 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `fen` | False -> True | False -> True | `-` -> `F` | none -> 3.79/3.79 | none -> 13.54/13.54 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `greta` | False -> True | False -> True | `-` -> `G` | none -> 11.06/11.06 | none -> 6.75/6.75 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `pip` | False -> True | False -> True | `-` -> `P` | none -> 12.54/12.54 | none -> 4.98/4.98 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `anwe` | False -> True | False -> True | `-` -> `A` | none -> 6.97/6.97 | none -> 5.12/5.12 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `dora` | False -> True | False -> True | `-` -> `D` | none -> 8.60/8.60 | none -> 11.04/11.04 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `tove` | False -> True | False -> True | `-` -> `T` | none -> 3.34/3.34 | none -> 14.02/14.02 | 8.15 -> 8.15 | 1/2 -> 1/2 |
| `mica` | False -> True | False -> True | `-` -> `M` | none -> 7.65/7.65 | none -> 4.52/4.52 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `tavi` | False -> True | False -> True | `-` -> `T` | none -> 7.46/7.46 | none -> 5.04/5.04 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `hild` | False -> True | False -> True | `-` -> `H` | none -> 10.35/10.35 | none -> 7.13/7.13 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `mara` | False -> True | False -> True | `-` -> `M` | none -> 14.01/14.01 | none -> 6.78/6.78 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `nan` | False -> True | False -> True | `-` -> `N` | none -> 4.12/4.12 | none -> 7.26/7.26 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `tobit` | False -> True | False -> True | `-` -> `T` | none -> 7.67/7.67 | none -> 6.29/6.29 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `elska` | False -> True | False -> True | `-` -> `E` | none -> 11.63/11.63 | none -> 12.86/12.86 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `wren` | False -> True | False -> True | `-` -> `W` | none -> 13.81/13.81 | none -> 13.93/13.93 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `kit` | False -> True | False -> True | `-` -> `K` | none -> 8.27/8.27 | none -> 4.75/4.75 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `sook` | False -> True | False -> True | `-` -> `S` | none -> 12.92/12.92 | none -> 4.21/4.21 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `bree` | False -> True | False -> True | `-` -> `B` | none -> 3.08/3.08 | none -> 9.39/9.39 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `coby` | False -> True | False -> True | `-` -> `C` | none -> 5.27/5.27 | none -> 8.45/8.45 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `lyn` | False -> True | False -> True | `-` -> `L` | none -> 11.78/11.78 | none -> 9.51/9.51 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `peg` | False -> True | False -> True | `-` -> `P` | none -> 8.94/8.94 | none -> 12.82/12.82 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `letty` | False -> True | False -> True | `-` -> `L` | none -> 6.50/6.50 | none -> 8.19/8.19 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `ria` | False -> True | False -> True | `-` -> `R` | none -> 4.74/4.74 | none -> 6.96/6.96 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `june` | False -> True | False -> True | `-` -> `J` | none -> 3.93/3.93 | none -> 6.62/6.62 | 10.22 -> 10.22 | 1/2 -> 1/2 |
| `ede` | False -> True | False -> True | `-` -> `E` | none -> 14.04/14.04 | none -> 9.56/9.56 | 10.22 -> 10.22 | 1/2 -> 1/2 |

## Faults fixed, each proved by the drawn output

1. **F1 family crest and family colour (R3/R4):** visible crest 0 -> 43, exact family colour visible 0 -> 43; old hidden crest stays 43/43 in both runs.
2. **F2 first letter (R5/R6):** first-letter badges 0 -> 43, all match the name first letter upper case; badge sits at 106,4 in 18 x 18 inside HERO.
3. **F3 portrait contrast (R8/R9/R10):** neutral edge nodes 0 -> 43; eye/mouth edge contrast 3.08 minimum, hair/collar/fringe edge contrast 3.26 minimum; all 43 pass; eyes under 3:1 before outline 33, mouths 20, hair 40, collar 39.
4. **No duplicate, no overflow, no 132 px look-alike (R11/R12/R13):** duplicates 0 -> 0; full names 43 -> 43; text min contrast 5.42 -> 5.42; UIScale 1 at 132 x 200 and 2 at 264 x 400 in both runs.
