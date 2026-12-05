"""Lesson 14 figures: discrete random variables, E(X) and Var(X)."""
import os, sys
from fractions import Fraction as Fr
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson14-discrete-random-variables")
P = lambda n: os.path.join(OUT, "l14-fig%d.png" % n)


def pchart(f, top, xs, ps, labels, cols, ymax, yt, xlab, h=280, x0=90, w=500, ylab="P(X = x)", bw=0.3, yfmt=None, xtext=None, pad=0.6):
    a = Axes(f, (x0, top, w, h), (min(xs) - pad, max(xs) + pad), (0, ymax))
    a.grid(ys=yt[1:])
    for x, p, lab, c in zip(xs, ps, labels, cols):
        a.bar(x - bw, x + bw, float(p), c, fill=c, opacity=0.9)
        if lab:
            f.text(a.X(x), a.Y(float(p)) - 10, lab, 20, c)
    f.line(a.X(min(xs) - pad), a.Y(0), a.X(max(xs) + pad), a.Y(0), NAVY, 2.5)
    for i, x in enumerate(xs):
        f.text(a.X(x), a.Y(0) + 30, xtext[i] if xtext else num(x), 20, INK)
    f.text(x0 + w / 2, a.Y(0) + 60, xlab, 20, NAVY)
    a.yaxis(yt, ylab, fmt=yfmt or (lambda t: "%.2f" % t if t else "0"))
    return a


def fig1():
    d = {x: Fr(sum(1 for i in range(1, 7) for j in range(1, 7) if max(i, j) == x), 36) for x in range(1, 7)}
    assert all(d[x] == Fr(2 * x - 1, 36) for x in d) and sum(d.values()) == 1
    f = Fig(640, 700)
    y = f.title("A probability distribution: the larger score on two dice",
                "Each bar counts cells of the 6 × 6 possibility space")
    a = pchart(f, y + 80, list(d), list(d.values()), ["%d/36" % (2 * x - 1) for x in d], [BLUE] * 6, 0.35,
               [0, 0.1, 0.2, 0.3], "x (larger score)")
    b = textcard(f, 20, a.Y(0) + 90, 600, "P(X = x) = (2x − 1)/36",
                 "e.g. X = 4: (1,4), (2,4), (3,4), (4,4), (4,1), (4,2), (4,3): 7 cells\nΣp = 36/36 = 1 ✔", GREEN,
                 body_color=NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    k = Fr(1, 14)
    assert k * (1 + 4 + 9) == 1
    f = Fig(640, 700)
    y = f.title("Using Σp = 1 to find k: P(X = x) = kx²", "k + 4k + 9k = 14k = 1, so k = 1/14")
    a = pchart(f, y + 80, [1, 2, 3], [k, 4 * k, 9 * k], ["1/14", "4/14", "9/14"], [BLUE] * 3, 0.7,
               [0, 0.2, 0.4, 0.6], "x")
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "Bar heights: 1k, 4k, 9k. The total must be 1:\n14k = 1, so k = 1/14\n"
                 "Check: 1/14 + 4/14 + 9/14 = 1 ✔", ORANGE, body_color=NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    bag = "RRRRBBB"
    cs = list(combinations(range(7), 3))
    d = {x: Fr(sum(1 for c in cs if sum(bag[i] == "R" for i in c) == x), len(cs)) for x in range(4)}
    e = sum(x * p for x, p in d.items())
    assert [d[x] * 35 for x in range(4)] == [1, 12, 18, 4] and e == Fr(12, 7)
    f = Fig(640, 700)
    y = f.title("E(X) is the balance point of the distribution",
                "X = number of red counters when 3 are taken from 4 red and 3 blue, without replacement")
    a = pchart(f, y + 90, list(d), list(d.values()), ["1/35", "12/35", "18/35", "4/35"], [BLUE] * 4, 0.6,
               [0, 0.2, 0.4, 0.6], "x (number of red counters)", bw=0.25)
    ex = float(e)
    f.line(a.X(ex), a.Y(0.58), a.X(ex), a.Y(0), RED, 2.5, "8,6")
    f.polygon([(a.X(ex), a.Y(0) + 2), (a.X(ex) - 13, a.Y(0) + 24), (a.X(ex) + 13, a.Y(0) + 24)], RED)
    f.text(a.X(ex) - 10, a.Y(0.5), "E(X) = 12/7 ≈ 1.71", 20, RED, "end")
    b = f.wrap(320, a.Y(0) + 104, "If the bars were weights on a rod, it would balance at x = 12/7, which is not "
               "itself a possible value.", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    g = {-3: Fr(2, 3), 1: Fr(1, 6), 7: Fr(1, 6)}
    e = sum(x * p for x, p in g.items())
    assert sum(g.values()) == 1 and e == Fr(-2, 3)
    f = Fig(640, 700)
    y = f.title("A game with negative expectation",
                "Net gain $G from one game: pay $3; win $10 for a double, $4 for a total of 7")
    a = pchart(f, y + 80, [0, 1, 2], list(g.values()), ["2/3", "1/6", "1/6"], [RED, GREEN, GREEN], 0.75,
               [0, 0.2, 0.4, 0.6], "g (net gain in $)", ylab="P(G = g)",
               xtext=["−3", "1", "7"])
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "E(G) = −3(2/3) + 1(1/6) + 7(1/6) = −2 + 8/6 = −2/3 ≈ −$0.67\n"
                 "Over many games the player loses about 67 cents a game.", RED, body_color=NAVY)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
