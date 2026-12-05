"""Lesson 4 figures: measures of central tendency."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson04-mean-median-mode")
P = lambda n: os.path.join(OUT, "l04-fig%d.png" % n)

EMAILS = [5, 6, 7, 8, 9, 10, 12, 12, 12, 15, 30]
GOALS = {0: 6, 1: 11, 2: 9, 3: 7, 4: 5, 5: 2}
PARCELS = [(0, 1, 7), (1, 2, 18), (2, 3, 16), (3, 5, 12), (5, 10, 7)]
SALARY = [24, 26, 26, 27, 29, 31, 33, 35, 140]


def fig1():
    f = Fig(640, 600)
    y = f.title("The median is at position (n + 1)/2 of the ORDERED list",
                "Emails received by 11 staff, then with the value 30 removed")

    def row(top, vals, hi, col, head, res):
        f.text(320, top, head, 20, NAVY)
        n = len(vals); w, g = 50, 6
        x0 = 320 - (n * w + (n - 1) * g) / 2
        for i, v in enumerate(vals):
            x = x0 + i * (w + g)
            on = (i + 1) in hi
            f.rect(x, top + 18, w, 50, LIGHT[col] if on else "#F7FAFC", col if on else "#A0AEC0", 3 if on else 1.5, rx=6)
            f.text(x + w / 2, top + 51, str(v), 22, col if on else INK, halo=False)
            f.text(x + w / 2, top + 94, str(i + 1), 20, GREY, halo=False)
        f.text(320, top + 130, res, 22, col)
        return top + 130

    b = row(y + 46, EMAILS, (6,), ORANGE, "n = 11: position (11 + 1)/2 = 6th", "median = 6th value = 10")
    b = row(b + 56, EMAILS[:-1], (5, 6), GREEN, "n = 10: position 5.5, halfway between 5th and 6th",
            "median = (9 + 10)/2 = 9.5")
    assert np.median(EMAILS) == 10 and np.median(EMAILS[:-1]) == 9.5
    assert round(np.mean(EMAILS), 2) == 11.45 and round(np.mean(EMAILS[:-1]), 1) == 9.6
    b = textcard(f, 20, b + 28, 600, None,
                 "Removing 30 moves the median only from 10 to 9.5, but moves the mean from 11.45 to 9.6.\n"
                 "(n + 1)/2 gives WHERE the median is, not its value.", NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    n = sum(GOALS.values()); sxf = sum(x * c for x, c in GOALS.items())
    assert (n, sxf) == (40, 80)
    f = Fig(640, 700)
    y = f.title("The mean is the balance point", "Goals scored in 40 matches: bar heights are the frequencies")
    a = Axes(f, (80, y + 80, 500, 290), (-0.6, 5.6), (0, 12))
    a.grid(ys=range(2, 13, 2))
    for x, c in GOALS.items():
        col = ORANGE if x == 1 else BLUE
        a.bar(x - 0.3, x + 0.3, c, col, fill=col, opacity=0.85)
        f.text(a.X(x), a.Y(c) - 10, str(c), 20, col)
    a.xaxis(range(6), "goals, x", label_dy=100)
    a.yaxis(range(0, 13, 2), "frequency")
    ty = a.Y(0) + 42
    f.polygon([(a.X(2), ty - 2), (a.X(2) - 14, ty + 22), (a.X(2) + 14, ty + 22)], RED)
    f.text(a.X(2) + 24, ty + 20, "mean = 80/40 = 2", 20, RED, "start")
    b = textcard(f, 20, a.Y(0) + 116, 600, None,
                 "Σf = 40, Σxf = 80, so x̄ = 2: the beam balances here.\n"
                 "Mode = 1 (tallest bar). Median = 20.5th value = 2.", NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    n = sum(c for *_, c in PARCELS)
    sfx = sum(c * (a + b) / 2 for a, b, c in PARCELS)
    mean = sfx / n
    med = 2 + (30 - 25) / 16
    assert n == 60 and sfx == 171 and round(mean, 2) == 2.85 and round(med, 2) == 2.31
    f = Fig(640, 800)
    y = f.title("Grouped data: each value is replaced by its mid-point",
                "Masses of 60 parcels (kg); numbers on bars are frequencies")
    ly = legend(f, 30, y + 42, [(RED, "estimated mean 2.85", "8,6"), (GREEN, "estimated median 2.31", "3,5")], maxw=590)
    ly = legend(f, 30, ly + 32, [(GREEN, "class mid-point", None)], kind="dot")
    a = Axes(f, (80, ly + 80, 510, 290), (0, 10), (0, 20))
    a.grid(ys=range(5, 21, 5))
    for lo, hi, c in PARCELS:
        col = ORANGE if lo == 1 else BLUE
        fd = c / (hi - lo)
        a.bar(lo, hi, fd, col)
        f.text((a.X(lo) + a.X(hi)) / 2, a.Y(fd) - 10, str(c), 20, col)
    a.vline(mean, 0, 13, RED, 3, "8,6")
    a.vline(med, 0, 13, GREEN, 3, "3,5")
    for lo, hi, c in PARCELS:
        a.dot((lo + hi) / 2, 0, GREEN, 6.5, mark=False)
    a.xaxis(range(11), "mass, m (kg)")
    a.yaxis(range(0, 21, 5), "frequency density")
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "Σfx = 7(0.5) + 18(1.5) + 16(2.5) + 12(4) + 7(7.5) = 171, so x̄ ≈ 171/60 = 2.85 kg.\n"
                 "The long right tail pulls the mean above the median.", NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    mean, med = sum(SALARY) / 9, sorted(SALARY)[4]
    assert sum(SALARY) == 371 and med == 29
    f = Fig(640, 600)
    y = f.title("One extreme value drags the mean, not the median",
                "Annual salaries of 9 employees ($ thousand); one stroke per person")
    a = Axes(f, (40, y + 140, 560, 60), (20, 150), (0, 1))
    f.line(a.X(med), a.Y(0), a.X(med), a.Y(1.6), GREEN, 3.5)
    f.line(a.X(mean), a.Y(0), a.X(mean), a.Y(1.6), RED, 3.5, "8,6")
    stack = {}
    for s in SALARY:                       # one stroke per salary, stacked when values repeat
        k = stack.get(s, 0); stack[s] = k + 1
        col = RED if s == 140 else BLUE
        f.line(a.X(s), a.Y(0) - 4 - 26 * k, a.X(s), a.Y(0) - 26 - 26 * k, col, 5)
    f.text(a.X(med) - 6, a.Y(1.6) - 40, "median", 20, GREEN, "end")
    f.text(a.X(med) - 6, a.Y(1.6) - 14, "= 29", 20, GREEN, "end")
    f.text(a.X(mean) + 6, a.Y(1.6) - 40, "mean = 371/9", 20, RED, "start")
    f.text(a.X(mean) + 6, a.Y(1.6) - 14, "= 41.2", 20, RED, "start")
    f.text(a.X(140), a.Y(0) - 40, "outlier", 20, RED)
    a.xaxis(range(20, 151, 20), "salary ($ thousand)", minor=range(30, 150, 20))
    b = textcard(f, 20, a.Y(0) + 96, 600, None,
                 "With the outlier: mean 41.2, median 29. Eight of the nine earn less than the mean.\n"
                 "Without it: mean 28.875, median 28.", NAVY)
    b = f.wrap(320, b + 34, "Use the median when there are outliers or strong skew.", 600, 20, GREEN)
    fit_height(f, b)
    f.save(P(4))


def gamma_pdf(x, k):
    with np.errstate(all="ignore"):
        return np.where(x > 0, x ** (k - 1) * np.exp(-x), 0.0)


def fig5():
    f = Fig(640, 900)
    y = f.title("Skew decides the order of mode, median and mean",
                "Curves computed from model distributions")
    ly = legend(f, 60, y + 42, [(ORANGE, "mode", None), (GREEN, "median", None), (RED, "mean", "8,6")], maxw=560)
    k = 2.6
    xs = np.linspace(0, 11, 1101)
    g = gamma_pdf(xs, k)
    cdf = np.cumsum(g); cdf /= cdf[-1]
    mode, mean, med = k - 1, k, float(np.interp(0.5, cdf, xs))
    assert mode < med < mean
    norm = lambda x: np.exp(-(x - 5.5) ** 2 / 2 / 1.6 ** 2)
    panels = [("Positive skew (tail to the right)", lambda x: gamma_pdf(x, k), (mode, med, mean), "mode < median < mean"),
              ("Symmetrical", norm, (5.5, 5.5, 5.5), "mode = median = mean"),
              ("Negative skew (tail to the left)", lambda x: gamma_pdf(11 - x, k), (11 - mode, 11 - med, 11 - mean),
               "mean < median < mode")]
    top = ly + 30
    for i, (head, fn, (mo, me, mn), order) in enumerate(panels):
        f.card(15, top, 610, 230, GREY)
        f.text(320, top + 34, head, 22, NAVY, halo=False)
        yy = fn(xs); ymax = yy.max()
        a = Axes(f, (40, top + 56, 560, 120), (0, 11), (0, ymax * 1.08))
        pts = [(a.X(x), a.Y(v)) for x, v in zip(xs, yy)]
        f.polygon(pts + [(a.X(11), a.Y(0)), (a.X(0), a.Y(0))], "#E2E8F0", 0.7)
        f.poly(pts, NAVY, 3)
        f.line(a.X(0), a.Y(0), a.X(11), a.Y(0), NAVY, 2.5)
        if i == 1:
            f.line(a.X(5.5), a.Y(0), a.X(5.5), a.Y(fn(5.5)), RED, 4)
        else:
            for v, col, d in [(mo, ORANGE, None), (me, GREEN, None), (mn, RED, "8,6")]:
                f.line(a.X(v), a.Y(0), a.X(v), a.Y(fn(v)), col, 4, d)
        f.text(320, top + 212, order, 22, NAVY, halo=False)
        top += 248
    b = f.wrap(320, top + 18, "The mean is pulled furthest towards the tail.", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(5))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5):
        fn()
