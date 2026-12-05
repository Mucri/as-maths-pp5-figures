"""Lesson 7 figures: coded totals, combining data sets, choosing a representation."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson07-coded-data-combining-sets")
P = lambda n: os.path.join(OUT, "l07-fig%d.png" % n)

BAGS = [995, 998, 1002, 1003, 1006]


def fig1():
    c = [x - 1000 for x in BAGS]
    assert sum(c) == 4 and sum(x * x for x in c) == 78
    m = 1000 + sum(c) / 5; var = 78 / 5 - (4 / 5) ** 2; s = var ** 0.5
    assert round(var, 2) == 14.96 and round(s, 2) == 3.87
    f = Fig(640, 700)
    y = f.title("Coding by subtracting a: the mean shifts, the spread does not",
                "Masses (g) of 5 bags, coded as x − 1000")
    rows = [("x (g)", BAGS, 992, BLUE, m, "mean = 1000.8"), ("x − 1000", c, -8, ORANGE, m - 1000, "mean = 0.8")]
    top = y + 40
    for i, (lab, v, lo, col, mean, mlab) in enumerate(rows):
        a = Axes(f, (40, 0, 550, 10), (lo, lo + 16), (0, 1))
        ay = top + 150 + i * 200
        f.text(40, ay - 120, lab, 22, col, "start")
        f.line(a.X(mean - s), ay - 92, a.X(mean + s), ay - 92, col, 3)
        f.line(a.X(mean - s), ay - 100, a.X(mean - s), ay - 84, col, 3)
        f.line(a.X(mean + s), ay - 100, a.X(mean + s), ay - 84, col, 3)
        f.text(a.X(mean + s) + 10, ay - 85, "sd = 3.87", 20, col, "start")
        f.line(a.X(mean), ay - 70, a.X(mean), ay, RED, 2.5, "6,5")
        f.text(a.X(mean) + 8, ay - 52, mlab, 20, RED, "start")
        for x in v:
            f.dot(a.X(x), ay - 16, col, 8, mark=False)
        ax = Axes(f, (40, ay - 10, 550, 10), (lo, lo + 16), (0, 1))
        ax.xaxis(range(lo, lo + 17, 2), None, minor=range(lo + 1, lo + 16, 2))
    b = textcard(f, 20, top + 400, 600, None,
                 "Σ(x − 1000) = 4, Σ(x − 1000)² = 78\nmean = 1000 + 4/5 = 1000.8 g\n"
                 "variance = 78/5 − 0.8² = 14.96 for both; sd = 3.87 g", NAVY)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    n1, m1, s1, n2, m2, s2 = 20, 165, 6, 25, 158, 5
    sx = n1 * m1 + n2 * m2; sx2 = n1 * (s1 ** 2 + m1 ** 2) + n2 * (s2 ** 2 + m2 ** 2)
    m = sx / 45; s = (sx2 / 45 - m * m) ** 0.5
    assert (sx, sx2) == (7250, 1169945) and round(m, 2) == 161.11 and round(s, 2) == 6.48
    f = Fig(640, 700)
    y = f.title("Combining two groups: add the totals",
                "Heights (cm): 20 boys (mean 165, sd 6) and 25 girls (mean 158, sd 5)")
    a = Axes(f, (40, 0, 550, 10), (145, 180), (0, 1))
    top = y + 40
    for i, (lab, mm, ss, col) in enumerate([("Boys (20)", m1, s1, BLUE), ("Girls (25)", m2, s2, ORANGE),
                                            ("All 45", m, s, GREEN)]):
        yc = top + 60 + i * 96
        f.text(40, yc - 34, lab, 22, col, "start")
        f.text(590, yc - 34, "%s ± %s" % (("%.2f" % mm) if i == 2 else mm, ("%.2f" % ss) if i == 2 else ss), 22, col, "end")
        f.rect(a.X(mm - ss), yc - 18, a.X(mm + ss) - a.X(mm - ss), 36, LIGHT[col], col, 2.5, rx=4)
        f.line(a.X(mm), yc - 18, a.X(mm), yc + 18, col, 4)
    ax = Axes(f, (40, top + 310, 550, 10), (145, 180), (0, 1))
    ax.xaxis(range(145, 181, 5), "height (cm)", minor=range(145, 181))
    b = textcard(f, 20, top + 410, 600, None,
                 "Box = mean ± 1 sd.\nΣx = 3300 + 3950 = 7250\nΣx² = 545 220 + 624 725 = 1 169 945\n"
                 "x̄ = 161.1; sd = 6.48, bigger than either group's because the means differ.", NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    sx = 15 * 24.6; sx2 = 15 * (3.2 ** 2 + 24.6 ** 2)
    assert round(sx, 6) == 369 and round(sx2, 6) == 9231
    nx, nx2 = sx - 31 + 13, sx2 - 31 ** 2 + 13 ** 2
    nm = nx / 15; nv = nx2 / 15 - nm ** 2
    assert round(nm, 6) == 23.4 and round(nv, 2) == 15.04 and round(nv ** 0.5, 2) == 3.88
    f = Fig(640, 900)
    y = f.title("Correcting a wrong value: repair the totals",
                "15 values, mean 24.6, sd 3.2. One value was recorded as 31 but should be 13")
    b = textcard(f, 60, y + 30, 520, "1. Recover the totals",
                 "Σx = 15 × 24.6 = 369\nΣx² = 15(3.2² + 24.6²) = 9231", BLUE)
    f.arrow(320, b + 6, 320, b + 44)
    b = textcard(f, 60, b + 52, 520, "2. Swap the value in BOTH totals",
                 "Σx = 369 − 31 + 13 = 351\nΣx² = 9231 − 31² + 13² = 8439", ORANGE)
    f.arrow(320, b + 6, 320, b + 44)
    b = textcard(f, 60, b + 52, 520, "3. Recalculate",
                 "mean = 351/15 = 23.4\nvariance = 8439/15 − 23.4² = 15.04\nsd = √15.04 = 3.88", GREEN)
    b = f.wrap(320, b + 38, "n stays 15. The sd rises from 3.2 to 3.88 because 13 is further from the mean than 31 was.",
               600, 20, NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    f = Fig(640, 900)
    y = f.title("Choosing a representation", "Start from the data you have")
    b = textcard(f, 120, y + 30, 400, "Is the data numerical?", "(If not: bar chart or pie chart)", NAVY)
    f.arrow(320, b + 6, 320, b + 40)
    b = textcard(f, 120, b + 46, 400, "Do you have the raw values, and is the data set small?", None, NAVY)
    f.arrow(220, b + 4, 165, b + 76, GREEN)
    f.arrow(420, b + 4, 475, b + 76, RED)
    f.text(15, b + 44, "yes (up to ~40)", 20, GREEN, "start")
    f.text(486, b + 44, "no / grouped", 20, RED, "start")
    top = b + 84
    l1 = textcard(f, 15, top, 300, "Stem-and-leaf", "keeps every value; exact median and quartiles", GREEN, h=150)
    r1 = textcard(f, 325, top, 300, "Histogram", "shows the shape; handles unequal classes", BLUE, h=150)
    f.arrow(165, l1 + 4, 165, l1 + 34, GREEN); f.arrow(475, r1 + 4, 475, r1 + 34, BLUE)
    l2 = textcard(f, 15, l1 + 40, 300, "Box-and-whisker", "five-number summary; best for comparing", ORANGE, h=150)
    textcard(f, 325, r1 + 40, 300, "Cumulative frequency", "estimates median, quartiles and proportions", NAVY, h=150)
    b = f.wrap(320, l2 + 40, "Comparing two sets? Box plots suit either branch.", 600, 20, GREY)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
