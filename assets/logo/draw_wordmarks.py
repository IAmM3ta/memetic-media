#!/usr/bin/env python3
"""Original MEMETiC MEDiA wordmarks — hand-built geometry, not font conversions.

Neither Space Age (Justin Callaghan) nor Abnes (177Studio) grants a clear
free commercial or logo license, so these drawings are original path
constructions and do not trace or convert those fonts' glyphs.

The shipped mark (WideLowStyle) is an original wide, low, monoline lockup
inspired by the look of Robert's reference (rounded-rectangle letters,
a dipping arch on the M, a dotted lowercase i) but drawn from our own
coordinates.
"""
from __future__ import annotations

import math
from pathlib import Path

from shapely.geometry import LineString, Point
from shapely.ops import unary_union

OUT = Path("/workspace/memetic-media-logo")
REPO = Path("/workspace/revenue-audit/r3dbot-work/lithos-footer-fix/memetic-media/assets/logo")


def quad_bezier(p0, p1, p2, n=56):
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        pts.append((
            u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0],
            u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1],
        ))
    return pts


def arc_points(cx, cy, r, a0, a1, n=48):
    """Angles in degrees, 0° = east, counterclockwise, y-up; converted to SVG y-down."""
    pts = []
    for i in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    return pts


def geom_to_d(g):
    if g is None or g.is_empty:
        return ""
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
        else:
            return ""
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


