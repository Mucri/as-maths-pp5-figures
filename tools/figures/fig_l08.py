"""Lesson 8 figures: factorials, permutations and repeated objects."""
import os, sys
from itertools import permutations
from math import factorial as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson08-permutations-repeated-objects")
P = lambda n: os.path.join(OUT, "l08-fig%d.png" % n)
COL = {"A": BLUE, "B": ORANGE, "C": GREEN, "D": RED}


def node(f, x, y, ch, r=19):
    c = COL[ch]
    f.add('<circle cx="%.1f" cy="%.1f" r="%s" fill="#ffffff" stroke="%s" stroke-width="3"/>' % (x, y, r, c))
    f.text(x, y + 7, ch, 20, c, halo=False, check=False)
    f.mark(x - r, y - r, x + r, y + r, "node")


def fig1():
    perms = ["".join(p) for p in permutations("ABC")]
    assert len(perms) == 6 == F(3)
    f = Fig(640, 700)
    y = f.title("Every arrangement is one path through the tree", "Arranging the letters A, B, C in a line")
    xs = [40, 170, 300, 430]
    hy = y + 50
    for x, t, s in [(xs[1], "1st place", "3 ways"), (xs[2], "2nd place", "2 ways"), (xs[3], "3rd place", "1 way")]:
        f.text(x, hy, t, 20, NAVY); f.text(x, hy + 26, s, 20, GREY)
    top = hy + 70; gap = 58
    leafy = [top + i * gap for i in range(6)]
    f.dot(xs[0], np.mean(leafy), NAVY, 7, mark=False)
    for i, a in enumerate("ABC"):
        y1 = np.mean(leafy[2 * i: 2 * i + 2])
        f.line(xs[0], np.mean(leafy), xs[1] - 19, y1, "#A0AEC0", 2)
        rest = [c for c in "ABC" if c != a]
        for j, b in enumerate(rest):
            y2 = leafy[2 * i + j]
            f.line(xs[1] + 19, y1, xs[2] - 19, y2, "#A0AEC0", 2)
            c = [z for z in rest if z != b][0]
            f.line(xs[2] + 19, y2, xs[3] - 19, y2, "#A0AEC0", 2)
            node(f, xs[2], y2, b); node(f, xs[3], y2, c)
            f.text(xs[3] + 40, y2 + 7, "→ " + a + b + c, 22, NAVY, "start")
        node(f, xs[1], y1, a)
    b = textcard(f, 20, leafy[-1] + 50, 600, "3 × 2 × 1 = 3! = 6",
                 "n different objects: n! = n(n − 1) … × 1 ways.\nNote that 0! = 1.", GREEN)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    L = "ABCD"
    assert len(list(permutations(L, 2))) == 12
    pair_col = {frozenset("AB"): BLUE, frozenset("AC"): ORANGE, frozenset("AD"): GREEN,
                frozenset("BC"): RED, frozenset("BD"): NAVY, frozenset("CD"): GREY}
    f = Fig(640, 800)
    y = f.title("Permutation: order matters. Combination: it does not", "Choosing 2 of the 4 letters A, B, C, D")
    cs = 76; gx = 320 - 2 * cs + 30; gy = y + 90
    f.text(gx + 2 * cs, gy - 46, "second letter", 20, NAVY)
    f.text(gx - 60, gy + 2 * cs - 4, "first", 20, NAVY, "middle")
    f.text(gx - 60, gy + 2 * cs + 22, "letter", 20, NAVY, "middle")
    for i, a in enumerate(L):
        f.text(gx + i * cs + cs / 2, gy - 12, a, 20, NAVY)
        f.text(gx - 14, gy + i * cs + cs / 2 + 7, a, 20, NAVY, "end")
        for j, b in enumerate(L):
            x, yy = gx + j * cs, gy + i * cs
            if a == b:
                f.rect(x, yy, cs, cs, "#EDF2F7", "#CBD5E0", 1.5)
                f.text(x + cs / 2, yy + cs / 2 + 7, "—", 20, GREY, halo=False)
            else:
                c = pair_col[frozenset(a + b)]
                shade = LIGHT[c]
                f.rect(x, yy, cs, cs, shade, c, 2.5)
                f.text(x + cs / 2, yy + cs / 2 + 8, a + b, 22, c, halo=False)
    b = textcard(f, 20, gy + 4 * cs + 30, 600, None,
                 "Permutations (ordered): ⁴P₂ = 4 × 3 = 12 cells\n"
                 "Combinations: AB and BA are one selection (same colour), so ⁴C₂ = 12 ÷ 2! = 6", NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    lab = ["A₁A₂B", "A₂A₁B", "A₁BA₂", "A₂BA₁", "BA₁A₂", "BA₂A₁"]
    dist = sorted(set("".join(p) for p in permutations("AAB")), key=lambda s: ["AAB", "ABA", "BAA"].index(s))
    assert len(dist) == 3 == F(3) // F(2)
    cols = [BLUE, ORANGE, GREEN]
    f = Fig(640, 800)
    y = f.title("Why divide by p!? Identical letters cannot be told apart",
                "Arrangements of A, A, B: label the A's, then remove the labels")
    top = y + 50
    f.text(130, top, "3! = 6 labelled", 20, NAVY); f.text(500, top, "3 distinct", 20, NAVY)
    for i, s in enumerate(lab):
        c = cols[i // 2]
        yy = top + 24 + i * 62
        f.rect(30, yy, 200, 44, LIGHT[c], c, 2.5, rx=8)
        f.text(130, yy + 30, s, 22, c, halo=False)
        f.arrow(234, yy + 22, 418, top + 24 + (i // 2) * 124 + 52, c, 2.5)
    for k, s in enumerate(dist):
        c = cols[k]; yy = top + 24 + k * 124 + 30
        f.rect(422, yy, 156, 46, LIGHT[c], c, 3, rx=8)
        f.text(500, yy + 32, s, 24, c, halo=False)
    b = textcard(f, 20, top + 24 + 6 * 62 + 20, 600, "3!/2! = 6/2 = 3",
                 "Each distinct pattern appears 2! = 2 times (swap A₁ and A₂).\n"
                 "In general: n objects with p alike, q alike, … give n!/(p! q! …) arrangements.", GREEN)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    words = set(permutations("BANANA"))
    tot = len(words)
    by = {c: sum(1 for w in words if w[0] == c) for c in "ABN"}
    assert tot == 60 and by == {"A": 30, "B": 10, "N": 20}
    f = Fig(640, 640)
    y = f.title("Checking a total by splitting into cases: BANANA",
                "6!/(3! 2!) = 60 arrangements, sorted by the first letter")
    a = Axes(f, (40, 0, 520, 10), (0, 35), (0, 1))
    rows = [("A", "first letter A: 5!/(2! 2!) = 30", BLUE), ("B", "first letter B: 5!/(3! 2!) = 10", ORANGE),
            ("N", "first letter N: 5!/(3! 1!) = 20", GREEN)]
    top = y + 50
    for i, (c, lab, col) in enumerate(rows):
        yy = top + i * 100
        f.text(40, yy, lab, 20, col, "start")
        v = by[c]
        f.rect(a.X(0), yy + 14, a.X(v) - a.X(0), 40, LIGHT[col], col, 2.5)
        f.text(a.X(v) + 10, yy + 42, str(v), 22, col, "start")
    ax = Axes(f, (40, top + 300, 520, 10), (0, 35), (0, 1))
    ax.xaxis(range(0, 36, 5), "number of arrangements")
    b = f.wrap(320, top + 410, "30 + 10 + 20 = 60 ✔  The cases agree with 6!/(3! 2!).", 600, 22, GREEN)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
