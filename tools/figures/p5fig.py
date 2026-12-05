"""Shared drawing helpers for the Paper 5 figures (phone-friendly redraw, Dec 2026).

Every figure is an SVG about 640 px wide (shown at 640 px in the lessons, so 1 SVG px = 1 screen px
on a laptop), rendered to PNG with rsvg-convert -z 2. All text is Liberation Sans bold, 20 px or larger.
Every text item is measured with the real font and its box recorded, so check() can report any two
labels that overlap, any label that leaves the canvas, and any label that sits on a registered mark.
"""
import os, subprocess, math
import numpy as np
from PIL import ImageFont

NAVY = "#141033"; ORANGE = "#E67E22"; BLUE = "#3182CE"; RED = "#C0392B"; GREEN = "#2F855A"; GREY = "#718096"
INK = "#2D3748"
LIGHT = {BLUE: "#EBF4FB", ORANGE: "#FDF1E6", GREEN: "#E9F5EE", RED: "#FBEAE8", NAVY: "#EEF0F6", GREY: "#F1F3F6"}
FONT = "Liberation Sans"
_TTF = {True: "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        False: "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"}
_cache = {}
MIN_SIZE = 20

def tw(s, size, bold=True):
    """Width in px of string s at the given font size."""
    key = (size, bold)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(_TTF[bold], size * 4)
    return _cache[key].getlength(s) / 4.0

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def num(v, dp=None):
    """Format a number with a true minus sign."""
    s = ("%g" % v) if dp is None else ("%.*f" % (dp, v))
    return s.replace("-", "−")

class Fig:
    def __init__(self, W=640, H=480):
        self.W, self.H = W, H
        self.items = []
        self.boxes = []      # (x0, y0, x1, y1, label) for every text item
        self.marks = []      # (x0, y0, x1, y1, label) for dots and other marks text must avoid

    def add(self, s):
        self.items.append(s)

    # ---------- text ----------
    def text(self, x, y, s, size=20, color=NAVY, anchor="middle", bold=True, italic=False, halo=True, check=True):
        assert size >= MIN_SIZE, "text below %d px: %r" % (MIN_SIZE, s)
        st = ' stroke="#ffffff" stroke-width="5" stroke-linejoin="round" paint-order="stroke"' if halo else ""
        self.add('<text x="%.1f" y="%.1f" font-family="%s" font-size="%s" font-weight="%s"%s fill="%s" text-anchor="%s"%s>%s</text>'
                 % (x, y, FONT, size, "bold" if bold else "normal", ' font-style="italic"' if italic else "",
                    color, anchor, st, esc(s)))
        w = tw(s, size, bold)
        x0 = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        if check:
            self.boxes.append((x0, y - 0.74 * size, x0 + w, y + 0.22 * size, s))
        return w

    def wrap(self, x, y, s, width, size=20, color=NAVY, anchor="middle", lh=None, bold=True, **kw):
        """Word-wrap s into lines no wider than width; returns the baseline y after the last line."""
        lh = lh or round(size * 1.3)
        lines, cur = [], ""
        for word in s.split(" "):
            t = (cur + " " + word).strip()
            if tw(t, size, bold) <= width or not cur:
                cur = t
            else:
                lines.append(cur); cur = word
        lines.append(cur)
        for i, ln in enumerate(lines):
            self.text(x, y + i * lh, ln, size, color, anchor, bold, **kw)
        return y + (len(lines) - 1) * lh

    def title(self, t, sub=None, y=36):
        y = self.wrap(self.W / 2, y, t, self.W - 30, 24, NAVY)
        if sub:
            y = self.wrap(self.W / 2, y + 30, sub, self.W - 30, 20, GREY)
        return y

    # ---------- shapes ----------
    def rect(self, x, y, w, h, fill="none", stroke=NAVY, sw=2, rx=0, dash=None, opacity=None):
        self.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%s" fill="%s"%s stroke="%s" stroke-width="%s"%s/>'
                 % (x, y, w, h, rx, fill, (' fill-opacity="%s"' % opacity) if opacity is not None else "", stroke, sw,
                    (' stroke-dasharray="%s"' % dash) if dash else ""))

    def card(self, x, y, w, h, color=BLUE, sw=2.5):
        self.rect(x, y, w, h, LIGHT.get(color, "#ffffff"), color, sw, rx=10)

    def line(self, x1, y1, x2, y2, color=NAVY, sw=2, dash=None, cap="butt"):
        self.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="%s"%s/>'
                 % (x1, y1, x2, y2, color, sw, cap, (' stroke-dasharray="%s"' % dash) if dash else ""))

    def poly(self, pts, color=NAVY, sw=3, fill="none", dash=None, opacity=None):
        self.add('<polyline points="%s" fill="%s"%s stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"%s/>'
                 % (" ".join("%.1f,%.1f" % p for p in pts), fill, (' fill-opacity="%s"' % opacity) if opacity is not None else "",
                    color, sw, (' stroke-dasharray="%s"' % dash) if dash else ""))

    def polygon(self, pts, fill, opacity=1, stroke="none", sw=0):
        self.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s"/>'
                 % (" ".join("%.1f,%.1f" % p for p in pts), fill, opacity, stroke, sw))

    def arrow(self, x1, y1, x2, y2, color=NAVY, sw=2.5, head=12):
        ang = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * 0.8 * math.cos(ang), y2 - head * 0.8 * math.sin(ang)
        self.line(x1, y1, bx, by, color, sw)
        p1 = (x2 - head * math.cos(ang - 0.42), y2 - head * math.sin(ang - 0.42))
        p2 = (x2 - head * math.cos(ang + 0.42), y2 - head * math.sin(ang + 0.42))
        self.polygon([(x2, y2), p1, p2], color)

    def dot(self, x, y, color=BLUE, r=7, hollow=False, mark=True):
        self.add('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="%s" stroke-width="2.5"/>'
                 % (x, y, r, "#ffffff" if hollow else color, color))
        if mark:
            self.marks.append((x - r, y - r, x + r, y + r, "dot"))

    def circle(self, x, y, r, color=RED, sw=3):
        self.add('<circle cx="%.1f" cy="%.1f" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, color, sw))

    def cross(self, x, y, color=RED, s=9, sw=4):
        self.line(x - s, y - s, x + s, y + s, color, sw, cap="round")
        self.line(x - s, y + s, x + s, y - s, color, sw, cap="round")
        self.marks.append((x - s, y - s, x + s, y + s, "cross"))

    def mark(self, x0, y0, x1, y1, label="mark"):
        """Register an area (e.g. a bar top) that text must not overlap."""
        self.marks.append((min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), label))

    # ---------- output ----------
    def svg(self):
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
                '<rect width="%d" height="%d" fill="#ffffff"/>%s</svg>'
                % (self.W, self.H, self.W, self.H, self.W, self.H, "".join(self.items)))

    def check(self, name=""):
        probs = []
        b = self.boxes
        for i in range(len(b)):
            x0, y0, x1, y1, s = b[i]
            if x0 < 2 or x1 > self.W - 2 or y0 < 2 or y1 > self.H - 2:
                probs.append("off canvas: %r" % s)
            for j in range(i + 1, len(b)):
                X0, Y0, X1, Y1, S = b[j]
                if x0 < X1 - 1 and X0 < x1 - 1 and y0 < Y1 - 1 and Y0 < y1 - 1:
                    probs.append("overlap: %r / %r" % (s, S))
            for (X0, Y0, X1, Y1, S) in self.marks:
                if x0 < X1 - 1 and X0 < x1 - 1 and y0 < Y1 - 1 and Y0 < y1 - 1:
                    probs.append("text on %s: %r" % (S, s))
        for p in probs:
            print("  CHECK %s: %s" % (name, p))
        return probs

    def save(self, path):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        probs = self.check(os.path.basename(path))
        svgp = path[:-4] + ".svg"
        open(svgp, "w").write(self.svg())
        subprocess.run(["rsvg-convert", "-z", "2", svgp, "-o", path], check=True)
        os.remove(svgp)
        print("saved %s (%dx%d)%s" % (path, self.W, self.H, "" if not probs else "  [%d issues]" % len(probs)))
        return probs


