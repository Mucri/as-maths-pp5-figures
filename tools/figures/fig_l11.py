"""Lesson 11 figures: probability from equally likely outcomes. Probabilities checked with exact fractions."""
import os, sys
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson11-equally-likely-outcomes")
P = lambda n: os.path.join(OUT, "l11-fig%d.png" % n)


def grid(f, x0, y0, rows, cols, val, hit, cs=54, rlab="first die", clab="second die", sub=None):
    """Possibility-space grid. val(r, c) gives the cell text; hit(r, c) True shades the cell orange."""
    f.text(x0 + cs * len(cols) / 2, y0 - 46, clab, 20, NAVY)
    for j, c in enumerate(cols):
        f.text(x0 + j * cs + cs / 2, y0 - 12, str(c), 20, NAVY)
    for i, r in enumerate(rows):
        f.text(x0 - 14, y0 + i * cs + cs / 2 + 7, str(r), 20, NAVY, "end")
        for j, c in enumerate(cols):
            h = hit(r, c)
            f.rect(x0 + j * cs, y0 + i * cs, cs, cs, LIGHT[ORANGE] if h else "#F7FAFC", "#CBD5E0", 1.5)
            f.text(x0 + j * cs + cs / 2, y0 + i * cs + cs / 2 + 7, str(val(r, c)), 20, ORANGE if h else INK, halo=False)
    for i, r in enumerate(rows):
        for j, c in enumerate(cols):
            if hit(r, c):
                f.rect(x0 + j * cs, y0 + i * cs, cs, cs, "none", ORANGE, 3)
    # row label written vertically to the left
    yc = y0 + cs * len(rows) / 2
    f.add('<text x="%.1f" y="%.1f" font-family="%s" font-size="20" font-weight="bold" fill="%s" text-anchor="middle" '
          'transform="rotate(-90 %.1f %.1f)">%s</text>' % (x0 - 48, yc, FONT, NAVY, x0 - 48, yc, rlab))
    return y0 + cs * len(rows)


