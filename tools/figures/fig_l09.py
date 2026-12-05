"""Lesson 9 figures: arrangements with restrictions. Every count is checked by brute-force enumeration."""
import os, sys
from itertools import permutations
from math import factorial as F, comb, perm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson09-restricted-arrangements")
P = lambda n: os.path.join(OUT, "l09-fig%d.png" % n)


def adj(w, a, b):
    i, j = w.index(a), w.index(b)
    return abs(i - j) == 1


def seat(f, x, y, s, col=NAVY, w=56, h=48, fill=None, size=20):
    f.rect(x, y, w, h, fill or LIGHT.get(col, "#fff"), col, 2.5, rx=8)
    f.text(x + w / 2, y + h / 2 + 7, s, size, col, halo=False)


def fig1():
    n = sum(1 for w in permutations("ABCDE") if adj(w, "A", "B"))
    assert n == 48 == F(4) * F(2)
    f = Fig(640, 800)
    y = f.title("The block method: people who must be together move as one unit",
                "Five people A to E in a line; A and B must stand together")
    top = y + 40
    for k in range(4):
        yy = top + k * 74
        f.text(20, yy + 34, "seats %d–%d" % (k + 1, k + 2), 20, GREY, "start")
        for s in range(5):
            on = s in (k, k + 1)
            seat(f, 130 + s * 64, yy, "A/B" if on else "·", BLUE if on else GREY, fill=None if on else "#F7FAFC")
        f.text(620, yy + 34, "3! × 2! = 12", 20, NAVY, "end")
    b = textcard(f, 20, top + 4 * 74 + 16, 600, "Glue A and B into one block",
                 "units = [AB], C, D, E: 4 units give 4! = 24 orders\ninside the block: AB or BA gives 2!\n"
                 "Total = 4! × 2! = 48\nCheck: 4 block positions × 3! × 2! = 48 ✔", GREEN)
    b = f.wrap(320, b + 36, "n people, k together: (n − k + 1)! × k!", 600, 22, ORANGE)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    people = "1234abc"     # digits boys, letters girls
    n = sum(1 for w in permutations(people)
            if not any(w[i].isalpha() and w[i + 1].isalpha() for i in range(6)))
    assert n == 1440 == F(4) * perm(5, 3)
    f = Fig(640, 640)
    y = f.title("The gap method for “no two together”",
                "4 boys are arranged first; the 3 girls go into 3 of the 5 gaps")
    top = y + 60
    x = 36
    for i in range(9):
        cx = x + i * 71
        if i % 2 == 0:
            g = i // 2 + 1
            f.rect(cx - 18, top, 36, 60, "#ffffff", ORANGE, 2.5, rx=6, dash="6,5")
            f.arrow(cx, top + 120, cx, top + 68, ORANGE, 2.5)
            f.text(cx, top + 146, "gap %d" % g, 20, ORANGE)
        else:
            f.add('<circle cx="%.1f" cy="%.1f" r="27" fill="%s" stroke="%s" stroke-width="3"/>' % (cx, top + 30, LIGHT[NAVY], NAVY))
            f.text(cx, top + 38, "B%d" % ((i + 1) // 2), 20, NAVY, halo=False)
    b = textcard(f, 20, top + 180, 600, None,
                 "Step 1: arrange the boys: 4! = 24\nStep 2: girls into different gaps (order matters): ⁵P₃ = 60\n"
                 "No two girls adjacent: 4! × ⁵P₃ = 1440", ORANGE, body_color=NAVY)
    b = f.wrap(320, b + 36, "Each gap holds at most one girl, so no two girls can be next to each other.", 600, 20, GREY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    ws = list(permutations("ABCDEFG"))
    tot = len(ws)
    block = sum(1 for w in ws if max(w.index(c) for c in "ABC") - min(w.index(c) for c in "ABC") == 2)
    none2 = sum(1 for w in ws if not (adj(w, "A", "B") or adj(w, "A", "C") or adj(w, "B", "C")))
    assert (tot, block, tot - block, none2) == (5040, 720, 4320, 1440)
    f = Fig(640, 700)
    y = f.title("“Not all together” is not “no two together”",
                "Seven people in a line, three of whom are A, B and C")
    a = Axes(f, (30, 0, 500, 10), (0, 5040), (0, 1))
    rows = [("All 7 people, no restriction", tot, NAVY), ("A, B, C all together (block)", block, BLUE),
            ("A, B, C NOT all together", tot - block, ORANGE), ("No two of A, B, C together (gaps)", none2, GREEN)]
    top = y + 50
    for i, (lab, v, col) in enumerate(rows):
        yy = top + i * 92
        f.text(30, yy, lab, 20, col, "start")
        f.rect(a.X(0), yy + 14, a.X(v) - a.X(0), 40, col, col, 1)
        f.text(a.X(v) + 10, yy + 42, str(v), 22, col, "start")
    ax = Axes(f, (30, top + 4 * 92, 500, 10), (0, 5040), (0, 1))
    ax.xaxis(range(0, 5001, 1000), "number of arrangements")
    b = f.wrap(320, top + 4 * 92 + 110, "5040 − 720 = 4320 answers “not all together” only. "
               "“No two together” needs the gap method: 1440.", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    def alt(nm, nw):
        ppl = ["M%d" % i for i in range(nm)] + ["W%d" % i for i in range(nw)]
        return sum(1 for w in permutations(ppl) if all(w[i][0] != w[i + 1][0] for i in range(len(w) - 1)))
    assert alt(4, 3) == 144 == F(4) * F(3)
    assert 2 * F(4) * F(4) == 1152
    f = Fig(640, 760)
    y = f.title("Alternating arrangements: count the patterns, then fill them")
    top = y + 56

    def row(yy, pat, lab):
        f.text(20, yy, lab, 20, NAVY, "start")
        x0 = 320 - (len(pat) * 66 - 10) / 2
        for i, c in enumerate(pat):
            seat(f, x0 + i * 66, yy + 14, c, NAVY if c == "M" else ORANGE, w=56, h=48, size=22)
        return yy + 62

    b = row(top, "MWMWMWMW", "Pattern 1")
    b = row(b + 36, "WMWMWMWM", "Pattern 2")
    b = f.wrap(320, b + 40, "4 men and 4 women: 2 patterns × 4! × 4! = 1152", 600, 20, NAVY)
    b = row(b + 50, "MWMWMWM", "Only pattern")
    b = f.wrap(320, b + 40, "4 men and 3 women: the line must start and end with M, so 1 × 4! × 3! = 144",
               600, 20, NAVY)
    b = textcard(f, 20, b + 26, 600, "Decide the PATTERN first, then arrange each group in its own seats.",
                 "Equal numbers: 2 patterns. One extra person: 1 pattern (the larger group fills both ends).", GREEN)
    fit_height(f, b)
    f.save(P(4))


def fig5():
    # seats 0-3 front row, 4-7 back row; adjacency only within a row
    pairs = [(r * 4 + i, r * 4 + i + 1) for r in range(2) for i in range(3)]
    assert len(pairs) == 6
    assert len(pairs) * 2 * F(6) == 8640
    f = Fig(640, 640)
    y = f.title("Two rows: count the pairs of seats that really are next to each other",
                "8 people in two rows of 4; A and B must sit next to each other in the same row")
    top = y + 40
    for r, name in enumerate(["Front row", "Back row"]):
        yy = top + r * 140
        f.text(20, yy + 22, name, 22, NAVY, "start")
        for i in range(4):
            x = 40 + i * 145
            f.rect(x, yy + 38, 120, 50, "#F7FAFC", NAVY, 2.5, rx=8)
            f.text(x + 60, yy + 70, "seat %d" % (r * 4 + i + 1), 20, GREY, halo=False)
            if i < 3:
                f.line(x + 124, yy + 63, x + 141, yy + 63, ORANGE, 5)
                f.text(x + 132, yy + 118, "pair %d" % (r * 3 + i + 1), 20, ORANGE)
    b = textcard(f, 20, top + 290, 600, None,
                 "Adjacent pairs: 3 in each row × 2 rows = 6\nA and B in a pair: 6 × 2! (who sits on the left)\n"
                 "The other 6 people: 6!\nTotal = 6 × 2 × 720 = 8640", ORANGE, body_color=NAVY)
    b = f.wrap(320, b + 36, "Seat 4 (end of the front row) is NOT next to seat 5 (start of the back row).", 600, 20, GREY)
    fit_height(f, b)
    f.save(P(5))


def fig6():
    ws = set(permutations("NEEDLESS"))
    tot = len(ws)
    together = sum(1 for w in ws if "SS" in "".join(w))
    assert (tot, together, tot - together) == (3360, 840, 2520)
    assert F(6) // F(3) == 120 and comb(7, 2) == 21
    f = Fig(640, 860)
    y = f.title("Restriction with repetition: NEEDLESS with the two S's apart")
    top = y + 40
    y1 = f.wrap(320, top, "Step 1: arrange N, E, E, E, D, L (one example shown): 6!/3! = 120 ways", 600, 20, NAVY)
    yy = y1 + 26
    for i, c in enumerate("NEEEDL"):
        x = 72 + i * 84
        seat(f, x, yy, c, NAVY, w=50, h=50, size=22)
    for g in range(7):
        x = 72 - 17 + g * 84
        f.arrow(x, yy + 100, x, yy + 58, ORANGE, 3)
    y2 = f.wrap(320, yy + 130, "Step 2: the two S's go into 2 of these 7 gaps. They are identical, so ⁷C₂ = 21 ways.",
                600, 20, ORANGE)
    a = Axes(f, (30, 0, 500, 10), (0, 3360), (0, 1))
    top2 = y2 + 56
    for i, (lab, v, col) in enumerate([("all arrangements: 8!/(3! 2!)", tot, NAVY), ("S's together", together, BLUE),
                                       ("S's apart", tot - together, GREEN)]):
        yy = top2 + i * 88
        f.text(30, yy, lab, 20, col, "start")
        f.rect(a.X(0), yy + 14, a.X(v) - a.X(0), 38, col, col, 1)
        f.text(a.X(v) + 10, yy + 41, str(v), 22, col, "start")
    b = f.wrap(320, top2 + 3 * 88 + 20, "Gap method: 120 × 21 = 2520. Complement: 3360 − 840 = 2520 ✔",
               600, 22, GREEN)
    fit_height(f, b)
    f.save(P(6))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5, fig6):
        fn()
