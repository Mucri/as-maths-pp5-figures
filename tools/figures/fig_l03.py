"""Lesson 3 figures: cumulative frequency graphs."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson03-cumulative-frequency")
P = lambda n: os.path.join(OUT, "l03-fig%d.png" % n)

# 160 commuters: upper class boundaries and cumulative frequencies
CT = [0, 10, 20, 30, 40, 60, 90]
CF = [0, 12, 40, 86, 124, 148, 160]
# 60 seedlings, heights to the nearest cm
ST = [4.5, 9.5, 14.5, 19.5, 24.5, 34.5]
SF = [0, 7, 22, 43, 55, 60]
# 100 visitors: classes and frequencies
VIS = [(0, 20, 8), (20, 30, 18), (30, 35, 26), (35, 40, 22), (40, 50, 16), (50, 70, 10)]
# two exam papers, 120 candidates each
MK = [0, 20, 40, 60, 80, 100]
PX = [0, 6, 30, 78, 108, 120]
PY = [0, 15, 48, 84, 105, 120]


def inv(xs, cf, c):
    """Value read off a polygon at cumulative frequency c (linear interpolation)."""
    return float(np.interp(c, cf, xs))


def fwd(xs, cf, x):
    return float(np.interp(x, xs, cf))


def cfaxes(f, top, xr, yr, xt, yt, xlab, h=300):
    a = Axes(f, (80, top, 510, h), xr, yr)
    a.grid(xt[1:], yt[1:])
    a.xaxis(xt, xlab)
    a.yaxis(yt, "cumulative frequency")
    return a


def fig1():
    f = Fig(640, 800)
    y = f.title("Plot each cumulative frequency at the UPPER class boundary",
                "160 commuters: the red points are shifted half a class to the left")
    ly = legend(f, 40, y + 42, [(NAVY, "upper boundary (correct)", None), (RED, "mid-point (wrong)", "8,6")], maxw=580)
    a = cfaxes(f, ly + 80, (0, 90), (0, 160), list(range(0, 91, 10)), list(range(0, 161, 20)), "journey time, t (minutes)")
    mids = [5, 15, 25, 35, 50, 75]
    a.poly(mids, CF[1:], RED, 2.5, "8,6")
    for x, c in zip(mids, CF[1:]):
        a.dot(x, c, RED, 6.5, hollow=True)
    a.poly(CT, CF, NAVY, 3.5)
    for x, c in zip(CT, CF):
        a.dot(x, c, NAVY)
    b = ly + 80 + 300 + 64
    b = textcard(f, 20, b + 20, 600, None,
                 "(20, 40): 40 commuters took 20 minutes or less.\nStart at (0, 0): nobody took less than the lowest boundary.", NAVY)
    fit_height(f, b)
    f.save(P(1))


def pchip(x, y, xs):
    """Monotone cubic (Fritsch-Carlson) interpolation through the plotted points."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    h = np.diff(x); d = np.diff(y) / h
    m = np.zeros_like(y)
    m[0], m[-1] = d[0], d[-1]
    for k in range(1, len(x) - 1):
        if d[k - 1] * d[k] > 0:
            w1, w2 = 2 * h[k] + h[k - 1], h[k] + 2 * h[k - 1]
            m[k] = (w1 + w2) / (w1 / d[k - 1] + w2 / d[k])
    out = []
    for t in xs:
        k = min(max(np.searchsorted(x, t) - 1, 0), len(x) - 2)
        s = (t - x[k]) / h[k]
        h00, h10, h01, h11 = 2*s**3 - 3*s**2 + 1, s**3 - 2*s**2 + s, -2*s**3 + 3*s**2, s**3 - s**2
        out.append(h00 * y[k] + h10 * h[k] * m[k] + h01 * y[k + 1] + h11 * h[k] * m[k + 1])
    return np.array(out)


