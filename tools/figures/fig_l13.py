"""Lesson 13 figures: conditional probability and tree diagrams."""
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *
from fig_l11 import grid

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson13-conditional-probability")
P = lambda n: os.path.join(OUT, "l13-fig%d.png" % n)


def fig1():
    cells = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    B = [c for c in cells if sum(c) >= 9]; A = [c for c in cells if 6 in c]
    AB = [c for c in B if c in A]
    assert (len(A), len(B), len(AB)) == (11, 10, 7)
    assert Fr(len(AB), len(B)) == Fr(7, 10) and Fr(len(AB), len(A)) == Fr(7, 11)
    f = Fig(640, 900)
    y = f.title("Conditioning shrinks the sample space",
                "Two fair dice: B = “total ≥ 9” (shaded), A = “at least one 6” (dot)")
    x0, y0, cs = 160, y + 90, 54
    b = grid(f, x0, y0, range(1, 7), range(1, 7), lambda a, c: a + c, lambda a, c: a + c >= 9, cs=cs)
    for (a, c) in A:
        f.dot(x0 + (c - 1) * cs + cs - 11, y0 + (a - 1) * cs + 11, BLUE, 6, mark=False)
    b = textcard(f, 20, b + 26, 600, None,
                 "Whole sample space: 36 outcomes; P(A) = 11/36\nGiven B, only the 10 shaded cells remain possible.\n"
                 "Of these, 7 have a 6 (dot): P(A | B) = 7/10\nReversed: P(B | A) = 7/11 (different!)", ORANGE,
                 body_color=NAVY)
    b = f.wrap(320, b + 36, "n(A ∩ B) stays 7; only the denominator changes with the condition.", 600, 20, GREY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    pa, pb, pab = 0.5, 0.4, 0.15
    assert abs(pab / pb - 0.375) < 1e-12 and abs(pab / pa - 0.3) < 1e-12 and round((pa - pab) / (1 - pb), 3) == 0.583
    f = Fig(640, 800)
    y = f.title("P(A | B) = P(A ∩ B) ÷ P(B): the part of B that is also A",
                "P(A) = 0.5, P(B) = 0.4, P(A ∩ B) = 0.15")
    top = y + 30
    f.card(15, top, 610, 330, GREY)
    venn(f, 250, 390, top + 180, 115)
    f.add('<circle cx="390" cy="%.1f" r="115" fill="none" stroke="%s" stroke-width="6"/>' % (top + 180, ORANGE))
    f.text(190, top + 52, "A", 22, BLUE)
    f.text(450, top + 52, "B", 22, ORANGE)
    f.text(190, top + 189, "0.35", 24, NAVY, halo=False)
    f.text(320, top + 189, "0.15", 24, NAVY, halo=False)
    f.text(450, top + 189, "0.25", 24, NAVY, halo=False)
    f.text(600, top + 312, "0.25", 22, GREY, "end", halo=False)
    b = textcard(f, 20, top + 350, 600, None,
                 "Given B: look only inside B, which has total 0.15 + 0.25 = 0.4\nP(A | B) = 0.15/0.4 = 0.375\n"
                 "P(B | A) = 0.15/0.5 = 0.3\nP(A | B′) = 0.35/0.6 = 0.583", GREEN, body_color=NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    late = 0.3 * 0.2 + 0.7 * 0.05
    assert round(late, 3) == 0.095 and Fr(60, 95) == Fr(12, 19)
    f = Fig(640, 700)
    y = f.title("Each second-stage branch is a conditional probability",
                "P(rain) = 0.3; P(late | rain) = 0.2; P(late | no rain) = 0.05")
    top = y + 60
    f.text(160, top, "weather", 20, GREY); f.text(360, top, "Ana", 20, GREY)
    f.text(630, top, "probability", 20, GREY, "end")
    last = tree(f, 24, 140, 340, top + 60, 88,
                [("Rain", "0.3", BLUE), ("No rain", "0.7", NAVY)],
                [[("Late", "0.2", ORANGE), ("On time", "0.8", GREEN)], [("Late", "0.05", ORANGE), ("On time", "0.95", GREEN)]],
                right=[("0.3 × 0.2 = 0.06", ORANGE), "0.3 × 0.8 = 0.24", ("0.7 × 0.05 = 0.035", ORANGE),
                       "0.7 × 0.95 = 0.665"])
    b = textcard(f, 20, last + 50, 600, None,
                 "P(late) = 0.06 + 0.035 = 0.095 (orange)\nP(rain | late) = 0.06/0.095 = 12/19", ORANGE, body_color=NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    N = 10000; ill = round(N * 0.02); well = N - ill
    tp = round(ill * 0.95); fp = round(well * 0.08)
    assert (ill, well, tp, fp, tp + fp) == (200, 9800, 190, 784, 974) and round(tp / (tp + fp), 3) == 0.195
    f = Fig(640, 700)
    y = f.title("Why a positive result is usually a false alarm",
                "10 000 people screened: 2% have the condition; the test detects 95%; false-positive rate 8%")
    top = y + 50
    f.text(20, top, "Population of 10 000", 22, NAVY, "start")
    x0, W = 20, 600
    f.rect(x0, top + 16, W * ill / N, 50, RED, RED, 1)
    f.rect(x0 + W * ill / N, top + 16, W * well / N, 50, "#A0AEC0", "#A0AEC0", 1)
    f.text(x0, top + 96, "200 with the condition", 20, RED, "start")
    f.text(x0 + W, top + 96, "9800 without", 20, GREY, "end")
    t2 = top + 160
    f.text(20, t2, "Everyone who tests positive: 974", 22, NAVY, "start")
    w1 = W * tp / (tp + fp)
    f.rect(x0, t2 + 16, w1, 50, RED, RED, 1)
    f.rect(x0 + w1, t2 + 16, W - w1, 50, ORANGE, ORANGE, 1)
    f.text(x0 + w1 / 2, t2 + 49, "190 true", 20, "#ffffff", halo=False)
    f.text(x0 + w1 + (W - w1) / 2, t2 + 49, "784 false positives", 20, "#ffffff", halo=False)
    b = textcard(f, 20, t2 + 100, 600, "P(condition | positive) = 190/974 = 0.195",
                 "The false positives come from the much larger healthy group, so they outnumber the true positives "
                 "about 4 to 1.", GREEN, body_color=NAVY)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
