#!/usr/bin/env python3
"""Original MEMETIC MEDIA wordmarks — hand-built geometry, not font conversions.

Neither Space Age (Justin Callaghan) nor Abnes (177Studio) grants a clear
free commercial or logo license, so these drawings are original path
constructions (rounded or squared stroke geometry) and do not trace or
convert those fonts' glyphs.
"""
from __future__ import annotations

import math
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon, MultiPolygon
from shapely.ops import unary_union

OUT = Path("/workspace/memetic-media-logo")
REPO = Path("/workspace/revenue-audit/r3dbot-work/lithos-footer-fix/memetic-media/assets/logo")


def arc_points(cx, cy, r, a0, a1, n=48):
    """Angles in degrees, 0° = east, counterclockwise, y-up; converted to SVG y-down."""
    pts = []
    for i in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    return pts


def geom_to_d(g):
    if g.is_empty:
        return ""
    polys = []
    if g.geom_type == "Polygon":
        polys = [g]
    elif g.geom_type == "MultiPolygon":
        polys = list(g.geoms)
    else:
        g = g.buffer(0)
        if g.geom_type == "Polygon":
            polys = [g]
        elif g.geom_type == "MultiPolygon":
            polys = list(g.geoms)
    parts = []

    def ring(coords):
        pts = list(coords)
        s = [f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"]
        for x, y in pts[1:]:
            s.append(f"L{x:.2f},{y:.2f}")
        s.append("Z")
        return " ".join(s)

    for p in polys:
        parts.append(ring(p.exterior.coords))
        for h in p.interiors:
            parts.append(ring(h.coords))
    return " ".join(parts)


def stroke_union(lines, radius, cap="round", join="round"):
    cap_s = {"round": 1, "flat": 2, "square": 3}[cap]
    join_s = {"round": 1, "mitre": 2, "bevel": 3}[join]
    bufs = [
        ln.buffer(radius, cap_style=cap_s, join_style=join_s, resolution=32, mitre_limit=3)
        for ln in lines
        if ln is not None and not ln.is_empty
    ]
    return unary_union(bufs)


# ----- Space Age-style original: rounded terminals, wide tracking, dots -----
# Cap height 100. Centerlines inset by radius so visual caps sit on y=0..100.


class SpaceAgeStyle:
    R = 7.0
    GAP = 34.0
    WORD = 86.0
    DOT = 6.2
    DOT_GAP = 10.0  # space between baseline and top of hanging dot

    def __init__(self):
        self.r = self.R
        self.top = self.R
        self.bot = 100 - self.R

    def _V(self, x):
        return LineString([(x, self.top), (x, self.bot)])

    def letter_M(self, x):
        w = 82
        r = self.r
        L, mid, Rt = x + r, x + w / 2, x + w - r
        lines = [
            LineString([(L, self.bot), (L, self.top)]),
            LineString([(L, self.top), (mid, self.bot)]),
            LineString([(mid, self.bot), (Rt, self.top)]),
            LineString([(Rt, self.top), (Rt, self.bot)]),
        ]
        # Dot hangs under the M, centered on the letter
        cy = 100 + self.DOT_GAP + self.DOT
        dots = [Point(mid, cy).buffer(self.DOT, resolution=40)]
        return lines, dots, w

    def letter_E(self, x):
        w = 54
        r = self.r
        lines = [
            self._V(x + r),
            LineString([(x + r, self.top), (x + w - r, self.top)]),
            LineString([(x + r, 50), (x + w * 0.78 - r, 50)]),
            LineString([(x + r, self.bot), (x + w - r, self.bot)]),
        ]
        return lines, [], w

    def letter_T(self, x):
        w = 58
        r = self.r
        lines = [
            LineString([(x + r, self.top), (x + w - r, self.top)]),
            LineString([(x + w / 2, self.top), (x + w / 2, self.bot)]),
        ]
        return lines, [], w

    def letter_I(self, x):
        w = 14
        return [self._V(x + w / 2)], [], w

    def letter_C(self, x):
        w = 64
        cx, cy = x + w / 2, 50
        rad = 50 - self.r
        # Open on the right: from ~52° to ~-52° going the long way (CCW from 52 to 308)
        pts = arc_points(cx, cy, rad, 50, 310, n=52)
        return [LineString(pts)], [], w

    def letter_A(self, x):
        w = 74
        r = self.r
        apex = (x + w / 2, self.top)
        left = (x + r, self.bot)
        right = (x + w - r, self.bot)
        lines = [LineString([left, apex]), LineString([apex, right])]
        # Discrete circular dot in the open counter of the A (not a cut-out of a font glyph)
        # Place below the apex, clear of the strokes
        dot_r = 6.8
        # Distance from apex down along the altitude; keep a gap from the inner stroke edges
        cy = self.top + 38
        dots = [Point(x + w / 2, cy).buffer(dot_r, resolution=40)]
        return lines, dots, w

    def letter_D(self, x):
        w = 64
        r = self.r
        # Vertical stem plus a D-bowl from top to bottom on the right
        stem_x = x + r
        lines = [self._V(stem_x)]
        cx = stem_x
        cy = 50
        rad = 50 - r
        # Semi-ellipse-ish: half circle to the right, from 90° (top) to -90° (bottom) clockwise
        # clockwise from 90 to -90 is 90 -> 0 -> -90
        pts = arc_points(cx, cy, rad, 90, -90, n=40)
        # Attach at stem
        lines.append(LineString(pts))
        return lines, [], w

    def build(self):
        glyphs = {
            "M": self.letter_M,
            "E": self.letter_E,
            "T": self.letter_T,
            "I": self.letter_I,
            "C": self.letter_C,
            "A": self.letter_A,
            "D": self.letter_D,
        }
        text = ("MEMETIC", "MEDIA")
        x = 0
        all_lines = []
        all_dots = []
        for wi, word in enumerate(text):
            if wi:
                x += self.WORD
            for i, ch in enumerate(word):
                if i:
                    x += self.GAP
                lines, dots, w = glyphs[ch](x)
                all_lines.extend(lines)
                all_dots.extend(dots)
                x += w
        body = stroke_union(all_lines, self.r, cap="round", join="round")
        marks = unary_union(all_dots) if all_dots else None
        g = unary_union([body, marks]) if marks is not None else body
        return g, x


class AbnesStyle:
    """Original fashion-sans construction (sharp/square terminals, tighter tracking, no dots).

    Not a conversion of Abnes glyphs. Inspired only by the public description of a
    classy modern bold all-caps sans, as an alternative lockup for comparison.
    """

    R = 9.2
    GAP = 16.0
    WORD = 48.0

    def __init__(self):
        self.r = self.R
        self.top = self.R
        self.bot = 100 - self.R

    def _V(self, x):
        return LineString([(x, self.top), (x, self.bot)])

    def letter_M(self, x):
        w = 86
        r = self.r
        L, mid, Rt = x + r, x + w / 2, x + w - r
        # Fashion M: verticals + a shallower crotch (doesn't reach the baseline)
        crotch_y = 100 - r - 8
        lines = [
            LineString([(L, self.bot), (L, self.top)]),
            LineString([(L, self.top), (mid, crotch_y)]),
            LineString([(mid, crotch_y), (Rt, self.top)]),
            LineString([(Rt, self.top), (Rt, self.bot)]),
        ]
        return lines, w

    def letter_E(self, x):
        w = 58
        r = self.r
        mid_w = w * 0.82
        lines = [
            self._V(x + r),
            LineString([(x + r, self.top), (x + w - r, self.top)]),
            LineString([(x + r, 50), (x + mid_w - r, 50)]),
            LineString([(x + r, self.bot), (x + w - r, self.bot)]),
        ]
        return lines, w

    def letter_T(self, x):
        w = 62
        r = self.r
        lines = [
            LineString([(x + r, self.top), (x + w - r, self.top)]),
            LineString([(x + w / 2, self.top), (x + w / 2, self.bot)]),
        ]
        return lines, w

    def letter_I(self, x):
        # Slightly wider stem than a monoline I, still a single stem (no serifs)
        w = 18.4
        return [self._V(x + w / 2)], w

    def letter_C(self, x):
        w = 70
        cx, cy = x + w / 2, 50
        rad = 50 - self.r
        # Slightly tighter aperture than the rounded variant
        pts = arc_points(cx, cy, rad, 48, 312, n=52)
        return [LineString(pts)], w

    def letter_A(self, x):
        w = 76
        r = self.r
        apex = (x + w / 2, self.top)
        left = (x + r, self.bot)
        right = (x + w - r, self.bot)
        # Conventional crossbar (no decorative dot)
        # Intersect diagonals at a mid height for a bar
        # Parametrize: y=62 from top... bar at y=62
        bar_y = 62
        # x on left diagonal at bar_y
        # left: (apex to left), t = (bar_y - apex_y)/(left_y - apex_y)
        def interp(p, q, y):
            t = (y - p[1]) / (q[1] - p[1])
            return (p[0] + t * (q[0] - p[0]), y)

        p1 = interp(apex, left, bar_y)
        p2 = interp(apex, right, bar_y)
        lines = [
            LineString([left, apex]),
            LineString([apex, right]),
            LineString([p1, p2]),
        ]
        return lines, w

    def letter_D(self, x):
        w = 68
        r = self.r
        stem_x = x + r
        lines = [self._V(stem_x)]
        pts = arc_points(stem_x, 50, 50 - r, 90, -90, n=40)
        lines.append(LineString(pts))
        return lines, w

    def build(self):
        glyphs = {
            "M": self.letter_M,
            "E": self.letter_E,
            "T": self.letter_T,
            "I": self.letter_I,
            "C": self.letter_C,
            "A": self.letter_A,
            "D": self.letter_D,
        }
        text = ("MEMETIC", "MEDIA")
        x = 0
        all_lines = []
        for wi, word in enumerate(text):
            if wi:
                x += self.WORD
            for i, ch in enumerate(word):
                if i:
                    x += self.GAP
                lines, w = glyphs[ch](x)
                all_lines.extend(lines)
                x += w
        g = stroke_union(all_lines, self.r, cap="flat", join="round")
        return g, x


def svg_doc(d, minx, miny, w, h, fill, bg=None, pad=18):
    vb_x, vb_y = minx - pad, miny - pad
    vb_w, vb_h = w + 2 * pad, h + 2 * pad
    bg_el = f'<rect x="{vb_x:.2f}" y="{vb_y:.2f}" width="{vb_w:.2f}" height="{vb_h:.2f}" fill="{bg}"/>' if bg else ""
    return (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb_x:.2f} {vb_y:.2f} {vb_w:.2f} {vb_h:.2f}" '
        f'role="img" aria-label="Memetic Media">\n'
        f"  <title>Memetic Media</title>\n"
        f"  {bg_el}\n"
        f'  <path fill="{fill}" d="{d}"/>\n'
        f"</svg>\n"
    )