class Axes:
    """A plotting panel: box = (x0, y0, w, h) in px; xr, yr = data ranges."""
    def __init__(self, fig, box, xr, yr):
        self.f = fig; self.x0, self.y0, self.w, self.h = box; self.xr, self.yr = xr, yr

    def X(self, x): return self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w
    def Y(self, y): return self.y0 + self.h - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h

    def grid(self, xs=(), ys=()):
        for x in xs:
            self.f.line(self.X(x), self.y0, self.X(x), self.y0 + self.h, "#E2E8F0", 1.5)
        for y in ys:
            self.f.line(self.x0, self.Y(y), self.x0 + self.w, self.Y(y), "#E2E8F0", 1.5)

    def xaxis(self, ticks, label=None, fmt=None, minor=(), size=20, label_dy=60, at=None, arrow=True):
        f = self.f
        ay = self.Y(self.yr[0]) if at is None else self.Y(at)
        f.line(self.x0, ay, self.x0 + self.w + (10 if arrow else 0), ay, NAVY, 2.5)
        if arrow:
            f.polygon([(self.x0 + self.w + 20, ay), (self.x0 + self.w + 8, ay - 6), (self.x0 + self.w + 8, ay + 6)], NAVY)
        for t in minor:
            f.line(self.X(t), ay, self.X(t), ay + 5, NAVY, 1.5)
        for t in ticks:
            f.line(self.X(t), ay, self.X(t), ay + 9, NAVY, 2)
            f.text(self.X(t), ay + 30, fmt(t) if fmt else num(t), size, INK)
        if label:
            f.text(self.x0 + self.w / 2, ay + label_dy, label, size, NAVY)

    def yaxis(self, ticks, label=None, fmt=None, size=20, arrow=True, label_pos="top"):
        f = self.f
        ax = self.X(self.xr[0])
        f.line(ax, self.y0 + self.h, ax, self.y0 - (10 if arrow else 0), NAVY, 2.5)
        if arrow:
            f.polygon([(ax, self.y0 - 20), (ax - 6, self.y0 - 8), (ax + 6, self.y0 - 8)], NAVY)
        for t in ticks:
            f.line(ax - 9, self.Y(t), ax, self.Y(t), NAVY, 2)
            f.text(ax - 13, self.Y(t) + 7, fmt(t) if fmt else num(t), size, INK, "end")
        if label:
            f.text(ax - 4 if label_pos == "top" else ax, self.y0 - 30, label, size, NAVY, "start")

    def bar(self, a, b, h, color=BLUE, fill=None, sw=2.5, opacity=1):
        self.f.rect(self.X(a), self.Y(h), self.X(b) - self.X(a), self.Y(self.yr[0]) - self.Y(h),
                    fill or LIGHT.get(color, "#ffffff"), color, sw, opacity=opacity)

    def poly(self, xs, ys, color=NAVY, sw=3, dash=None):
        self.f.poly([(self.X(x), self.Y(y)) for x, y in zip(xs, ys)], color, sw, dash=dash)

    def dot(self, x, y, color=NAVY, r=6.5, hollow=False, mark=True):
        self.f.dot(self.X(x), self.Y(y), color, r, hollow, mark)

    def hline(self, y, x1, x2, color=ORANGE, sw=2.5, dash="8,6"):
        self.f.line(self.X(x1), self.Y(y), self.X(x2), self.Y(y), color, sw, dash)

    def vline(self, x, y1, y2, color=ORANGE, sw=2.5, dash="8,6"):
        self.f.line(self.X(x), self.Y(y1), self.X(x), self.Y(y2), color, sw, dash)


