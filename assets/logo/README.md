# Memetic Media wordmark

This folder holds an **original drawing** of the MEMETIC MEDIA wordmark, not a font conversion.

## What shipped

- `memetic-media.svg` — the live header mark (`fill="currentColor"` so it follows the theme: light letters on the dark header, black if the theme is light).
- `memetic-media-on-light.svg` — solid black on a transparent ground, matching the black-on-white look of the reference screenshot.
- `memetic-media-on-dark.svg` — solid white, for the dark header.
- `draw_wordmarks.py` — the geometry that built the paths (rounded strokes, wide all-caps tracking, a circular dot under each M and a circular dot in the A). It does not load, trace, or convert any typeface.

The letters are hand-built SVG paths: constant-width strokes with rounded caps and joins, unioned into filled outlines. The dot motif is original geometry, not a cut-out of a licensed font.

## Why not Space Age or Abnes

Robert’s reference was Space Age (all caps, wide letter-spacing, dotted M’s and A). He later suggested Abnes as a second option, and asked that we not ship a font whose license is not clearly free for commercial or logo use.

Checked 2 December 2026 (America/New_York):

- **Space Age** (Justin Callaghan, [mickeyavenue.com](https://mickeyavenue.com/fonts/spaceage/license.php)) is free for personal, noncommercial use only. A paid commercial license ($18) does include logo and identity use, but only after purchase. The font was not used.
- **Abnes** (177Studio, [DaFont page](https://www.dafont.com/abnes.font)) is a personal-use demo: “NO COMMERCIAL USE ALLOWED.” A paid Standard license ($15) covers limited commercial projects; logo or logotype use is listed on the Extended license ($138). The font was not used.

`abnes-style-variant.svg` is a separate original drawing (bolder, tighter, no dots) made only so the two looks can be compared. It is not used on the site.

See `wordmark-comparison.png` for the side-by-side. If Robert later buys a license, the shipped mark can be swapped.
