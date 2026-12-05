"""Lesson 20 figures: the normal approximation to the binomial (bars = exact binomial, curve = normal pdf)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *
from p5normal import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson20-normal-approximation-binomial")
P = lambda n: os.path.join(OUT, "l20-fig%d.png" % n)


def chart(n, title, sub, N, p, xr, xticks, outline=(), area=None, bounds=(), note=None, h=300, ymax=None):
    mu, var = N * p, N * p * (1 - p)
    sd = var ** 0.5
    ps = binom_pmf(N, p)
    f = Fig(640, 900)
    y = f.title(title, sub)
    top = y + 70 if bounds else y + 40
    ymax = ymax or max(max(ps), pdf(mu, mu, sd)) * 1.1
    a = Axes(f, (40, top, 550, h), xr, (0, ymax))
    lo, hi = xr
    # orange normal area first, so the bars and curve sit on top of it
    if area:
        xa = np.linspace(max(area[0], lo), min(area[1], hi), 300)
        pts = [(a.X(x), a.Y(pdf(x, mu, sd))) for x in xa]
        f.polygon(pts + [(a.X(xa[-1]), a.Y(0)), (a.X(xa[0]), a.Y(0))], ORANGE, 0.55)
    for r, pr in enumerate(ps):
        if lo <= r - 0.5 and r + 0.5 <= hi:
            ol = r in outline
            f.rect(a.X(r - 0.5), a.Y(pr), a.X(r + 0.5) - a.X(r - 0.5), a.Y(0) - a.Y(pr), "#E2E8F0" if not ol else "none",
                   BLUE if ol else "#A0AEC0", 3 if ol else 1.2, opacity=None if ol else 0.6)
    xs = np.linspace(lo, hi, 600)
    a.poly(xs, pdf(xs, mu, sd), NAVY, 3)
    close = len(bounds) == 2 and a.X(bounds[1]) - a.X(bounds[0]) < 70
    for i, bx in enumerate(bounds):
        f.line(a.X(bx), top - 30, a.X(bx), a.Y(0), RED, 2.5, "6,5")
        if close:
            f.text(a.X(bx) + (-6 if i == 0 else 6), top - 40, num(bx), 20, RED, "end" if i == 0 else "start")
        else:
            f.text(a.X(bx), top - 40, num(bx), 20, RED)
    a.xaxis(xticks, None)
    b = f.wrap(320, a.Y(0) + 62, "x (bars: B(%g, %g); curve: N(%g, %g))" % (N, p, mu, round(var, 2)), 600, 20, NAVY)
    if note:
        b = f.wrap(320, b + 34, note, 600, 20, GREEN)
    fit_height(f, b)
    f.save(P(n))
    return mu, var


def fig1():
    mu, var = 24, 14.4
    assert abs(60 * 0.4 - mu) < 1e-12 and abs(60 * 0.4 * 0.6 - var) < 1e-9
    chart(1, "For large n, the binomial bars hug a normal curve",
          "X ~ B(60, 0.4): np = 24, npq = 14.4; the curve is N(24, 14.4)", 60, 0.4, (9.5, 38.5), range(10, 39, 4),
          note="Each bar has width 1, so its area equals its height: a probability.")


def fig2():
    assert 20 * 0.1 == 2 and abs(20 * 0.1 * 0.9 - 1.8) < 1e-12
    chart(2, "When np is small the binomial is skewed and the curve fits badly",
          "X ~ B(20, 0.1): np = 2, so the condition np > 5 fails", 20, 0.1, (-3.5, 10.5), range(-2, 11, 2),
          area=(-3.5, -0.5), note="The orange area lies below x = −0.5, where no binomial value exists.")


def fig3():
    chart(3, "Worked Example 1: P(X ≤ 20) includes the whole bar at 20, so go to 20.5",
          "Blue-outlined bars: x = 0 to 20. Orange area: Y < 20.5 under N(24, 14.4)", 60, 0.4, (9.5, 38.5),
          range(10, 39, 4), outline=range(0, 21), area=(-1e9, 20.5), bounds=[20.5])


def fig4():
    chart(4, "Worked Example 2(a): P(X > 30) starts at the bar for 31, so from 30.5", None, 60, 0.4, (9.5, 38.5),
          range(10, 39, 4), outline=range(31, 61), area=(30.5, 1e9), bounds=[30.5])


def fig5():
    chart(5, "Worked Example 2(b): one value, X = 24, becomes the interval 23.5 < Y < 24.5", None, 60, 0.4,
          (9.5, 38.5), range(10, 39, 4), outline=[24], area=(23.5, 24.5), bounds=[23.5, 24.5])


def fig6():
    chart(6, "Worked Example 3: P(20 ≤ X < 28) = P(19.5 < Y < 27.5)",
          "20 is included (go out to 19.5); 28 is excluded, so the last bar is 27 (go to 27.5)", 60, 0.4, (9.5, 38.5),
          range(10, 39, 4), outline=range(20, 28), area=(19.5, 27.5), bounds=[19.5, 27.5])


def fig7():
    assert abs(200 * 0.85 - 170) < 1e-9 and abs(200 * 0.85 * 0.15 - 25.5) < 1e-9
    chart(7, "Worked Example 4: at least 175 seeds germinate, so Y > 174.5",
          "X ~ B(200, 0.85) approximated by N(170, 25.5)", 200, 0.85, (151.5, 188.5), range(152, 189, 6),
          outline=range(175, 201), area=(174.5, 1e9), bounds=[174.5])


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5, fig6, fig7):
        fn()
