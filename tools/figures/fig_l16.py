"""Lesson 16 figures: binomial mean and variance; the geometric distribution."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *
from fig_l15 import binom

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson16-binomial-mean-geometric")
P = lambda n: os.path.join(OUT, "l16-fig%d.png" % n)


def geo(p, rmax):
    return [(1 - p) ** (r - 1) * p for r in range(1, rmax + 1)]


def bars(f, box, xs, ps, cols, ymax, yt, xt, xlab, ylab, bw=0.36, yfmt=lambda t: "%.2f" % t if t else "0"):
    x0, top, w, h = box
    a = Axes(f, box, (min(xs) - 0.8, max(xs) + 0.8), (0, ymax))
    a.grid(ys=yt[1:])
    for x, p, c in zip(xs, ps, cols):
        a.bar(x - bw, x + bw, p, c, fill=c, opacity=0.9, sw=1.5)
    f.line(a.X(min(xs) - 0.8), a.Y(0), a.X(max(xs) + 0.8), a.Y(0), NAVY, 2.5)
    for x in xt:
        f.text(a.X(x), a.Y(0) + 30, str(x), 20, INK)
    if xlab:
        f.text(x0 + w / 2, a.Y(0) + 60, xlab, 20, NAVY)
    a.yaxis(yt, ylab, fmt=yfmt)
    return a


def fig1():
    ps = binom(20, 0.3)
    mu, sd = 20 * 0.3, (20 * 0.3 * 0.7) ** 0.5
    inside = sum(ps[4:9])
    assert round(sd, 2) == 2.05 and round(inside, 4) == 0.7796
    assert all(abs(r - mu) < sd for r in range(4, 9)) and abs(3 - mu) > sd and abs(9 - mu) > sd
    f = Fig(640, 760)
    y = f.title("X ~ B(20, 0.3): mean np = 6, sd √4.2 ≈ 2.05",
                "Green bars: within one standard deviation of the mean, 3.95 < x < 8.05")
    cols = [GREEN if 4 <= r <= 8 else "#A0AEC0" for r in range(21)]
    a = Axes(f, (80, y + 90, 520, 280), (-0.8, 20.8), (0, 0.22))
    f.rect(a.X(mu - sd), a.y0, a.X(mu + sd) - a.X(mu - sd), a.h, LIGHT[GREEN], "none", 0)
    a = bars(f, (80, y + 90, 520, 280), list(range(21)), ps, cols, 0.22, [0, 0.05, 0.1, 0.15, 0.2],
             range(0, 21, 2), "r (number of successes)", "P(X = r)")
    f.line(a.X(mu), a.y0 - 6, a.X(mu), a.Y(0), RED, 2.5, "8,6")
    f.text(a.X(mu) + 8, a.y0 + 14, "E(X) = 6", 20, RED, "start")
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "E(X) = np = 6;  Var(X) = np(1 − p) = 4.2;  sd = 2.05\n"
                 "P(4 ≤ X ≤ 8) = 0.7796: about 3 in 4 of the probability lies within one sd of the mean.\n"
                 "Bars for r ≥ 16 are too small to see (each < 0.0001).", GREEN, body_color=NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    ps = geo(1 / 6, 15)
    assert abs(ps[1] / ps[0] - 5 / 6) < 1e-12 and round(ps[0], 3) == 0.167
    f = Fig(640, 720)
    y = f.title("X ~ Geo(1/6): each bar is 5/6 of the one before",
                "Throwing a fair die until the first six: P(X = r) = (5/6)ʳ⁻¹(1/6), r = 1, 2, 3, …")
    a = bars(f, (80, y + 90, 520, 280), list(range(1, 16)), ps, [BLUE] * 15, 0.18, [0, 0.05, 0.1, 0.15],
             range(1, 16, 2), "r (throw on which the first six appears)", "P(X = r)")
    f.text(a.X(1) + 22, a.Y(ps[0]) + 4, "1/6 ≈ 0.167", 20, BLUE, "start")
    f.line(a.X(6), a.y0 - 6, a.X(6), a.Y(0), RED, 2.5, "8,6")
    f.text(a.X(6) + 8, a.y0 + 34, "E(X) = 1/p = 6", 20, RED, "start")
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "The largest bar is always r = 1, and the bars go on for ever.\n"
                 "The mean, 6, is well to the right of the mode because a few long waits pull it up.", BLUE,
                 body_color=NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    ps = geo(0.25, 12)
    tail = 0.75 ** 4
    assert round(tail, 4) == 0.3164 and round(sum(ps[:4]), 4) == 0.6836
    f = Fig(640, 720)
    y = f.title("P(X > 4) is the whole tail, yet it equals 0.75⁴",
                "X ~ Geo(0.25): blue bars r = 1 to 4; orange bars r = 5, 6, 7, … (for ever)")
    cols = [BLUE if r <= 4 else ORANGE for r in range(1, 13)]
    a = bars(f, (80, y + 90, 520, 280), list(range(1, 13)), ps, cols, 0.27, [0, 0.1, 0.2],
             range(1, 13), "r", "P(X = r)")
    f.text(a.X(9), a.Y(0.12), "… tail continues", 20, ORANGE)
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "P(X > 4) = P(first 4 trials all fail) = 0.75⁴ = 0.3164\nP(X ≤ 4) = 1 − 0.75⁴ = 0.6836",
                 ORANGE, body_color=NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    b10 = binom(10, 0.7); g = geo(0.3, 10)
    assert round(b10[8], 4) == 0.2335 and round(g[3], 4) == 0.1029
    f = Fig(640, 900)
    y = f.title("Same player, two questions, two distributions",
                "A player scores each free throw with probability 0.7, independently")
    top = y + 40
    f.text(20, top, "Scores in 10 throws: B(10, 0.7)", 22, BLUE, "start")
    a = bars(f, (80, top + 60, 520, 220), list(range(11)), b10, [ORANGE if r == 8 else BLUE for r in range(11)],
             0.3, [0, 0.1, 0.2, 0.3], range(11), "fixed n = 10; counts successes", "P(X = r)", yfmt=lambda t: "%.1f" % t if t else "0")
    f.text(a.X(8) + 22, a.Y(b10[8]) + 4, "P(8) = 0.2335", 20, ORANGE, "start")
    t2 = a.Y(0) + 110
    f.text(20, t2, "Throw of the first miss: Geo(0.3)", 22, GREEN, "start")
    a2 = bars(f, (80, t2 + 60, 520, 220), list(range(1, 11)), g, [ORANGE if r == 4 else GREEN for r in range(1, 11)],
              0.3, [0, 0.1, 0.2, 0.3], range(1, 11), "no fixed n; counts trials until the first miss", "P(Y = r)",
              yfmt=lambda t: "%.1f" % t if t else "0")
    f.text(a2.X(4) + 22, a2.Y(g[3]) - 8, "P(first miss on 4th) = 0.1029", 20, ORANGE, "start")
    b = f.wrap(320, a2.Y(0) + 100, "The binomial bars peak near np = 7; the geometric bars fall from r = 1.", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