def bounds(g):
    minx, miny, maxx, maxy = g.bounds
    return minx, miny, maxx - minx, maxy - miny


def write_svg(path, g, fill, bg=None):
    d = geom_to_d(g)
    minx, miny, w, h = bounds(g)
    path.write_text(svg_doc(d, minx, miny, w, h, fill, bg))
    return d, (minx, miny, w, h)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    REPO.mkdir(parents=True, exist_ok=True)

    sa, sa_w = SpaceAgeStyle().build()
    ab, ab_w = AbnesStyle().build()
    print("Space Age-style bounds", sa.bounds, "advance", sa_w)
    print("Abnes-style bounds", ab.bounds, "advance", ab_w)

    sa = sa.simplify(0.28, preserve_topology=True).buffer(0)
    ab = ab.simplify(0.28, preserve_topology=True).buffer(0)
    # Source / on-light (black) and on-dark (white) for the shipped mark
    write_svg(OUT / "memetic-media.svg", sa, "currentColor")
    write_svg(OUT / "memetic-media-on-light.svg", sa, "#000000", bg="#ffffff")
    write_svg(OUT / "memetic-media-on-dark.svg", sa, "#ffffff", bg="#0d0d10")
    write_svg(OUT / "abnes-style-variant.svg", ab, "#000000", bg="#ffffff")
    write_svg(OUT / "abnes-style-on-dark.svg", ab, "#ffffff", bg="#0d0d10")

    # Header-ready currentColor copy (no background)
    d, b = write_svg(REPO / "memetic-media.svg", sa, "currentColor")
    write_svg(REPO / "memetic-media-on-light.svg", sa, "#000000")
    write_svg(REPO / "memetic-media-on-dark.svg", sa, "#ffffff")
    write_svg(REPO / "abnes-style-variant.svg", ab, "#000000")
    print("wrote svgs", "path length", len(d), "bounds", b)


if __name__ == "__main__":
    main()
