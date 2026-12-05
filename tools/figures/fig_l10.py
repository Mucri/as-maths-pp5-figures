"""Lesson 10 figures: combinations and selections. Counts are checked by enumeration."""
import os, sys
from itertools import permutations, combinations
from math import factorial as F, comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson10-combinations-selections")
P = lambda n: os.path.join(OUT, "l10-fig%d.png" % n)
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
C = lambda n, r: "%sC%s" % (str(n).translate(SUP), str(r).translate(SUB))


def fig1():
    sels = list(combinations("ABCD", 3))
    assert len(sels) == 4 and len(list(permutations("ABCD", 3))) == 24
    f = Fig(640, 640)
    y = f.title("Each selection of r objects gives r! arrangements", "Choosing 3 of the letters A, B, C, D")
    top = y + 50
    f.text(78, top, "selection", 20, NAVY); f.text(420, top, "its 3! = 6 arrangements", 20, NAVY)
    cols = [BLUE, ORANGE, GREEN, RED]
    for i, s in enumerate(sels):
        yy = top + 22 + i * 76; col = cols[i]
        f.rect(16, yy, 124, 50, LIGHT[col], col, 3, rx=8)
        f.text(78, yy + 33, "{%s}" % ", ".join(s), 20, col, halo=False)
        f.arrow(146, yy + 25, 184, yy + 25, col, 2.5)
        for j, p in enumerate(permutations(s)):
            x = 192 + j * 74
            f.rect(x, yy + 3, 66, 44, "#ffffff", col, 2.5, rx=6)
            f.text(x + 33, yy + 33, "".join(p), 20, col, halo=False)
    b = textcard(f, 20, top + 22 + 4 * 76 + 10, 600, None,
                 "⁴P₃ = 24 arrangements = 4 selections × 3!\nso ⁴C₃ = 24 ÷ 6 = 4", ORANGE,
                 body_color=NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    f = Fig(640, 640)
    y = f.title("Pascal's triangle lists the values of ⁿCᵣ")
    top = y + 40
    sp = 63; w = 56
    cx = 50 + 4 * sp + w / 2 + 6
    for n in range(9):
        yy = top + n * 52
        f.text(12, yy + 31, "n = %d" % n, 20, GREY, "start")
        for r in range(n + 1):
            x = cx + (r - n / 2) * sp - w / 2 + 16
            hl = n == 8 and r in (3, 5)
            f.rect(x, yy, w, 42, LIGHT[ORANGE] if hl else "#F7FAFC", ORANGE if hl else "#A0AEC0", 3 if hl else 1.5, rx=6)
            f.text(x + w / 2, yy + 29, str(comb(n, r)), 20, ORANGE if hl else NAVY, halo=False)
    assert comb(8, 3) == comb(8, 5) == 56
    b = f.wrap(320, top + 9 * 52 + 30, "Row 8: ⁸C₃ = ⁸C₅ = 56. Choosing 3 to take is the same "
               "as choosing 5 to leave.", 600, 20, ORANGE)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    counts = [comb(4, k) * comb(6, 5 - k) for k in range(5)]
    assert counts == [6, 60, 120, 60, 6] and sum(counts) == comb(10, 5) == 252
    f = Fig(640, 700)
    y = f.title("Committees of 5 from 6 men and 4 women", "Sorted by the number of women")
    a = Axes(f, (70, y + 70, 540, 300), (-0.5, 4.5), (0, 130))
    a.grid(ys=range(20, 131, 20))
    for k, v in enumerate(counts):
        col = RED if k == 0 else GREEN
        a.bar(k - 0.33, k + 0.33, v, col, fill=col, opacity=0.9)
        f.text(a.X(k), a.Y(v) - 10, str(v), 20, col)
    a.yaxis(range(0, 131, 20), "number of committees")
    f.line(a.X(-0.5), a.Y(0), a.X(4.5), a.Y(0), NAVY, 2.5)
    for k in range(5):
        f.text(a.X(k), a.Y(0) + 30, "%d women" % k if k != 1 else "1 woman", 20, NAVY)
        f.text(a.X(k), a.Y(0) + 58, "%s×%s" % (C(4, k), C(6, 5 - k)), 20, GREY)
    b = textcard(f, 20, a.Y(0) + 86, 600, None,
                 "Total = 252 = ¹⁰C₅\nAt least 1 woman = 252 − 6 = 246 (all but the red bar)\n"
                 "At least 3 women = 60 + 6 = 66", GREEN, body_color=NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    ppl = "ABcdefghij"
    cs = list(combinations(ppl, 5))
    cnt = {"neither": 0, "A only": 0, "B only": 0, "both": 0}
    for c in cs:
        a, b = "A" in c, "B" in c
        cnt["both" if a and b else "A only" if a else "B only" if b else "neither"] += 1
    assert list(cnt.values()) == [56, 70, 70, 56] == [comb(8, 5), comb(8, 4), comb(8, 4), comb(8, 3)]
    f = Fig(640, 700)
    y = f.title("“Must include” and “cannot both”: four cases fill the whole space",
                "All 252 committees of 5 from 10 people, split by whether A and B are on them")
    top = y + 30
    parts = [("neither A nor B", 56, C(8, 5), GREY), ("A but not B", 70, C(8, 4), BLUE),
             ("B but not A", 70, C(8, 4), ORANGE), ("both A and B", 56, C(8, 3), RED)]
    x = 20
    for lab, v, cc, col in parts:
        w = 600 * v / 252
        f.rect(x, top, w, 60, col, "#ffffff", 2)
        f.text(x + w / 2, top + 38, str(v), 24, "#ffffff", halo=False)
        x += w
    for i, (lab, v, cc, col) in enumerate(parts):
        yy = top + 100 + i * 38
        f.rect(30, yy - 18, 22, 22, col, col, 1)
        f.text(64, yy, "%s: %s = %d" % (lab, cc, v), 20, col, "start")
    b = textcard(f, 20, top + 100 + 4 * 38 + 6, 600, None,
                 "Must include A: choose 4 more from 9: ⁹C₄ = 126 = 70 + 56\n"
                 "A and B cannot both be chosen: 252 − 56 = 196\nCheck by cases: 56 + 70 + 70 = 196 ✔\n"
                 "Exactly one of A and B: 70 + 70 = 140", NAVY)
    fit_height(f, b)
    f.save(P(4))


def fig5():
    sels = sorted(set(tuple(sorted(c)) for c in combinations("BANANA", 3)))
    arr = {s: len(set(permutations(s))) for s in sels}
    assert len(sels) == 6 and sum(arr.values()) == 19
    order = [("A", "A", "A"), ("A", "A", "B"), ("A", "A", "N"), ("A", "B", "N"), ("A", "N", "N"), ("B", "N", "N")]
    assert set(order) == set(sels)
    f = Fig(640, 760)
    y = f.title("Selections from letters with repeats: list the cases",
                "3 letters from BANANA: A × 3, N × 2, B × 1")
    top = y + 40
    a = Axes(f, (360, 0, 240, 10), (0, 6), (0, 1))
    for i, s in enumerate(order):
        yy = top + i * 66
        f.rect(30, yy, 130, 48, LIGHT[NAVY], NAVY, 2.5, rx=8)
        f.text(95, yy + 32, " ".join(s), 22, NAVY, halo=False)
        n = arr[s]
        f.text(180, yy + 32, "→ %d arrangement%s" % (n, "" if n == 1 else "s"), 20, ORANGE, "start")
        f.rect(a.X(0), yy + 10, a.X(n) - a.X(0), 28, ORANGE, ORANGE, 1)
    b = f.wrap(320, top + 6 * 66 + 26, "6 different selections of 3 letters, but 19 different 3-letter arrangements",
               600, 20, NAVY)
    b = f.wrap(320, b + 34, "With repeated letters, list selections by cases: ⁶C₃ = 20 would treat the A's as different.",
               600, 20, GREY)
    fit_height(f, b)
    f.save(P(5))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5):
        fn()