def fig2():
    med = inv(ST, SF, 30)
    assert abs(med - 16.405) < 0.01
    f = Fig(640, 800)
    y = f.title("Polygon or curve? Both pass through the same points",
                "60 seedlings, heights to the nearest cm: plotted at 9.5, 14.5, 19.5, 24.5, 34.5")
    ly = legend(f, 40, y + 42, [(NAVY, "polygon", None), (GREEN, "smooth curve", "8,6")], maxw=580)
    a = cfaxes(f, ly + 80, (0, 35), (0, 60), [0, 4.5, 9.5, 14.5, 19.5, 24.5, 34.5], list(range(0, 61, 10)), "height, h (cm)")
    xs = np.linspace(4.5, 34.5, 300)
    a.poly(xs, pchip(ST, SF, xs), GREEN, 3, "8,6")
    a.poly(ST, SF, NAVY, 3.5)
    for x, c in zip(ST, SF):
        a.dot(x, c, NAVY)
    a.hline(30, 0, med); a.vline(med, 30, 0)
    a.dot(med, 30, ORANGE, 6)
    f.text(a.X(1), a.Y(30) - 10, "n/2 = 30", 20, ORANGE, "start")
    b = ly + 80 + 300 + 64
    b = textcard(f, 20, b + 20, 600, None,
                 "Polygon median = 16.4 cm. Either line is accepted if the points are plotted correctly.", ORANGE,
                 body_color=NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    q1, m, q3 = inv(CT, CF, 40), inv(CT, CF, 80), inv(CT, CF, 120)
    assert (round(q1, 1), round(m, 1), round(q3, 2)) == (20.0, 28.7, 38.95)
    f = Fig(640, 800)
    y = f.title("Reading the median and quartiles", "Across from n/4, n/2 and 3n/4, then down (n = 160 commuters)")
    a = cfaxes(f, y + 70, (0, 90), (0, 160), list(range(0, 91, 10)), list(range(0, 161, 20)), "journey time, t (minutes)")
    a.poly(CT, CF, NAVY, 3.5)
    for x, c in zip(CT, CF):
        a.dot(x, c, NAVY)
    for c, v, lab in [(40, q1, "n/4 = 40"), (80, m, "n/2 = 80"), (120, q3, "3n/4 = 120")]:
        a.hline(c, 0, v); a.vline(v, c, 0)
        a.dot(v, c, ORANGE, 6)
        f.text(a.X(1), a.Y(c) - 10, lab, 20, ORANGE, "start")
    b = y + 70 + 300 + 64
    b = textcard(f, 20, b + 20, 600, None,
                 "Q₁ = 20.0 min, median = 28.7 min, Q₃ = 38.9 min\nIQR = 38.95 − 20.0 = 18.9 min", ORANGE,
                 body_color=NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    c15, c35, c45 = fwd(CT, CF, 15), fwd(CT, CF, 35), fwd(CT, CF, 45)
    assert (c15, c35, c45) == (26, 105, 130)
    f = Fig(640, 800)
    y = f.title("Proportions: read UP from the value, then ACROSS",
                "The graph gives the number at or below a value; subtract for 'above' or 'between'")
    a = cfaxes(f, y + 70, (0, 90), (0, 160), list(range(0, 91, 10)), list(range(0, 161, 20)), "journey time, t (minutes)")
    a.poly(CT, CF, NAVY, 3.5)
    for x, c in zip(CT, CF):
        if x not in (40,):
            a.dot(x, c, NAVY)
    a.dot(40, 124, NAVY)
    for t, c, col in [(15, c15, BLUE), (35, c35, BLUE), (45, c45, RED)]:
        a.vline(t, 0, c, col); a.hline(c, 0, t, col)
        a.dot(t, c, col, 6)
        f.text(a.X(1), a.Y(c) - 10, "%d" % c, 20, col, "start")
    b = y + 70 + 300 + 64
    b = textcard(f, 20, b + 20, 600, None, "Between 15 and 35 min: 105 − 26 = 79 commuters", BLUE, body_color=BLUE)
    b = textcard(f, 20, b + 12, 600, None, "More than 45 min: 160 − 130 = 30, which is 18.75%", RED, body_color=RED)
    fit_height(f, b)
    f.save(P(4))


def fig5():
    xs = [0] + [hi for _, hi, _ in VIS]
    cf = list(np.cumsum([0] + [fr for *_, fr in VIS]))
    assert cf == [0, 8, 26, 52, 74, 90, 100]
    f = Fig(640, 1000)
    y = f.title("One data set, two diagrams", "The 30–35 class holds 26 visitors in both")
    top = y + 76
    f.text(320, top - 34, "Histogram: bar area = frequency", 22, BLUE)
    a = Axes(f, (80, top + 30, 510, 230), (0, 70), (0, 6))
    a.grid(ys=range(1, 7))
    for lo, hi, fr in VIS:
        col = ORANGE if lo == 30 else BLUE
        a.bar(lo, hi, fr / (hi - lo), col)
        f.text((a.X(lo) + a.X(hi)) / 2 + (4 if lo == 35 else 0), a.Y(fr / (hi - lo)) - 10, str(fr), 20, col)
    a.xaxis([0, 20, 30, 35, 40, 50, 70], "time, t (minutes)")
    a.yaxis(range(0, 7), "frequency density")
    top2 = top + 30 + 230 + 140
    f.text(320, top2 - 30, "Cumulative frequency: rise over a class = frequency", 22, NAVY)
    b2 = cfaxes(f, top2 + 30, (0, 70), (0, 100), list(range(0, 71, 10)), list(range(0, 101, 20)), "time, t (minutes)", h=260)
    b2.poly(xs, cf, NAVY, 3.5)
    for x, c in zip(xs, cf):
        b2.dot(x, c, NAVY)
    b2.hline(26, 30, 38, ORANGE, 2.5, "6,5")
    f.line(b2.X(38), b2.Y(26), b2.X(38), b2.Y(52), ORANGE, 3)
    f.text(b2.X(38) + 8, b2.Y(39) + 7, "+26", 20, ORANGE, "start")
    b = top2 + 30 + 260 + 64
    b = f.wrap(320, b + 24, "Orange bar: width 5 × frequency density 5.2 = 26. On the graph the same class rises from 26 to 52.",
               600, 20, NAVY)
    fit_height(f, b)
    f.save(P(5))


def fig6():
    mx, my = inv(MK, PX, 60), inv(MK, PY, 60)
    iqx = inv(MK, PX, 90) - inv(MK, PX, 30); iqy = inv(MK, PY, 90) - inv(MK, PY, 30)
    assert (round(mx, 1), round(my, 1), round(iqx, 1), round(iqy, 1)) == (52.5, 46.7, 28.0, 36.6)
    f = Fig(640, 800)
    y = f.title("Comparing two groups", "120 candidates sat each paper; the graph further right has higher marks")
    ly = legend(f, 120, y + 42, [(BLUE, "Paper X", None), (ORANGE, "Paper Y", None)], maxw=500)
    a = cfaxes(f, ly + 80, (0, 100), (0, 120), list(range(0, 101, 20)), list(range(0, 121, 20)), "mark")
    for xs, cf, col, md in [(MK, PX, BLUE, mx), (MK, PY, ORANGE, my)]:
        a.poly(xs, cf, col, 3.5)
        for x, c in zip(xs, cf):
            a.dot(x, c, col)
        a.vline(md, 60, 0, col)
    a.hline(60, 0, mx, GREY)
    f.text(a.X(1), a.Y(60) - 10, "n/2 = 60", 20, GREY, "start")
    top = ly + 80 + 300 + 84
    b = textcard(f, 20, top, 295, "Paper X", "median 52.5\nIQR 28.0", BLUE)
    textcard(f, 325, top, 295, "Paper Y", "median 46.7\nIQR 36.6", ORANGE)
    b = f.wrap(320, b + 34, "Paper Y: lower marks on average and more spread out.", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(6))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5, fig6):
        fn()
