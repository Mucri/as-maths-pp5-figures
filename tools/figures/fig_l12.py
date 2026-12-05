"""Lesson 12 figures: addition and multiplication rules; exclusive and independent events."""
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson12-exclusive-independent-events")
P = lambda n: os.path.join(OUT, "l12-fig%d.png" % n)


def fig1():
    S = set(range(1, 7)); ev = {2, 4, 6}; five = {5}; ge4 = {4, 5, 6}
    assert not (ev & five) and Fr(len(ev | five), 6) == Fr(2, 3)
    assert ev & ge4 == {4, 6} and Fr(len(ev | ge4), 6) == Fr(4, 6)
    f = Fig(640, 900)
    y = f.title("Mutually exclusive events do not overlap: then, and only then, add",
                "One fair die: S = {1, 2, 3, 4, 5, 6}")
    top = y + 30
    # panel 1: exclusive
    f.card(15, top, 610, 290, GREY)
    f.text(36, top + 34, "S", 22, NAVY, "start", halo=False)
    venn(f, 210, 470, top + 150, 95)
    f.text(210, top + 40, "A: even", 20, BLUE)
    f.text(470, top + 40, "B: score 5", 20, ORANGE)
    for k, v in enumerate("246"):
        f.text(170 + 40 * k, top + 158, v, 24, NAVY, halo=False)
    f.text(470, top + 158, "5", 24, NAVY, halo=False)
    f.text(560, top + 270, "1", 22, GREY, halo=False)
    f.text(595, top + 270, "3", 22, GREY, halo=False)
    b = f.wrap(320, top + 330, "No overlap: P(A ∩ B) = 0, so P(A or B) = 3/6 + 1/6 = 2/3", 600, 20, GREEN)
    top2 = b + 30
    f.card(15, top2, 610, 290, GREY)
    f.text(36, top2 + 34, "S", 22, NAVY, "start", halo=False)
    venn(f, 250, 390, top2 + 150, 105)
    f.text(220, top2 + 34, "A: even", 20, BLUE)
    f.text(430, top2 + 34, "C: score ≥ 4", 20, ORANGE)
    f.text(200, top2 + 158, "2", 24, NAVY, halo=False)
    f.text(320, top2 + 140, "4", 24, NAVY, halo=False)
    f.text(320, top2 + 180, "6", 24, NAVY, halo=False)
    f.text(440, top2 + 158, "5", 24, NAVY, halo=False)
    f.text(60, top2 + 270, "1", 22, GREY, halo=False)
    f.text(575, top2 + 270, "3", 22, GREY, halo=False)
    b = f.wrap(320, top2 + 330, "Overlap {4, 6}: NOT exclusive. 3/6 + 3/6 = 1 counts 4 and 6 twice; the true P = 4/6.",
               600, 20, RED)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    pa, pb = 0.1, 0.05
    ends = [pa * pb, pa * (1 - pb), (1 - pa) * pb, (1 - pa) * (1 - pb)]
    assert [round(e, 3) for e in ends] == [0.005, 0.095, 0.045, 0.855] and abs(sum(ends) - 1) < 1e-12
    f = Fig(640, 640)
    y = f.title("Independent events: multiply along the branches",
                "Two machines fail independently: P(A fails) = 0.1, P(B fails) = 0.05")
    top = y + 60
    f.text(190, top, "machine A", 20, GREY); f.text(370, top, "machine B", 20, GREY)
    f.text(630, top, "probability", 20, GREY, "end")
    last = tree(f, 24, 150, 330, top + 60, 88,
                [("A fails", "0.1", RED), ("A works", "0.9", GREEN)],
                [[("B fails", "0.05", RED), ("B works", "0.95", GREEN)]] * 2,
                right=["0.1 × 0.05 = 0.005", "0.1 × 0.95 = 0.095", "0.9 × 0.05 = 0.045",
                       "0.9 × 0.95 = 0.855"])
    b = f.wrap(320, last + 66, "The four end probabilities add to 1 ✔", 600, 20, GREEN)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    only_t, both, only_c, neither = 32, 16, 24, 48
    n = only_t + both + only_c + neither
    pt, pc, ptc = Fr(only_t + both, n), Fr(both + only_c, n), Fr(both, n)
    assert n == 120 and pt == Fr(2, 5) and pc == Fr(1, 3) and ptc == pt * pc == Fr(2, 15)
    f = Fig(640, 800)
    y = f.title("Testing independence with a Venn diagram", "Survey of 120 people: who drinks tea (T) and coffee (C)?")
    top = y + 30
    f.card(15, top, 610, 330, GREY)
    f.text(36, top + 34, "120 people", 20, NAVY, "start", halo=False)
    venn(f, 250, 390, top + 180, 115)
    f.text(190, top + 52, "T (tea)", 20, BLUE)
    f.text(460, top + 52, "C (coffee)", 20, ORANGE)
    f.text(195, top + 189, "32", 26, NAVY, halo=False)
    f.text(320, top + 189, "16", 26, NAVY, halo=False)
    f.text(445, top + 189, "24", 26, NAVY, halo=False)
    f.text(590, top + 312, "48", 26, NAVY, "end", halo=False)
    b = textcard(f, 20, top + 350, 600, None,
                 "P(T) = 48/120 = 2/5;  P(C) = 40/120 = 1/3\nP(T) × P(C) = 2/15\nP(T ∩ C) = 16/120 = 2/15\n"
                 "Equal, so T and C are INDEPENDENT", GREEN, body_color=NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    r, g = 5, 3
    w = [Fr(r, 8) * Fr(r, 8), Fr(r, 8) * Fr(g, 8), Fr(g, 8) * Fr(r, 8), Fr(g, 8) * Fr(g, 8)]
    wo = [Fr(5, 8) * Fr(4, 7), Fr(5, 8) * Fr(3, 7), Fr(3, 8) * Fr(5, 7), Fr(3, 8) * Fr(2, 7)]
    assert w == [Fr(25, 64), Fr(15, 64), Fr(15, 64), Fr(9, 64)] and sum(w) == 1
    assert wo == [Fr(5, 14), Fr(15, 56), Fr(15, 56), Fr(3, 28)] and sum(wo) == 1
    assert w[1] + w[2] == Fr(15, 32) and wo[1] + wo[2] == Fr(15, 28)
    f = Fig(640, 1000)
    y = f.title("With or without replacement? The second branches change",
                "5 red and 3 green counters; two are taken one after the other")
    top = y + 50
    for k, (head, col, sec, res, note) in enumerate([
            ("WITH replacement", BLUE, [("5/8", "3/8"), ("5/8", "3/8")], ["25/64", "15/64", "15/64", "9/64"],
             "P(both red) = 25/64: the second draw is independent of the first"),
            ("WITHOUT replacement", ORANGE, [("4/7", "3/7"), ("5/7", "2/7")], ["5/14", "15/56", "15/56", "3/28"],
             "P(both red) = 5/14: the second draw depends on the first")]):
        t = top + k * 400
        f.text(20, t, head, 22, col, "start")
        last = tree(f, 30, 180, 400, t + 50, 76,
                    [("R", "5/8", RED), ("G", "3/8", GREEN)],
                    [[("R", sec[0][0], RED), ("G", sec[0][1], GREEN)], [("R", sec[1][0], RED), ("G", sec[1][1], GREEN)]],
                    right=res, rx=560)
        end = f.wrap(320, last + 58, note, 600, 20, col)
    b = f.wrap(320, end + 50, "P(one of each): with = 15/32, without = 15/28", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
