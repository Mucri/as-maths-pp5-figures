"""Lesson 6 figures: variance and standard deviation."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson06-variance-standard-deviation")
P = lambda n: os.path.join(OUT, "l06-fig%d.png" % n)

BOOKS = [4, 7, 8, 10, 11, 14]
RAW20 = [11, 22, 18, 20, 16, 18, 20, 9, 20, 11, 19, 25, 23, 17, 23, 16, 20, 24, 9, 15]
DELIV = [(0, 10, 6), (10, 20, 14), (20, 30, 18), (30, 40, 9), (40, 60, 3)]
MACH_A = [497, 498, 499, 499, 500, 500, 501, 501, 502, 503]
MACH_B = [490, 494, 495, 496, 498, 500, 503, 506, 507, 511]


def sd(v):
    v = np.asarray(v, float)
    return float(np.sqrt((v ** 2).mean() - v.mean() ** 2))


def fig1():
    m = np.mean(BOOKS)
    assert m == 9 and sum((x - m) ** 2 for x in BOOKS) == 60
    f = Fig(640, 800)
    y = f.title("Standard deviation: the typical distance from the mean",
                "Books read by six students: 4, 7, 8, 10, 11, 14 (mean 9)")
    a = Axes(f, (40, y + 80, 550, 6 * 56), (2, 16), (0, 6))
    f.line(a.X(m), a.y0 - 30, a.X(m), a.y0 + a.h, RED, 3, "8,6")
    f.text(a.X(m), a.y0 - 40, "x̄ = 9", 22, RED)
    for i, x in enumerate(BOOKS):
        yy = a.y0 + 40 + i * 56
        d = x - m
        col = ORANGE if d < 0 else GREEN
        f.line(a.X(m), yy, a.X(x), yy, col, 4)
        f.line(a.X(x), yy, a.X(x), a.y0 + a.h, "#CBD5E0", 1.5, "3,4")
        f.dot(a.X(x), yy, BLUE, 8, mark=False)
        lab = "%s%s (sq. %d)" % ("+" if d > 0 else "", num(d), d * d)
        if d < 0:
            f.text(a.X(x) - 14, yy + 7, lab, 20, col, "end") if a.X(x) - 14 - tw(lab, 20) > 4 else \
                f.text((a.X(x) + a.X(m)) / 2, yy - 14, lab, 20, col)
        else:
            f.text(a.X(x) + 14, yy + 7, lab, 20, col, "start")
    a.xaxis(range(2, 17), "x", label_dy=58)
    b = textcard(f, 20, a.y0 + a.h + 90, 600, None,
                 "Σ(x − x̄) = 0 always, so square the deviations first.\n"
                 "Σ(x − x̄)² = 60; variance = 60/6 = 10; sd = √10 = 3.16\n"
                 "Check: Σx²/n − x̄² = 546/6 − 81 = 10", NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    n, sx, sx2 = len(RAW20), sum(RAW20), sum(x * x for x in RAW20)
    assert (n, sx, sx2) == (20, 356, 6782)
    mean = sx / n; var = sx2 / n - mean ** 2
    assert round(mean, 1) == 17.8 and round(var, 2) == 22.26 and round(var ** 0.5, 2) == 4.72
    f = Fig(640, 900)
    y = f.title("Totals are all you need: n, Σx and Σx²",
                "Twenty values are summarised by three numbers")
    top = y + 30
    f.card(120, top, 400, 230, GREY)
    f.text(320, top + 34, "raw data (n = 20)", 22, NAVY, halo=False)
    for i, v in enumerate(RAW20):
        r, c = divmod(i, 5)
        f.text(176 + c * 72, top + 82 + r * 40, str(v), 22, INK, halo=False)
    f.arrow(320, top + 238, 320, top + 282)
    b = textcard(f, 120, top + 290, 400, "Summary totals",
                 "n = 20\nΣx = 356\nΣx² = 6782 (square first, then add)", BLUE)
    f.arrow(320, b + 8, 320, b + 52)
    b = textcard(f, 60, b + 60, 520, "Results",
                 "x̄ = 356/20 = 17.8\nvariance = 6782/20 − 17.8² = 22.26\nsd = √22.26 = 4.72", GREEN)
    b = f.wrap(320, b + 38, "Σx² means square each value, then add. It is NOT (Σx)² = 356².", 600, 20, RED)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    n = sum(c for *_, c in DELIV)
    sfx = sum(c * (a + b) / 2 for a, b, c in DELIV)
    sfx2 = sum(c * ((a + b) / 2) ** 2 for a, b, c in DELIV)
    mean = sfx / n; s = (sfx2 / n - mean ** 2) ** 0.5
    assert (n, sfx, sfx2) == (50, 1155, 33075) and round(mean, 1) == 23.1 and round(s, 1) == 11.3
    f = Fig(640, 800)
    y = f.title("Grouped data: mid-points give estimates",
                "Delivery times of 50 parcels (minutes); bar height = frequency density")
    ly = legend(f, 30, y + 42, [(RED, "mean 23.1", None), (ORANGE, "mean ± 1 sd: 11.8 to 34.4", None)], maxw=590,
                kind="line")
    a = Axes(f, (80, ly + 80, 510, 280), (0, 60), (0, 2.5))
    f.rect(a.X(mean - s), a.y0, a.X(mean + s) - a.X(mean - s), a.h, LIGHT[ORANGE], "none", 0)
    a.grid(ys=[0.5, 1, 1.5, 2, 2.5])
    for lo, hi, c in DELIV:
        a.bar(lo, hi, c / (hi - lo), BLUE, fill=LIGHT[BLUE], opacity=0.8)
        f.text((a.X(lo) + a.X(hi)) / 2, a.Y(c / (hi - lo)) - 10, "f = %d" % c, 20, BLUE)
    for lo, hi, c in DELIV:
        a.dot((lo + hi) / 2, 0, GREEN, 6, mark=False)
    f.line(a.X(mean), a.Y(1.62), a.X(mean), a.Y(0), RED, 3.5)
    a.xaxis(range(0, 61, 10), "time (min)")
    a.yaxis([0, 0.5, 1, 1.5, 2, 2.5], "frequency density")
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "Σf = 50, Σxf = 1155, Σx²f = 33 075 (x = mid-point, green dots)\n"
                 "variance = 33 075/50 − 23.1² = 127.89; sd = 11.3 min", NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    assert np.mean(MACH_A) == 500 and np.mean(MACH_B) == 500
    sa, sb = sd(MACH_A), sd(MACH_B)
    assert (round(sa, 2), round(sb, 2)) == (1.73, 6.29)
    f = Fig(640, 640)
    y = f.title("Same mean, different standard deviation",
                "Volumes (ml) of 10 bottles from each machine; both means are 500 ml")
    a = Axes(f, (40, 0, 550, 10), (488, 514), (0, 1))
    top = y + 60
    f.line(a.X(500), top, a.X(500), top + 330, RED, 3, "8,6")
    f.text(a.X(500), top - 10, "mean 500", 20, RED)
    for i, (lab, v, col, s) in enumerate([("Machine A", MACH_A, BLUE, sa), ("Machine B", MACH_B, ORANGE, sb)]):
        yb = top + 110 + i * 160
        f.text(40, yb - 70, lab, 22, col, "start")
        cnt = {}
        for x in v:
            k = cnt.get(x, 0); cnt[x] = k + 1
            f.dot(a.X(x), yb - 20 * k, col, 8, mark=False)
        f.rect(a.X(500 - s), yb + 18, a.X(500 + s) - a.X(500 - s), 16, LIGHT[col], col, 2.5)
        f.text(a.X(500 + s) + 10, yb + 33, "sd = %.2f ml" % s, 20, col, "start")
    ax = Axes(f, (40, top + 340, 550, 10), (488, 514), (0, 1))
    ax.xaxis(range(488, 515, 4), "volume (ml)", minor=range(490, 514, 4))
    b = f.wrap(320, top + 440, "Bars show mean ± 1 sd. Machine A fills far more consistently, although both average 500 ml.",
               600, 20, NAVY)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