class WideLowStyle:
    """Original wide, low monoline lockup: MEMETiC MEDiA.

    Cap-to-width around 1.6–1.7, thin-to-medium stroke, large-radius
    rounded-rectangle construction, dotted M / i / A. Own coordinates.
    """

    CAP = 100.0
    R = 9.4          # stroke radius
    GAP = 24.0
    WORD = 96.0
    DOT = 10.0       # filled-dot radius (M, i, A)
    X_HEIGHT = 52.0  # visual top of the lowercase-i stem

    def __init__(self):
        self.r = self.R
        self.top = self.R
        self.bot = self.CAP - self.R

    def _dot(self, x, y):
        return Point(x, y).buffer(self.DOT, resolution=48)

    def letter_M(self, x):
        # Two short outer legs + a dipping arch (not a center V).
        w = 168
        r = self.r
        L, Rt, mid = x + r, x + w - r, x + w / 2
        # Control point sits below the curve so the arch sags to ~y=44
        sag_y = 98.0  # deeper dip, closer to the reference arch
        arch = quad_bezier((L, self.top), (mid, sag_y), (Rt, self.top), n=64)
        path = [(L, self.bot)] + arch + [(Rt, self.bot)]
        lines = [LineString(path)]
        # Dot below the arch, between the legs, above the baseline
        arch_mid_y = quad_bezier((L, self.top), (mid, sag_y), (Rt, self.top), n=8)[4][1]
        # visual bottom of arch ≈ arch_mid_y + r; place dot in the opening
        cy = min(self.bot - 2, (arch_mid_y + r + self.bot + self.DOT) / 2)
        # keep a gap under the arch
        cy = max(cy, arch_mid_y + r + self.DOT + 6)
        if cy + self.DOT > self.CAP - 1:
            cy = self.CAP - 1 - self.DOT
        dots = [self._dot(mid, cy)]
        return lines, dots, w

    def letter_E(self, x):
        # Open rounded-rect frame (top, large-radius left join, bottom)
        # plus a shorter middle bar that does not run into the left cap.
        w = 164
        r = self.r
        # Left stadium cap: semicircle on the left, radius = half the inner height
        cap_r = (self.CAP - 2 * r) / 2  # centerline radius ≈ 40.6
        cx = x + r + cap_r
        cy = self.CAP / 2
        # Right ends of the three bars
        right = x + w - r
        # Top bar: from end of left cap (angle 90°) to the right
        left_top = (cx, self.top)  # 90° on the cap
        left_bot = (cx, self.bot)
        cap_pts = arc_points(cx, cy, cap_r, 90, 270, n=36)  # top, around left, to bottom
        frame = [left_top] + cap_pts + [(right, self.bot)]
        # actually cap_pts already starts at top and ends at bottom; then top bar:
        frame = [(right, self.top)] + cap_pts + [(right, self.bot)]
        lines = [LineString(frame)]
        # Middle bar: inset past the left cap's inner edge
        mid_left = cx + r + 6  # past the inner side of the left stroke
        lines.append(LineString([(mid_left, cy), (right, cy)]))
        return lines, [], w

    def letter_T(self, x):
        w = 160
        r = self.r
        # Wide bar, short stem that stops short of the baseline
        stem_end = 58.0  # short stem; visual bottom ≈ 58+R
        lines = [
            LineString([(x + r, self.top), (x + w - r, self.top)]),
            LineString([(x + w / 2, self.top), (x + w / 2, stem_end)]),
        ]
        return lines, [], w

    def letter_i(self, x):
        # Lowercase i: short stem at x-height, round dot above (same motif as M and A)
        w = 2 * self.r  # just the stem thickness, tracking supplies the rest
        cx = x + w / 2
        stem_top = self.X_HEIGHT
        lines = [LineString([(cx, stem_top), (cx, self.bot)])]
        # Dot sits in the space above the stem, top near the cap line
        gap = 7.0
        # prefer just above the stem; pull up so the dot's top meets the cap if it fits
        cy_above_stem = stem_top - gap - self.DOT
        cy_cap = self.DOT + 1
        cy = min(cy_above_stem, cy_cap + 8)
        cy = max(cy, cy_cap)
        # keep a gap above the stem
        cy = min(cy, stem_top - gap - self.DOT)
        dots = [self._dot(cx, cy)]
        return lines, dots, w

    def letter_C(self, x):
        # Open rounded rectangle: top, large-radius left, bottom; open on the right
        w = 164
        r = self.r
        cap_r = (self.CAP - 2 * r) / 2
        cx = x + r + cap_r
        cy = self.CAP / 2
        right = x + w - r
        cap_pts = arc_points(cx, cy, cap_r, 90, 270, n=36)
        frame = [(right, self.top)] + cap_pts + [(right, self.bot)]
        return [LineString(frame)], [], w

    def letter_D(self, x):
        # Rounded box: tighter corners on the left, a full rounded cap on the right
        w = 168
        r = self.r
        rL = 16.0  # soft but still boxier than the right cap
        # Right cap is a semicircle
        cap_r = (self.CAP - 2 * r) / 2
        right_cx = x + w - r - cap_r
        left = x + r
        top, bot = self.top, self.bot
        # Path clockwise from mid-left: up, small top-left corner, top, right cap, bottom, small bot-left, up
        # Top-left corner: from (left, top+rL) to (left+rL, top)
        tl = arc_points(left + rL, top + rL, rL, 180, 90, n=12)
        tr = arc_points(right_cx, self.CAP / 2, cap_r, 90, -90, n=36)
        bl = arc_points(left + rL, bot - rL, rL, -90, -180, n=12)
        path = tl + tr + bl + [tl[0]]  # close back to start
        return [LineString(path)], [], w

    def letter_A(self, x):
        # Wide triangle, rounded apex and feet, filled dot instead of a crossbar
        w = 170
        r = self.r
        apex = (x + w / 2, self.top)
        left = (x + r, self.bot)
        right = (x + w - r, self.bot)
        lines = [LineString([left, apex, right])]
        # Dot in the open counter, below the apex, clear of the legs
        cy = 58.0
        dots = [self._dot(x + w / 2, cy)]
        return lines, dots, w

    def build(self):
        # MEMETiC MEDiA — both i's lowercase
        glyphs = {
            "M": self.letter_M,
            "E": self.letter_E,
            "T": self.letter_T,
            "i": self.letter_i,
            "C": self.letter_C,
            "D": self.letter_D,
            "A": self.letter_A,
        }
        text = ("MEMETiC", "MEDiA")
        x = 0.0
        all_lines, all_dots = [], []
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
    """Original fashion-sans alternative (not shipped). Kept for comparison."""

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
        w = 18.4
        return [self._V(x + w / 2)], w

    def letter_C(self, x):
        w = 70
        cx, cy = x + w / 2, 50
        rad = 50 - self.r
        pts = arc_points(cx, cy, rad, 48, 312, n=52)
        return [LineString(pts)], w

    def letter_A(self, x):
        w = 76
        r = self.r
        apex = (x + w / 2, self.top)
        left = (x + r, self.bot)
        right = (x + w - r, self.bot)

        def interp(p, q, y):
            t = (y - p[1]) / (q[1] - p[1])
            return (p[0] + t * (q[0] - p[0]), y)

        bar_y = 62
        lines = [
            LineString([left, apex]),
            LineString([apex, right]),
            LineString([interp(apex, left, bar_y), interp(apex, right, bar_y)]),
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
            "M": self.letter_M, "E": self.letter_E, "T": self.letter_T,
            "I": self.letter_I, "C": self.letter_C, "A": self.letter_A,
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
        return stroke_union(all_lines, self.r, cap="flat", join="round"), x


def svg_doc(d, minx, miny, w, h, fill, bg=None, pad=18, label="MEMETiC MEDiA"):
    vb_x, vb_y = minx - pad, miny - pad
    vb_w, vb_h = w + 2 * pad, h + 2 * pad
    bg_el = (
        f'<rect x="{vb_x:.2f}" y="{vb_y:.2f}" width="{vb_w:.2f}" height="{vb_h:.2f}" fill="{bg}"/>'
        if bg else ""
    )
    return (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb_x:.2f} {vb_y:.2f} {vb_w:.2f} {vb_h:.2f}" '
        f'role="img" aria-label="{label}">\n'
        f"  <title>{label}</title>\n"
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

    sa, sa_w = WideLowStyle().build()
    ab, ab_w = AbnesStyle().build()
    sa = sa.simplify(0.28, preserve_topology=True).buffer(0)
    ab = ab.simplify(0.28, preserve_topology=True).buffer(0)
    print("WideLow bounds", sa.bounds, "advance", sa_w)
    print("Abnes-style bounds", ab.bounds, "advance", ab_w)

    write_svg(OUT / "memetic-media.svg", sa, "currentColor")
    write_svg(OUT / "memetic-media-on-light.svg", sa, "#000000", bg="#ffffff")
    write_svg(OUT / "memetic-media-on-dark.svg", sa, "#ffffff", bg="#0d0d10")
    write_svg(OUT / "abnes-style-variant.svg", ab, "#000000", bg="#ffffff")
    write_svg(OUT / "abnes-style-on-dark.svg", ab, "#ffffff", bg="#0d0d10")

    d, b = write_svg(REPO / "memetic-media.svg", sa, "currentColor")
    write_svg(REPO / "memetic-media-on-light.svg", sa, "#000000")
    write_svg(REPO / "memetic-media-on-dark.svg", sa, "#ffffff")
    write_svg(REPO / "abnes-style-variant.svg", ab, "#000000")
    print("wrote svgs", "path length", len(d), "bounds", b)


if __name__ == "__main__":
    main()
