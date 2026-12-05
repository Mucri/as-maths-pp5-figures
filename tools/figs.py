"""SVG figure helpers: every curve is plotted from computed points (numpy).
Render to PNG with rsvg-convert -z 2. House colours, Liberation Sans bold labels."""
import numpy as np, subprocess, os

NAVY = "#141033"; ORANGE = "#E67E22"; BLUE = "#3182CE"; RED = "#C0392B"; GREEN = "#2F855A"; GREY = "#718096"
FONT = "Liberation Sans"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

class Fig:
    def __init__(self, W, H):
        self.W, self.H = W, H
        self.items = []
    def add(self, s):
        self.items.append(s)
    def text(self, x, y, s, size=20, color=NAVY, anchor="middle", bold=True, italic=False, halo=True):
        st = ' stroke="#ffffff" stroke-width="5" paint-order="stroke"' if halo else ""
        self.add('<text x="%.1f" y="%.1f" font-family="%s" font-size="%s" font-weight="%s" %s fill="%s" text-anchor="%s"%s>%s</text>'
                 % (x, y, FONT, size, "bold" if bold else "normal", 'font-style="italic"' if italic else "", color, anchor, st, esc(s)))
    def svg(self):
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
                '<rect width="%d" height="%d" fill="#ffffff"/>%s</svg>' % (self.W, self.H, self.W, self.H, self.W, self.H, "".join(self.items)))
    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        svgp = path[:-4] + ".svg"
        open(svgp, "w").write(self.svg())
        subprocess.run(["rsvg-convert", "-z", "2", svgp, "-o", path], check=True)
        os.remove(svgp)

class Axes:
    """A plotting panel inside a Fig. (px0,py0,pw,ph) is the panel in pixels."""
    def __init__(self, fig, box, xr, yr):
        self.f = fig; self.x0, self.y0, self.w, self.h = box; self.xr, self.yr = xr, yr
    def X(self, x): return self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w
    def Y(self, y): return self.y0 + self.h - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h
    def grid(self, xs, ys):
        for x in xs:
            self.f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#EDF2F7" stroke-width="1.5"/>' % (self.X(x), self.y0, self.X(x), self.y0 + self.h))
        for y in ys:
            self.f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#EDF2F7" stroke-width="1.5"/>' % (self.x0, self.Y(y), self.x0 + self.w, self.Y(y)))
    def axes(self, xticks=(), yticks=(), xlabel="x", ylabel="y", size=17, origin=True, xfmt=None, yfmt=None):
        ax, ay = self.X(0) if self.xr[0] <= 0 <= self.xr[1] else self.x0, self.Y(0) if self.yr[0] <= 0 <= self.yr[1] else self.y0 + self.h
        f = self.f
        f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.2"/>' % (self.x0, ay, self.x0 + self.w + 8, ay, NAVY))
        f.add('<path d="M%.1f,%.1f l-12,-6 l0,12 z" fill="%s"/>' % (self.x0 + self.w + 14, ay, NAVY))
        f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.2"/>' % (ax, self.y0 + self.h, ax, self.y0 - 8, NAVY))
        f.add('<path d="M%.1f,%.1f l-6,12 l12,0 z" fill="%s"/>' % (ax, self.y0 - 14, NAVY))
        f.text(self.x0 + self.w + 22, ay + 7, xlabel, size + 2, NAVY, "start", italic=True)
        f.text(ax, self.y0 - 20, ylabel, size + 2, NAVY, "middle", italic=True)
        for t in xticks:
            lab = xfmt(t) if xfmt else ("%g" % t).replace("-", "−")
            f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (self.X(t), ay - 5, self.X(t), ay + 5, NAVY))
            f.text(self.X(t), ay + 24, lab, size, "#4A5568", "middle", bold=False)
        for t in yticks:
            lab = yfmt(t) if yfmt else ("%g" % t).replace("-", "−")
            f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (ax - 5, self.Y(t), ax + 5, self.Y(t), NAVY))
            f.text(ax - 9, self.Y(t) + 6, lab, size, "#4A5568", "end", bold=False)
        if origin and self.xr[0] < 0 < self.xr[1] and self.yr[0] < 0 < self.yr[1]:
            f.text(ax - 9, ay + 22, "O", size, "#4A5568", "end", bold=False, italic=True)
    def curve(self, xs, ys, color=BLUE, width=3.5, dash=None, clip=True):
        pts = []
        segs = []
        for x, y in zip(xs, ys):
            if y is None or not np.isfinite(y) or (clip and (y < self.yr[0] - 1e-9 or y > self.yr[1] + 1e-9)):
                if len(pts) > 1: segs.append(pts)
                pts = []
                continue
            pts.append("%.1f,%.1f" % (self.X(x), self.Y(y)))
        if len(pts) > 1: segs.append(pts)
        for s in segs:
            self.f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"%s/>'
                       % (" ".join(s), color, width, (' stroke-dasharray="%s"' % dash) if dash else ""))
    def func(self, fn, color=BLUE, width=3.5, dash=None, n=801, xr=None):
        a, b = xr or self.xr
        xs = np.linspace(a, b, n)
        with np.errstate(all="ignore"):
            ys = [float(fn(x)) for x in xs]
        self.curve(xs, ys, color, width, dash)
    def line(self, x1, y1, x2, y2, color=NAVY, width=2, dash=None):
        self.f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
                   % (self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), color, width, (' stroke-dasharray="%s"' % dash) if dash else ""))
    def arrow(self, x1, y1, x2, y2, color=ORANGE, width=2.5):
        X1, Y1, X2, Y2 = self.X(x1), self.Y(y1), self.X(x2), self.Y(y2)
        self.f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"/>' % (X1, Y1, X2, Y2, color, width))
        ang = np.arctan2(Y2 - Y1, X2 - X1)
        p1 = (X2 - 13 * np.cos(ang - 0.4), Y2 - 13 * np.sin(ang - 0.4)); p2 = (X2 - 13 * np.cos(ang + 0.4), Y2 - 13 * np.sin(ang + 0.4))
        self.f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (X2, Y2, p1[0], p1[1], p2[0], p2[1], color))
    def dot(self, x, y, color=RED, r=7, hollow=False):
        self.f.add('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="%s" stroke-width="2.5"/>' % (self.X(x), self.Y(y), r, "#ffffff" if hollow else color, color))
    def label(self, x, y, s, dx=0, dy=0, color=NAVY, size=18, anchor="middle", bold=True):
        self.f.text(self.X(x) + dx, self.Y(y) + dy, s, size, color, anchor, bold)
    def shade(self, xs, ylo, yhi, color=BLUE, opacity=0.15):
        top = ["%.1f,%.1f" % (self.X(x), self.Y(y)) for x, y in zip(xs, yhi)]
        bot = ["%.1f,%.1f" % (self.X(x), self.Y(y)) for x, y in zip(xs[::-1], ylo[::-1])]
        self.f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="none"/>' % (" ".join(top + bot), color, opacity))

def legend(fig, x, y, entries, size=18, gap=28, maxw=None):
    """Colour legend row(s) above a panel: entries = [(color, label, dash)]. Wraps when wider than maxw."""
    cx, cy = x, y
    maxw = maxw or fig.W - x - 10
    for color, lab, dash in entries:
        w = 40 + 10 + len(lab) * size * 0.55
        if cx + w > x + maxw and cx > x:
            cx = x; cy += gap
        fig.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="4"%s/>' % (cx, cy - 6, cx + 36, cy - 6, color, (' stroke-dasharray="%s"' % dash) if dash else ""))
        fig.text(cx + 44, cy, lab, size, color, "start")
        cx += w + 18
    return cy
