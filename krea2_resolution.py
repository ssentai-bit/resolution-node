"""Krea2 Resolution Selector - ComfyUI custom node.

Picks a width/height for the Krea 2 (local turbo) model from a supported
aspect ratio plus a resolution tier. Krea does not publish exact pixel
dimensions per ratio, so this node computes them from a target pixel-area
budget and snaps both sides to a multiple of 16 (turbo requirement).

Supported aspect ratios come from the Krea 2 Large spec:
    1:1, 4:3, 3:2, 16:9, 2.35:1, 4:5, 2:3, 9:16
Turbo resolution range is ~1K-2K.
"""

import math

# aspect_ratio label -> (w, h) ratio components
RATIOS = {
    "1:1": (1, 1),
    "4:3": (4, 3),
    "3:2": (3, 2),
    "16:9": (16, 9),
    "2.35:1": (2.35, 1),
    "4:5": (4, 5),
    "2:3": (2, 3),
    "9:16": (9, 16),
}

# resolution tier -> long-side length in pixels (turbo generates ~1K-2K)
TIERS = {
    "1K":   1024,
    "1.5K": 1536,
    "2K":   2048,
}

SNAP = 16          # turbo pads dims up to a multiple of 16
MIN_SIDE = 512     # floor so extreme ratios stay usable


def _snap(v):
    """Round v to nearest multiple of SNAP, keep >= MIN_SIDE."""
    v = int(round(v / SNAP)) * SNAP
    return max(MIN_SIDE, v)


def compute(ratio_key, tier_key, orientation):
    rw, rh = RATIOS[ratio_key]
    if orientation == "landscape" and rw < rh:
        rw, rh = rh, rw
    elif orientation == "portrait" and rw > rh:
        rw, rh = rh, rw
    # else "as-listed": leave ratio untouched

    r = rw / rh
    long = TIERS[tier_key]      # long side never exceeds this
    if r >= 1:                  # landscape / square: width is long side
        w, h = long, long / r
    else:                       # portrait: height is long side
        w, h = long * r, long
    return _snap(w), _snap(h)


class Krea2ResolutionSelector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "aspect_ratio": (list(RATIOS.keys()),),
                "resolution": (list(TIERS.keys()), {"default": "1K"}),
                "orientation": (["as-listed", "landscape", "portrait"],
                                {"default": "as-listed"}),
            }
        }

    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")
    FUNCTION = "run"
    CATEGORY = "Krea2"

    def run(self, aspect_ratio, resolution, orientation):
        w, h = compute(aspect_ratio, resolution, orientation)
        return (w, h)


NODE_CLASS_MAPPINGS = {
    "Krea2ResolutionSelector": Krea2ResolutionSelector,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "Krea2ResolutionSelector": "Krea2 Resolution Selector",
}
