"""Lesson 5 figures: range, IQR, box-and-whisker plots and outliers."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson05-box-and-whisker-plots")
P = lambda n: os.path.join(OUT, "l05-fig%d.png" % n)

REACT = [276, 287, 288, 295, 298, 309, 312, 318, 322, 330, 341, 345, 352, 365, 401]
PUZZLE = [12, 14, 15, 15, 16, 17, 18, 18, 19, 20, 21, 22, 23, 25, 26, 41]
FISH_X = [10, 20, 25, 30, 35, 40, 50]
FISH_CF = [0, 14, 46, 98, 150, 182, 200]
CLASS_A = [34, 41, 45, 47, 50, 52, 53, 55, 56, 58, 60, 62, 65, 68, 79]
CLASS_B = [28, 36, 44, 51, 55, 58, 61, 63, 64, 66, 67, 70, 72, 74, 88]


def five(v):
    v = sorted(v); n = len(v)
    med = lambda a: a[len(a) // 2] if len(a) % 2 else (a[len(a) // 2 - 1] + a[len(a) // 2]) / 2
    return v[0], med(v[: n // 2]), med(v), med(v[(n + 1) // 2:]), v[-1]


def fig1():
    f5 = five(REACT)
    assert f5 == (276, 295, 318, 345, 401)
    f = Fig(640, 600)
    y = f.title("Quartiles split ordered data into four groups",
                "Reaction times (ms) of 15 drivers, in order")
    top = y + 76
    w, g = 38, 3
    x0 = 320 - (15 * w + 14 * g) / 2
    hi = {4: (GREEN, "Q₁ = 295"), 8: (ORANGE, "median = 318"), 12: (GREEN, "Q₃ = 345")}
    for i, v in enumerate(REACT):
        x = x0 + i * (w + g); p = i + 1
        col = hi[p][0] if p in hi else None
        if col:
            f.rect(x - 1, top, w + 2, 46, LIGHT[col], col, 3, rx=5)
        else:
            f.line(x + 4, top + 44, x + w - 4, top + 44, "#CBD5E0", 2)
        f.text(x + w / 2, top + 31, str(v), 20, col or INK, halo=False)
        f.text(x + w / 2, top + 76, str(p), 20, GREY, halo=False)
        if col:
            f.text(x + w / 2, top - 14, hi[p][1], 20, col)
    bx = lambda i: x0 + i * (w + g)
    by = top + 96
    for a_, b_, lab in [(0, 7, "lower half: 7 values"), (8, 15, "upper half: 7 values")]:
        xa, xb = bx(a_), bx(b_) - g
        f.poly([(xa, by), (xa, by + 10), (xb, by + 10), (xb, by)], BLUE, 2.5)
        f.text((xa + xb) / 2, by + 38, lab, 20, BLUE)
    b = textcard(f, 20, by + 62, 600, None,
                 "n = 15: the median is the 8th value, 318 ms, and is left out of both halves.\n"
                 "Q₁ = 4th value = 295 ms; Q₃ = 12th value = 345 ms.\n"
                 "IQR = 345 − 295 = 50 ms; range = 401 − 276 = 125 ms", NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    lo, q1, m, q3, hi = five(REACT)
    f = Fig(640, 600)
    y = f.title("Anatomy of a box-and-whisker plot", "Reaction times from Worked Example 1, drawn on a scaled axis")
    a = Axes(f, (40, 0, 550, 10), (260, 420), (0, 1))
    yc = y + 170
    boxplot(f, a.X, yc, (lo, q1, m, q3, hi), BLUE, 56)
    for v, lab, lvl in [(lo, "min 276", 0), (q1, "Q₁ 295", 1), (m, "median 318", 0), (q3, "Q₃ 345", 1), (hi, "max 401", 0)]:
        ty = yc - 46 - 34 * lvl
        f.line(a.X(v), ty + 6, a.X(v), yc - 30, GREY, 1.5, "4,4")
        f.text(a.X(v), ty, lab, 20, NAVY)
    # IQR bracket
    iy = yc + 46
    f.poly([(a.X(q1), iy - 8), (a.X(q1), iy), (a.X(q3), iy), (a.X(q3), iy - 8)], GREEN, 2.5)
    f.text((a.X(q1) + a.X(q3)) / 2, iy + 26, "IQR = 50 (middle 50%)", 20, GREEN)
    ay = iy + 70
    ax = Axes(f, (40, ay - 10, 550, 10), (260, 420), (0, 1))
    ax.xaxis(range(260, 421, 20), "reaction time (ms)", minor=range(270, 420, 20))
    ry = ay + 96
    f.poly([(a.X(lo), ry - 8), (a.X(lo), ry), (a.X(hi), ry), (a.X(hi), ry - 8)], ORANGE, 2.5)
    f.text((a.X(lo) + a.X(hi)) / 2, ry + 26, "range = 125", 20, ORANGE)
    b = f.wrap(320, ry + 66, "The box holds the middle half of the data; each whisker holds about a quarter.", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    v = sorted(PUZZLE)
    q1, m, q3 = (v[3] + v[4]) / 2, (v[7] + v[8]) / 2, (v[11] + v[12]) / 2
    assert (q1, m, q3) == (15.5, 18.5, 22.5)
    iqr = q3 - q1; lf, uf = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    assert (lf, uf) == (5, 33)
    f = Fig(640, 640)
    y = f.title("The 1.5 × IQR rule: beyond the fences = outlier",
                "Puzzle times (min) for 16 people: Q₁ = 15.5, Q₃ = 22.5, IQR = 7")
    a = Axes(f, (40, 0, 550, 10), (0, 46), (0, 1))
    top = y + 40; bot = top + 250
    f.rect(a.X(lf), top, a.X(uf) - a.X(lf), bot - top, LIGHT[GREEN], "none", 0)
    f.line(a.X(lf), top, a.X(lf), bot, GREEN, 3, "8,6")
    f.line(a.X(uf), top, a.X(uf), bot, RED, 3, "8,6")
    f.text(a.X(lf) + 8, top + 28, "lower fence", 20, GREEN, "start")
    f.text(a.X(lf) + 8, top + 54, "15.5 − 10.5 = 5", 20, GREEN, "start")
    f.text(a.X(uf) - 8, top + 28, "upper fence", 20, RED, "end")
    f.text(a.X(uf) - 8, top + 54, "22.5 + 10.5 = 33", 20, RED, "end")
    yc = top + 160
    boxplot(f, a.X, yc, (12, q1, m, q3, 26), BLUE, 50, outliers=[41])
    for val, lvl in [(12, 0), (15.5, 1), (18.5, 0), (22.5, 1), (26, 0)]:
        f.text(a.X(val), yc - 38 - 28 * lvl, num(val), 20, BLUE)
    f.text(a.X(41), yc - 26, "41", 20, RED)
    f.text(a.X(41), yc + 40, "outlier", 20, RED)
    f.text(a.X(26), yc + 58, "whisker stops at 26", 20, BLUE, "end")
    ax = Axes(f, (40, bot, 550, 10), (0, 46), (0, 1))
    ax.xaxis(range(0, 46, 5), "time (minutes)", minor=range(0, 46))
    b = textcard(f, 20, bot + 96, 600, None,
                 "1.5 × IQR = 10.5. Anything below 5 or above 33 is an outlier. Only 41 is outside, so it is "
                 "marked with a cross and the whisker ends at the next value, 26.", NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    rd = lambda c: float(np.interp(c, FISH_CF, FISH_X))
    q1, m, q3 = rd(50), rd(100), rd(150)
    assert (round(q1, 1), round(m, 1), q3) == (25.4, 30.2, 35)
    f = Fig(640, 900)
    y = f.title("Reading a box plot from a cumulative frequency graph",
                "Lengths of 200 fish: read across at 50, 100 and 150")
    a = Axes(f, (80, y + 90, 510, 300), (10, 50), (0, 200))
    a.grid(range(15, 51, 5), range(50, 201, 50))
    a.xaxis(range(10, 51, 5))
    f.text(590, a.Y(0) + 60, "length (cm)", 20, NAVY, "end")
    a.yaxis(range(0, 201, 50), "cumulative frequency")
    a.poly(FISH_X, FISH_CF, BLUE, 3.5)
    for x, c in zip(FISH_X, FISH_CF):
        a.dot(x, c, BLUE)
    yc = a.Y(0) + 140
    for c, v in [(50, q1), (100, m), (150, q3)]:
        a.hline(c, 10, v)
        f.line(a.X(v), a.Y(c), a.X(v), a.Y(0), ORANGE, 2.5, "8,6")
        f.line(a.X(v), a.Y(0) + 72, a.X(v), yc - 30, ORANGE, 2.5, "8,6")
    boxplot(f, a.X, yc, (12, q1, m, q3, 48), GREEN, 50)
    for val, lab, lvl in [(12, "12", 0), (q1, "25.4", 0), (m, "30.2", 1), (q3, "35", 0), (48, "48", 0)]:
        f.text(a.X(val), yc + 56 + 26 * lvl, lab, 20, GREEN)
    b = f.wrap(320, yc + 120, "The minimum (12 cm) and maximum (48 cm) are given; the box plot uses the same scale.",
               600, 20, NAVY)
    fit_height(f, b)
    f.save(P(4))


def fig5():
    fa, fb = five(CLASS_A), five(CLASS_B)
    assert fa == (34, 47, 55, 62, 79) and fb == (28, 51, 63, 70, 88)
    f = Fig(640, 640)
    y = f.title("Comparing two distributions: centre AND spread",
                "Test scores (out of 100) of two classes of 15 students")
    a = Axes(f, (40, 0, 550, 10), (20, 100), (0, 1))
    for i, (lab, fv, col) in enumerate([("Class A", fa, BLUE), ("Class B", fb, ORANGE)]):
        yc = y + 110 + i * 150
        f.text(40, yc - 52, lab, 22, col, "start")
        boxplot(f, a.X, yc, fv, col, 48)
        for v in fv:
            f.text(a.X(v), yc + 50, str(v), 20, col)
    ax = Axes(f, (40, y + 370, 550, 10), (20, 100), (0, 1))
    ax.xaxis(range(20, 101, 10), "score", minor=range(25, 100, 10))
    b = textcard(f, 20, y + 470, 600, None,
                 "Centre: median B (63) > median A (55), so B scored higher on average.\n"
                 "Spread: IQR A = 15, IQR B = 19, so A's scores were more consistent.", NAVY)
    fit_height(f, b)
    f.save(P(5))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5):
        fn()
