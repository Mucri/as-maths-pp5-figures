"""Lesson 2 figures: histograms."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson02-histograms")
P = lambda n: os.path.join(OUT, "l02-fig%d.png" % n)

PUZZLE = [(0, 10, 8), (10, 15, 14), (15, 20, 22), (20, 30, 24), (30, 50, 12)]      # Worked Example 2
PARCELS = [(0, 2, 6), (2, 3, 18), (3, 4, 22), (4, 6, 9), (6, 10, 2)]                # Worked Example 3 (fd)


def fig1():
    f = Fig(640, 900)
    y = f.title("Plot frequency density, not frequency", "The same 80 puzzle times drawn two ways")

    def panel(top, use_fd):
        col = GREEN if use_fd else RED
        head = "✔ Height = frequency density" if use_fd else "✘ Height = frequency (misleading)"
        f.text(320, top, head, 22, col)
        ymax, ticks = (5, [0, 1, 2, 3, 4, 5]) if use_fd else (25, [0, 5, 10, 15, 20, 25])
        a = Axes(f, (70, top + 60, 520, 230), (0, 50), (0, ymax))
        a.grid(ys=ticks[1:])
        for lo, hi, fr in PUZZLE:
            h = fr / (hi - lo) if use_fd else fr
            a.bar(lo, hi, h, col)
            f.text((a.X(lo) + a.X(hi)) / 2, a.Y(h) - 10, num(round(h, 2)), 20, col)
        a.xaxis([0, 10, 15, 20, 30, 50], "time, t (minutes)")
        a.yaxis(ticks, "frequency density" if use_fd else "frequency")
        return top + 60 + 230 + 60

    b = panel(y + 40, False)
    b = f.wrap(320, b + 20, "The wide 30–50 class looks the biggest, yet only 12 people are in it.", 600, 20, RED)
    b = panel(b + 56, True)
    b = f.wrap(320, b + 20, "Area = frequency: 20 × 0.6 = 12 people.", 600, 20, GREEN)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    f = Fig(640, 900)
    y = f.title("Class boundaries close the gaps", "Where a class really starts and ends depends on how the data were recorded")
    rows = [("Continuous, stated as 10 ≤ t < 15", 10, 15),
            ("Rounded to the nearest cm: 10–14", 9.5, 14.5),
            ("Discrete (whole numbers): 10–14", 9.5, 14.5),
            ("Age in completed years: 10–14", 10, 15)]
    yy = y + 50
    for lab, lo, hi in rows:
        f.text(20, yy, lab, 20, NAVY, "start")
        f.text(20, yy + 28, "boundaries %s and %s, width 5" % (num(lo), num(hi)), 20, GREEN, "start")
        a = Axes(f, (50, yy + 70, 540, 40), (8, 16.5), (0, 1))
        bx0, bx1 = a.X(lo), a.X(hi)
        f.rect(bx0, yy + 76, bx1 - bx0, 26, LIGHT[BLUE], BLUE, 2.5)
        f.text(bx0, yy + 66, num(lo), 20, ORANGE)
        f.text(bx1, yy + 66, num(hi), 20, ORANGE)
        ay = yy + 108
        f.line(a.X(8) - 6, ay, a.X(16.5), ay, GREY, 2)
        for t in range(8, 17):
            f.line(a.X(t), ay - 6, a.X(t), ay + 6, GREY, 2)
            f.text(a.X(t), ay + 28, str(t), 20, GREY)
        yy += 175
    b = f.wrap(320, yy - 10, "Width = upper boundary − lower boundary. An age runs up to, but not including, the next birthday.",
               600, 20, NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    tot = sum(fr for _, _, fr in PUZZLE)
    assert tot == 80
    f = Fig(640, 640)
    y = f.title("Drawing the histogram: height = frequency ÷ width", "80 people timed on a puzzle (Worked Example 2)")
    a = Axes(f, (70, y + 80, 520, 300), (0, 50), (0, 5))
    a.grid(ys=[1, 2, 3, 4, 5])
    for lo, hi, fr in PUZZLE:
        h = fr / (hi - lo)
        a.bar(lo, hi, h, ORANGE if (lo, hi) == (15, 20) else BLUE)
        f.text((a.X(lo) + a.X(hi)) / 2, a.Y(h) - 10, num(round(h, 2)), 20, NAVY)
    a.xaxis([0, 10, 15, 20, 30, 50], "time, t (minutes)")
    a.yaxis([0, 1, 2, 3, 4, 5], "frequency density (people per minute)")
    b = y + 80 + 300 + 60
    b = textcard(f, 20, b + 22, 600, "Check: total area = n",
                 "10(0.8) + 5(2.8) + 5(4.4) + 10(2.4) + 20(0.6)\n= 8 + 14 + 22 + 24 + 12 = 80 ✔\n"
                 "Modal class: 15 ≤ t < 20 (tallest bar, in orange)", BLUE)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    fr = [(lo, hi, fd * (hi - lo)) for lo, hi, fd in PARCELS]
    assert [x[2] for x in fr] == [12, 18, 22, 18, 8]
    shaded = 0.5 * 18 + 1 * 22 + 1 * 9
    assert shaded == 40
    f = Fig(640, 640)
    y = f.title("Reading back: frequency = area of the bar", "Parcel masses (Worked Example 3); shaded area: 2.5 ≤ m < 5")
    a = Axes(f, (70, y + 80, 520, 300), (0, 10), (0, 25))
    a.grid(ys=[5, 10, 15, 20, 25])
    for lo, hi, fd in PARCELS:
        a.bar(lo, hi, fd, BLUE)
    # shaded pieces
    for lo, hi, fd, lab in [(2.5, 3, 18, "9"), (3, 4, 22, "22"), (4, 5, 9, "9")]:
        f.rect(a.X(lo), a.Y(fd), a.X(hi) - a.X(lo), a.Y(0) - a.Y(fd), ORANGE, ORANGE, 2, opacity=0.45)
        f.text((a.X(lo) + a.X(hi)) / 2, a.Y(fd / 2) + 7, lab, 20, NAVY)
    for lo, hi, fd in PARCELS:
        f.text((a.X(lo) + a.X(hi)) / 2, a.Y(fd) - 10, num(fd), 20, BLUE)
    a.xaxis(list(range(0, 11)), "mass, m (kg)")
    a.yaxis([0, 5, 10, 15, 20, 25], "frequency density (parcels per kg)")
    b = y + 80 + 300 + 60
    b = textcard(f, 20, b + 22, 600, "Shaded area ≈ 40 parcels",
                 "0.5 × 18 + 1 × 22 + 1 × 9 = 9 + 22 + 9 = 40", ORANGE, head_color=ORANGE)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