def legend(fig, x, y, entries, size=20, maxw=None, kind="line"):
    """Colour key row(s): entries = [(color, label, dash)]. kind = 'line', 'dot' or 'box'. Returns the last baseline."""
    cx, cy = x, y
    maxw = maxw or fig.W - x - 10
    for color, lab, dash in entries:
        w = 44 + tw(lab, size)
        if cx + w > x + maxw and cx > x:
            cx = x; cy += 30
        if kind == "line":
            fig.line(cx, cy - 7, cx + 34, cy - 7, color, 4, dash)
        elif kind == "dot":
            fig.dot(cx + 17, cy - 7, color, 7, mark=False)
        else:
            fig.rect(cx + 4, cy - 18, 26, 20, LIGHT.get(color, "#fff"), color, 2.5)
        fig.text(cx + 42, cy, lab, size, color, "start")
        cx += w + 22
    return cy


def boxplot(fig, X, yc, five, color=BLUE, h=44, outliers=(), sw=3):
    """Draw a box-and-whisker plot at centre height yc; X maps data to px; five = (min, Q1, med, Q3, max)."""
    lo, q1, m, q3, hi = five
    fig.line(X(lo), yc, X(q1), yc, color, sw)
    fig.line(X(q3), yc, X(hi), yc, color, sw)
    fig.line(X(lo), yc - h * 0.32, X(lo), yc + h * 0.32, color, sw)
    fig.line(X(hi), yc - h * 0.32, X(hi), yc + h * 0.32, color, sw)
    fig.rect(X(q1), yc - h / 2, X(q3) - X(q1), h, LIGHT.get(color, "#fff"), color, sw)
    fig.line(X(m), yc - h / 2, X(m), yc + h / 2, color, sw + 1)
    for o in outliers:
        fig.cross(X(o), yc, RED)


