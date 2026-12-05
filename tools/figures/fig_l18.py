"""Lesson 18 figures: standardising, probabilities for X ~ N(mu, sigma^2)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *
from p5normal import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson18-standardising-normal")
P = lambda n: os.path.join(OUT, "l18-fig%d.png" % n)
B, O = BLUE, ORANGE


def multi(n, title, sub, panels):
    f = Fig(640, 2000)
    y = f.title(title, sub)
    b = y + 24
    for p in panels:
        b = npanel(f, b, *p[:7], **(p[7] if len(p) > 7 else {})) + 14
    fit_height(f, b - 14)
    f.save(P(n))


def zl(z):
    return "z = " + num(z)


def fig1():
    assert round(Phi(1.2), 4) == 0.8849
    f = Fig(640, 640)
    y = f.title("Standardising slides and stretches X onto the Z scale",
                "X ~ N(80, 5²): P(X < 86) is the same area as P(Z < 1.2). Blue numbers are z-values.")
    ticks = [(v, str(v), num((v - 80) / 5)) for v in (70, 75, 80, 85, 90)]
    b = npanel(f, y + 24, None, 80, 5, [(None, 86, B)], ticks, None, xlab="x (mm)", h=200, card=False,
               lines=[70, 75, 80, 85, 86, 90], notes=[(86, "x = 86, z = 1.2")])
    b = textcard(f, 20, b + 6, 600, None, "z counts how many standard deviations x is from the mean:\n"
                 "z = (86 − 80)/5 = 1.2, so P(X < 86) = Φ(1.2) = 0.8849", GREEN, body_color=NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    assert round(Phi(1.4), 4) == 0.9192 and round(Phi(1.6) - Phi(-1), 4) == 0.7865
    multi(2, "Worked Example 1: X ~ N(80, 5²)", "Blue numbers are the z-values", [
        ("(a) P(X < 86)", 80, 5, [(None, 86, B)], [(80, "80", None), (86, "86", zl(1.2))], "Φ(1.2) = 0.8849", "x"),
        ("(b) P(X > 73)", 80, 5, [(73, None, B)], [(73, "73", zl(-1.4)), (80, "80", None)], "Φ(1.4) = 0.9192", "x"),
        ("(c) P(75 < X < 88)", 80, 5, [(75, 88, B)], [(75, "75", zl(-1)), (80, "80", None), (88, "88", zl(1.6))],
         "0.9452 − 0.1587 = 0.7865", "x")])


def fig3():
    s = 3.24 ** 0.5
    assert abs(s - 1.8) < 1e-12 and round(1.6 / 1.8, 3) == 0.889 and round(-1.1 / 1.8, 3) == -0.611
    multi(3, "Worked Example 2: X ~ N(12.6, 3.24), so σ = 1.8", None, [
        ("(a) P(X < 14.2)", 12.6, 1.8, [(None, 14.2, B)], [(12.6, "12.6", None), (14.2, "14.2", zl(0.889))],
         "Φ(0.889) = 0.8131", "x"),
        ("(b) P(11.5 < X < 14.2)", 12.6, 1.8, [(11.5, 14.2, B)],
         [(11.5, "11.5", zl(-0.611)), (12.6, "12.6", None), (14.2, "14.2", zl(0.889))], "0.8131 − 0.2706 = 0.5425", "x")])


def fig4():
    assert round(15 / 12, 2) == 1.25 and round(10 / 12, 3) == 0.833
    multi(4, "Worked Example 3: apple masses X ~ N(150, 144)", "σ = √144 = 12", [
        ("(a) P(X > 165)", 150, 12, [(165, None, O)], [(150, "150", None), (165, "165", zl(1.25))],
         "1 − 0.8944 = 0.1056", "x (g)"),
        ("(c) P(140 < X < 160)", 150, 12, [(140, 160, B)],
         [(140, "140", zl(-0.833)), (150, "150", None), (160, "160", zl(0.833))], "2(0.7975) − 1 = 0.5950", "x (g)")])


def fig5():
    assert round(1 - Phi(0.5), 4) == 0.3085
    multi(5, "Worked Example 4: one normal probability becomes the p of a binomial", "Journey time T ~ N(28.4, 3.2²)", [
        ("P(T > 30) for one day", 28.4, 3.2, [(30, None, O)], [(28.4, "28.4", None), (30, "30", zl(0.5))],
         "p = 1 − 0.6915 = 0.3085", "t (min)")])


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5):
        fn()
