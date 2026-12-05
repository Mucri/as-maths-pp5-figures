"""Lesson 17 figures: the normal distribution and the standard normal table."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *
from p5normal import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson17-normal-distribution-tables")
P = lambda n: os.path.join(OUT, "l17-fig%d.png" % n)
B, O = BLUE, ORANGE


def multi(n, title, sub, panels):
    f = Fig(640, 2000)
    y = f.title(title, sub)
    b = y + 24
    for p in panels:
        b = npanel(f, b, *p) + 14
    fit_height(f, b - 14)
    f.save(P(n))


def fig1():
    edges = list(range(150, 191, 4))
    exp = [240 * (Phi((edges[i + 1] - 170) / 7) - Phi((edges[i] - 170) / 7)) for i in range(10)]
    fr = [round(e) for e in exp]
    assert fr == [2, 8, 20, 38, 52, 52, 38, 20, 8, 2]
    f = Fig(640, 700)
    y = f.title("As classes get narrower, a histogram approaches a smooth curve",
                "240 heights in 4 cm classes, with the curve N(170, 7²) scaled to the same area")
    a = Axes(f, (70, y + 80, 530, 280), (146, 194), (0, 14))
    a.grid(ys=range(2, 15, 2))
    for i in range(10):
        a.bar(edges[i], edges[i + 1], fr[i] / 4, BLUE, fill=LIGHT[BLUE], sw=1.5)
    xs = np.linspace(146, 194, 400)
    a.poly(xs, 240 * pdf(xs, 170, 7), ORANGE, 3.5)
    for i in (0, 1, 2, 3, 6, 7, 8, 9):
        f.text((a.X(edges[i]) + a.X(edges[i + 1])) / 2, a.Y(fr[i] / 4) - (34 if i in (3, 6) else 10), str(fr[i]), 20, NAVY)
    for xx in (168, 172):
        f.text(a.X(xx), a.Y(13) + 30, "52", 20, NAVY)
    a.xaxis(range(150, 191, 8), "height (cm)")
    a.yaxis(range(0, 15, 2), "frequency density")
    b = f.wrap(320, a.Y(0) + 100, "Symmetric, bell-shaped, peak at the mean: area under the curve now represents probability.",
               600, 20, GREEN)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    assert round(2 * Phi(1) - 1, 4) == 0.6827 and round(2 * Phi(2) - 1, 4) == 0.9545
    multi(2, "About 68% within 1 sd, 95% within 2 sd, 99.7% within 3 sd", None, [
        ("μ ± 1σ", 0, 1, [(-1, 1, B)], [(-1, "−1", None), (0, "0", None), (1, "1", None)],
         "2Φ(1) − 1 = 0.6826"),
        ("μ ± 2σ", 0, 1, [(-2, 2, B)], [(-2, "−2", None), (0, "0", None), (2, "2", None)],
         "2Φ(2) − 1 = 0.9544"),
        ("μ ± 3σ", 0, 1, [(-3, 3, B)], [(-3, "−3", None), (0, "0", None), (3, "3", None)],
         "about 0.997")])


def fig3():
    assert round(1 - Phi(1), 4) == 0.1587 and round(Phi(1) - 0.5, 4) == 0.3413
    multi(3, "Worked Example 1: symmetry gives answers without the full table", None, [
        ("(b) P(Z > 1)", 0, 1, [(1, None, O)], [(0, "0", None), (1, "1", None)], "= 1 − 0.8413 = 0.1587"),
        ("(c) P(0 < Z < 1)", 0, 1, [(0, 1, B)], [(0, "0", None), (1, "1", None)], "= 0.8413 − 0.5 = 0.3413")])


def fig4():
    assert round(Phi(1.5), 4) == 0.9332 and round(1 - Phi(0.84), 4) == 0.2005 and round(Phi(1.234), 4) == 0.8914
    multi(4, "Worked Example 2: Φ(z) is the area to the LEFT of z", None, [
        ("(a) P(Z < 1.5)", 0, 1, [(None, 1.5, B)], [(0, "0", None), (1.5, "1.5", None)], "= 0.9332"),
        ("(b) P(Z > 0.84)", 0, 1, [(0.84, None, O)], [(0, "0", None), (0.84, "0.84", None)], "= 1 − 0.7995 = 0.2005"),
        ("(c) P(Z ≤ 1.234)", 0, 1, [(None, 1.234, B)], [(0, "0", None), (1.234, "1.234", None)], "= 0.8914")])


def fig5():
    assert round(1 - Phi(0.56), 4) == 0.2877 and round(Phi(1.2), 4) == 0.8849
    assert round(Phi(1.3) - (1 - Phi(0.5)), 4) == 0.5947 and round(2 * Phi(1.96) - 1, 3) == 0.950
    multi(5, "Worked Example 3: use symmetry, Φ(−z) = 1 − Φ(z)", None, [
        ("(a) P(Z < −0.56): blue area = orange area", 0, 1, [(None, -0.56, B), (0.56, None, O)],
         [(-0.56, "−0.56", None), (0, "0", None), (0.56, "0.56", None)], "= 1 − 0.7123 = 0.2877"),
        ("(b) P(Z > −1.2)", 0, 1, [(-1.2, None, B)], [(-1.2, "−1.2", None), (0, "0", None)],
         "= Φ(1.2) = 0.8849"),
        ("(c) P(−0.5 < Z < 1.3)", 0, 1, [(-0.5, 1.3, B)], [(-0.5, "−0.5", None), (0, "0", None), (1.3, "1.3", None)],
         "= 0.9032 − 0.3085 = 0.5947"),
        ("(d) P(−1.96 < Z < 1.96)", 0, 1, [(-1.96, 1.96, B)],
         [(-1.96, "−1.96", None), (0, "0", None), (1.96, "1.96", None)], "= 2(0.9750) − 1 = 0.9500")])


def fig6():
    assert round(invPhi(0.9), 3) == 1.282 and round(invPhi(0.975), 2) == 1.96 and round(invPhi(0.3), 3) == -0.524
    multi(6, "Worked Example 4: work backwards from an area to z", None, [
        ("(a) area 0.9 to the left", 0, 1, [(None, 1.282, B)], [(0, "0", None), (1.282, "1.282", None)], "z = 1.282"),
        ("(b) area 0.025 to the right", 0, 1, [(1.96, None, O)], [(0, "0", None), (1.96, "1.960", None)], "z = 1.960"),
        ("(c) area 0.3 to the left: z is negative", 0, 1, [(None, -0.524, B)], [(-0.524, "−0.524", None), (0, "0", None)],
         "z = −0.524"),
        ("(d) central area 0.8", 0, 1, [(-1.282, 1.282, B)],
         [(-1.282, "−1.282", None), (0, "0", None), (1.282, "1.282", None)], "a = 1.282")])


def fig7():
    assert round(invPhi(0.88), 3) == 1.175
    multi(7, "Worked Example 5: a non-critical value", "Use the ADD columns of the table in reverse", [
        ("P(Z > z) = 0.12", 0, 1, [(1.175, None, O)], [(0, "0", None), (1.175, "1.175", None)],
         "Φ(z) = 0.88, so z = 1.175")])


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5, fig6, fig7):
        fn()