def lines_of(s, width, size=20, bold=True):
    out, cur = [], ""
    for para in s.split("\n"):
        cur = ""
        for word in para.split(" "):
            t = (cur + " " + word).strip()
            if tw(t, size, bold) <= width or not cur:
                cur = t
            else:
                out.append(cur); cur = word
        out.append(cur)
    return out


def textcard(fig, x, y, w, head=None, body=None, color=BLUE, size=20, body_color=INK, pad=14, lh=None,
             align="middle", h=None, head_color=None):
    """A rounded card with an optional bold heading and wrapped body text. Returns the card's bottom y."""
    lh = lh or round(size * 1.32)
    hl = lines_of(head, w - 2 * pad, size) if head else []
    bl = lines_of(body, w - 2 * pad, size) if body else []
    need = pad + (len(hl) + len(bl)) * lh + pad - (lh - size) + 4
    hh = max(h or 0, need)
    fig.card(x, y, w, hh, color)
    tx = {"middle": x + w / 2, "start": x + pad}[align]
    cy = y + pad + size * 0.9 + (hh - need) / 2
    for ln in hl:
        fig.text(tx, cy, ln, size, head_color or color, align, halo=False); cy += lh
    for ln in bl:
        fig.text(tx, cy, ln, size, body_color, align, halo=False); cy += lh
    return y + hh


def fit_height(fig, bottom, pad=16):
    fig.H = int(math.ceil(bottom + pad))


def tree(f, x0, x1, x2, top, gap, first, second, right=None, rx=630, size=20, line=GREY):
    """Two-stage probability tree. first = [(name, p, colour)]; second = [[(name, p, colour), ...] per first branch].
    Leaves are spaced gap apart from y = top; right = optional text for each leaf, right-aligned at rx.
    Returns the y of the last leaf."""
    leaves = []
    i = 0
    for k, (n1, p1, c1) in enumerate(first):
        ys = [top + (i + j) * gap for j in range(len(second[k]))]
        i += len(second[k])
        leaves.append(ys)
    ymid = (leaves[0][0] + leaves[-1][-1]) / 2
    f.dot(x0, ymid, NAVY, 7, mark=False)

    def branch(xa, ya, xb, yb, p, col):
        f.line(xa, ya, xb, yb, line, 2.5)
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        up = yb < ya
        f.text(mx - (8 if up else -8) * 0, my - 12 if up else my + 28, p, size, col)

    k_leaf = 0
    for k, (n1, p1, c1) in enumerate(first):
        y1 = sum(leaves[k]) / len(leaves[k])
        branch(x0 + 6, ymid, x1 - 8, y1, p1, c1)
        w1 = f.text(x1, y1 + 7, n1, size, c1, "start")
        for j, (n2, p2, c2) in enumerate(second[k]):
            y2 = leaves[k][j]
            branch(x1 + w1 + 8, y1, x2 - 8, y2, p2, c2)
            f.text(x2, y2 + 7, n2, size, c2, "start")
            if right:
                r = right[k_leaf]
                if isinstance(r, tuple):
                    f.text(rx, y2 + 7, r[0], size, r[1], "end")
                else:
                    f.text(rx, y2 + 7, r, size, NAVY, "end")
            k_leaf += 1
    return leaves[-1][-1]


def venn(f, cx1, cx2, cy, r, c1=BLUE, c2=ORANGE, fill=True):
    for cx, c in ((cx1, c1), (cx2, c2)):
        f.add('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="3"/>'
              % (cx, cy, r, LIGHT[c] if fill else "none", 0.6 if fill else 0, c))