def fig1():
    hits = [(a, b) for a in range(1, 7) for b in range(1, 7) if a + b >= 9]
    assert len(hits) == 10 and Fr(10, 36) == Fr(5, 18)
    f = Fig(640, 800)
    y = f.title("A possibility-space diagram for the total on two fair dice")
    b = grid(f, 160, y + 90, range(1, 7), range(1, 7), lambda a, c: a + c, lambda a, c: a + c >= 9)
    b = textcard(f, 20, b + 26, 600, None,
                 "36 equally likely outcomes, each with probability 1/36\nA = “total is at least 9”: "
                 "n(A) = 10 shaded cells\nP(A) = 10/36 = 5/18;  P(A′) = 1 − 5/18 = 13/18", GREEN, body_color=NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    cnt = {t: sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == t) for t in range(2, 13)}
    assert list(cnt.values()) == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
    f = Fig(640, 640)
    y = f.title("How many of the 36 cells give each total?")
    y = f.wrap(320, y + 32, "The 11 totals are NOT equally likely, so P(total = 7) is not 1/11", 600, 20, RED)
    a = Axes(f, (80, y + 80, 520, 300), (1.4, 12.6), (0, 7))
    a.grid(ys=range(1, 8))
    for t, c in cnt.items():
        col = ORANGE if t == 7 else BLUE
        a.bar(t - 0.36, t + 0.36, c, col, fill=col, opacity=0.9)
        f.text(a.X(t), a.Y(c) - 10, str(c), 20, col)
    a.xaxis(range(2, 13), "total score")
    a.yaxis(range(0, 8), "number of cells (out of 36)")
    b = f.wrap(320, a.Y(0) + 100, "P(total = 7) = 6/36 = 1/6, six times P(total = 2) = 1/36.", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    hits = [(a, b) for a in range(1, 5) for b in range(1, 7) if a * b > 10]
    assert len(hits) == 8 and Fr(8, 24) == Fr(1, 3)
    f = Fig(640, 700)
    y = f.title("A possibility diagram does not need two six-sided dice",
                "A fair four-sided die (1–4) and a fair six-sided die; the score is the product")
    b = grid(f, 150, y + 90, range(1, 5), range(1, 7), lambda a, c: a * c, lambda a, c: a * c > 10,
             rlab="four-sided", clab="six-sided die")
    b = textcard(f, 20, b + 26, 600, None,
                 "4 × 6 = 24 equally likely outcomes\nproduct > 10: 8 shaded cells\nP = 8/24 = 1/3", ORANGE,
                 body_color=NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    balls = ["R"] * 5 + ["B"] * 4
    cs = list(combinations(range(9), 3))
    cnt = [sum(1 for c in cs if sum(balls[i] == "R" for i in c) == k) for k in range(4)]
    assert len(cs) == 84 and cnt == [comb(5, k) * comb(4, 3 - k) for k in range(4)] == [4, 30, 40, 10]
    probs = ["4/84 = 1/21", "30/84 = 5/14", "40/84 = 10/21", "10/84 = 5/42"]
    assert [Fr(c, 84) for c in cnt] == [Fr(1, 21), Fr(5, 14), Fr(10, 21), Fr(5, 42)]
    f = Fig(640, 760)
    y = f.title("Probabilities from selections: 3 balls from 5 red and 4 blue",
                "All 3-ball selections: ⁹C₃ = 84")
    a = Axes(f, (40, y + 130, 560, 300), (-0.5, 3.5), (0, 40))
    exprs = ["1 × 4 = 4", "5 × 6 = 30", "10 × 4 = 40", "10 × 1 = 10"]
    for k, c in enumerate(cnt):
        col = GREEN if k == 3 else BLUE
        a.bar(k - 0.3, k + 0.3, c, col, fill=col, opacity=0.9)
        f.text(a.X(k), a.Y(c) - 38, exprs[k], 20, GREY)
        f.text(a.X(k), a.Y(c) - 12, probs[k], 20, col)
    f.line(a.X(-0.5), a.Y(0), a.X(3.5), a.Y(0), NAVY, 2.5)
    for k in range(4):
        f.text(a.X(k), a.Y(0) + 30, "%d red" % k, 20, NAVY)
        f.text(a.X(k), a.Y(0) + 56, "⁵C%s×⁴C%s" % ("₀₁₂₃"[k], "₃₂₁₀"[k]), 20, GREY)
    b = f.wrap(320, a.Y(0) + 100, "Check: 4 + 30 + 40 + 10 = 84, so the probabilities add to 1 ✔", 600, 20, GREEN)
    fit_height(f, b)
    f.save(P(4))


def fig5():
    pairs = list(combinations(range(1, 7), 2))
    adjp = [p for p in pairs if p[1] - p[0] == 1]
    assert len(pairs) == 15 and len(adjp) == 5 and Fr(2 * 120, 720) == Fr(1, 3)
    f = Fig(640, 640)
    y = f.title("Two named people sitting together in a row of 6",
                "Which 2 of the 6 seats do A and B take? All 15 pairs are equally likely")
    top = y + 40
    for k, (s1, s2) in enumerate(pairs):
        col_i, row_i = divmod(k, 5)
        x0 = 14 + col_i * 210; yy = top + row_i * 62
        adjacent = s2 - s1 == 1
        c = ORANGE if adjacent else BLUE
        for s in range(1, 7):
            on = s in (s1, s2)
            f.rect(x0 + (s - 1) * 24, yy, 21, 34, c if on else "#EDF2F7", c if on else "#CBD5E0", 1.5, rx=3)
        f.text(x0 + 150, yy + 25, "%d,%d" % (s1, s2), 20, c, "start")
    b = textcard(f, 20, top + 5 * 62 + 10, 600, None,
                 "5 of the 15 pairs are next to each other (orange):\nP(together) = 5/15 = 1/3\n"
                 "Formula route: 2 × 5!/6! = 240/720 = 1/3 ✔", ORANGE, body_color=NAVY)
    fit_height(f, b)
    f.save(P(5))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5):
        fn()
