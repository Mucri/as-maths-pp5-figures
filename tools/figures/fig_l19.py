"""Lesson 19 figures: finding mu, sigma and unknown values; modelling."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *
from p5normal import *
from fig_l18 import zl

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson19-finding-mean-sd-normal")
P = lambda n: os.path.join(OUT, "l19-fig%d.png" % n)
B, O, R, G = BLUE, ORANGE, RED, GREEN


def multi(n, title, sub, panels):
    f = Fig(640, 2000)
    y = f.title(title, sub)
    b = y + 24
    for p in panels:
        b = npanel(f, b, *p) + 14
    fit_height(f, b - 14)
    f.save(P(n))


def fig1():
    assert round(60 + 1.645 * 8, 2) == 73.16 and round(60 + 0.842 * 8, 3) == 66.736 and round(60 - 1.282 * 8, 3) == 49.744
    multi(1, "Worked Example 1: the area is known, the boundary x is not", "X ~ N(60, 8²)", [
        ("(a) area 0.95 to the left", 60, 8, [(None, 73.16, B)], [(60, "60", None), (73.16, "73.2", None)],
         "z = 1.645, x = 73.16", "x"),
        ("(b) area 0.2 to the right", 60, 8, [(66.736, None, O)], [(60, "60", None), (66.736, "66.7", None)],
         "z = 0.842, x = 66.736", "x"),
        ("(c) area 0.1 to the left", 60, 8, [(None, 49.744, B)], [(49.744, "49.7", None), (60, "60", None)],
         "z = −1.282, x = 49.744", "x")])


def fig2():
    a = 1.645 * 15
    assert round(a, 3) == 24.675
    multi(2, "Worked Example 2: a central 90% leaves 5% in each tail", "X ~ N(200, 15²)", [
        ("P(200 − a < X < 200 + a) = 0.9", 200, 15, [(200 - a, 200 + a, B)],
         [(200 - a, "175.3", None), (200, "200", None), (200 + a, "224.7", None)], "a = 1.645 × 15 = 24.675", "x")])


def fig3():
    s = 20 / 1.282; mu = 40 - 1.96 * 3
    assert round(s, 2) == 15.60 and round(mu, 2) == 34.12
    multi(3, "Worked Example 3: one condition fixes one unknown", None, [
        ("(a) μ = 500, P(X < 520) = 0.9", 500, s, [(None, 520, B)], [(500, "500", None), (520, "520", None)],
         "20/σ = 1.282, so σ = 15.60", "x"),
        ("(b) σ = 3, P(X > 40) = 0.025", mu, 3, [(40, None, O)], [(mu, "34.12", None), (40, "40", None)],
         "(40 − μ)/3 = 1.96, so μ = 34.12", "x")])


def fig4():
    assert round(Phi(-1.5), 4) == 0.0668 and round(1 - Phi(1), 4) == 0.1587
    multi(4, "Worked Example 4: two tail areas give two equations", None, [
        ("P(X < 35) = 0.0668, P(X > 65) = 0.1587", 53, 12, [(None, 35, B), (65, None, O)],
         [(35, "35", zl(-1.5)), (53, "53", None), (65, "65", zl(1))], "μ = 53, σ = 12", "x")])


def fig5():
    s = 10 / (1.645 + 1.036); mu = 10 + 1.036 * s
    assert round(s, 3) == 3.730 and round(mu, 3) == 13.864
    multi(5, "Worked Example 5: one z from the table body, one from the critical values", None, [
        ("15% below 10 (blue), 5% above 20 (orange)", mu, s, [(None, 10, B), (20, None, O)],
         [(10, "10", zl(-1.036)), (mu, "13.86", None), (20, "20", zl(1.645))], "μ = 13.864, σ = 3.730", "x")])


def fig6():
    assert round(Phi(-1.6), 4) == 0.0548 and round(165 - 0.674 * 7, 1) == 160.3
    multi(6, "Worked Example 6: a normal model for waiting times puts area below zero", None, [
        ("N(4, 2.5²): P(X < 0)", 4, 2.5, [(None, 0, R)], [(0, "0", zl(-1.6)), (4, "4", None)],
         "Φ(−1.6) = 0.0548: impossible waits", "minutes"),
        ("N(165, 7²): model quartiles", 165, 7, [(165 - 0.674 * 7, 165 + 0.674 * 7, G)],
         [(165 - 0.674 * 7, "160.3", None), (165, "165", None), (165 + 0.674 * 7, "169.7", None)],
         "μ ± 0.674σ = 160.3 and 169.7", "cm")])


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5, fig6):
        fn()
