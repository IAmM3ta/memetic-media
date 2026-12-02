# MEMETiC MEDiA wordmark

This folder holds an **original drawing** of the studio wordmark, not a font conversion.

The lockup reads **MEMETiC MEDiA**: all letters uppercase except both i's, which are lowercase.

## What shipped

- `memetic-media.svg` — the live header mark (`fill="currentColor"` so it follows the theme: light letters on the dark header, black if the theme is light).
- `memetic-media-on-light.svg` — solid black on a transparent ground, matching the black-on-white look of the reference.
- `memetic-media-on-dark.svg` — solid white, for the dark header.
- `draw_wordmarks.py` — the geometry that built the paths from our own coordinates. It does not load, trace, or convert any typeface.

Construction (wide, low, monoline, large-radius rounded-rectangle forms):

- **M** — two short outer legs and a dipping arch across the top (not a center V), with a circular dot below the arch, between the legs.
- **E** — three horizontal bars with a large rounded left join; the middle bar is shorter and does not run into the left cap.
- **T** — a wide top bar with a short stem that stops short of the baseline.
- **i** — a short stem at x-height and a round dot above it, the same motif as the dots under the M's and in the A.
- **C** — an open rounded rectangle.
- **D** — a rounded box (tighter corners on the left, a full rounded cap on the right).
- **A** — a wide triangle with rounded legs and a circular dot inside instead of a crossbar.
- Wide tracking, all caps except the two i's.

## Why not Space Age or Abnes

Robert’s reference was Space Age in all caps, later with a preference for lowercase i's, and he also suggested Abnes. He asked that we not ship a font whose license is not clearly free for commercial or logo use.

Checked 2 December 2026 (America/New_York):

- **Space Age** (Justin Callaghan, [mickeyavenue.com](https://mickeyavenue.com/fonts/spaceage/license.php)) is free for personal, noncommercial use only. A paid commercial license ($18) does include logo and identity use, but only after purchase. The font was not used and its glyphs were not traced.
- **Abnes** (177Studio, [DaFont page](https://www.dafont.com/abnes.font)) is a personal-use demo: “NO COMMERCIAL USE ALLOWED.” A paid Standard license ($15) covers limited commercial projects; logo or logotype use is listed on the Extended license ($138). The font was not used.

`abnes-style-variant.svg` is a separate original drawing made only so the two looks can be compared. It is not used on the site.

See `wordmark-comparison.png` for the side-by-side, including a crop of Robert’s reference at the top. If he later buys a license, the shipped mark can be swapped.
