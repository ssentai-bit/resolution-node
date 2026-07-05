# Krea2 Resolution Selector

A ComfyUI custom node for picking width/height presets for the **Krea 2** (local turbo) image model.

Krea does not publish exact pixel dimensions per aspect ratio, so this node
computes them from a chosen aspect ratio and a resolution tier, snapping both
sides to a multiple of 16 (turbo requirement) and keeping the long side within
the turbo ~1K–2K range.

## Node

**Krea2 Resolution Selector** (category `Krea2`)

| Input | Values | Notes |
|---|---|---|
| `aspect_ratio` | 1:1, 4:3, 3:2, 16:9, 2.35:1, 4:5, 2:3, 9:16 | Official Krea 2 Large set |
| `resolution` | 1K, 1.5K, 2K | Long-side length in px |
| `orientation` | as-listed, landscape, portrait | Swaps w/h |

**Outputs:** `width` (INT), `height` (INT)

Wire `width`/`height` into your EmptyLatent node (use the one matching Krea 2's
FLUX 2 VAE latent format in your workflow).

## Install

Copy this folder into `ComfyUI/custom_nodes/`, then restart ComfyUI. No
dependencies beyond the Python standard library.

## Example outputs

| Tier | 1:1 | 16:9 | 2.35:1 | 9:16 |
|---|---|---|---|---|
| 1K | 1024×1024 | 1024×576 | 1024×512 | 576×1024 |
| 1.5K | 1536×1536 | 1536×864 | 1536×656 | 864×1536 |
| 2K | 2048×2048 | 2048×1152 | 2048×864 | 1152×2048 |

## Note

Snapping to /16 causes minor ratio drift on some presets
(e.g. 1K 3:2 = 1024×688; true 3:2 = 1024×683). Unavoidable with the /16 rule.
