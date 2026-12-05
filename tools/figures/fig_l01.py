"""Lesson 1 figures: data types and stem-and-leaf diagrams."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson01-stem-and-leaf-diagrams")
P = lambda n: os.path.join(OUT, "l01-fig%d.png" % n)

APPLES = [102, 105, 108, 111, 113, 113, 116, 118, 120, 121, 124, 124, 127, 129, 132, 135, 138, 141, 147]
COMMUTE = [31, 33, 34, 35, 36, 36, 37, 38, 39, 41, 41, 42, 42, 43, 44, 45, 47, 48, 51, 56]
SWIM = [48, 52, 53, 55, 56, 58, 58, 60, 61, 61, 63, 64, 66, 68, 72]
OFFICE = [59, 62, 65, 66, 68, 70, 71, 72, 72, 74, 75, 77, 79, 83, 88]


def quart(v):
    """Median and quartiles by the (n + 1)/2 rule used in the lessons (n odd: median left out of both halves)."""
    v = sorted(v); n = len(v)
    def med(a):
        k = len(a)
        return a[k // 2] if k % 2 else (a[k // 2 - 1] + a[k // 2]) / 2
    lo, hi = v[: n // 2], v[(n + 1) // 2:]
    return med(lo), med(v), med(hi)


def stems(v, width=10):
    d = {}
    for x in sorted(v):
        d.setdefault(x // width, []).append(x % 10)
    return d


def fig1():
    f = Fig(640, 700)
    y = f.title("Every variable is either qualitative or quantitative")
    top = y + 26
    textcard(f, 200, top, 240, "Data (a variable)", "What was recorded?", NAVY)
    yb = top + 140
    b1 = textcard(f, 15, yb, 295, "QUALITATIVE", "Words or labels, e.g. eye colour, blood group, make of phone", ORANGE, h=150)
    b2 = textcard(f, 330, yb, 295, "QUANTITATIVE", "Numbers: you can order them and do arithmetic with them", BLUE, h=150)
    f.arrow(300, top + 82, 162, yb - 4)
    f.arrow(340, top + 82, 478, yb - 4)
    yc = b2 + 70
    c1 = textcard(f, 15, yc, 295, "DISCRETE", "Counted: separate values only, e.g. goals scored, shoe size, number of siblings", GREEN, h=150)
    textcard(f, 330, yc, 295, "CONTINUOUS", "Measured: any value in a range, e.g. mass, time, length, temperature", GREEN, h=150)
    f.arrow(430, b2 + 2, 200, yc - 4)
    f.arrow(500, b2 + 2, 478, yc - 4)
    y = f.wrap(320, c1 + 40, "Continuous data are rounded when recorded, but they are still continuous.", 600, 20, RED)
    y = f.wrap(320, y + 32, "Stem-and-leaf diagrams need quantitative data.", 600, 20, GREY)
    fit_height(f, y)
    f.save(P(1))


def fig2():
    q1, m, q3 = quart(APPLES)
    assert (q1, m, q3) == (113, 121, 132)
    f = Fig(640, 600)
    y = f.title("Reading the median and quartiles off the diagram",
                "Masses of 19 apples (g), leaves in order along each row")
    y0 = y + 50
    f.text(48, y0, "Stem", 20, NAVY); f.text(150, y0, "Leaf", 20, NAVY, "start")
    rows = stems(APPLES)
    pos = 0
    ry = y0 + 46
    colours = {q1: BLUE, m: RED, q3: GREEN}
    done = set()
    for s in sorted(rows):
        f.text(48, ry, str(s), 24, NAVY)
        for k, leaf in enumerate(rows[s]):
            pos += 1
            x = 120 + k * 40
            val = s * 10 + leaf
            f.text(x, ry, str(leaf), 24, INK)
            f.text(x, ry + 34, str(pos), 20, GREY)
            if val in colours and val not in done and pos in (5, 10, 15):
                f.circle(x, ry - 8, 18, colours[val]); done.add(val)
        ry += 72
    f.line(80, y0 + 16, 80, ry - 34, NAVY, 3)
    # information panel
    px = 372
    textcard(f, px, y0 - 20, 255, None,
             "n = 19\nMedian = 10th = 121 g\nQ₁ = 5th = 113 g\nQ₃ = 15th = 132 g\n"
             "IQR = 132 − 113 = 19 g\nRange = 147 − 102\n= 45 g", GREY, align="start")
    # colour the three result lines by over-drawing a small legend of circles under the card
    ly = ry + 8
    legend(f, 40, ly, [(BLUE, "Q₁", None), (RED, "median", None), (GREEN, "Q₃", None)], kind="dot")
    y = textcard(f, 40, ly + 26, 560, None, "Key: 12 | 4 means 124 g.  Grey numbers give each value's position in order.", ORANGE)
    fit_height(f, y)
    f.save(P(2))


def fig3():
    f = Fig(640, 900)
    y = f.title("Splitting each stem in two shows the shape", "The same 20 commuting times (minutes), drawn two ways")

    def panel(top, head, rows, color, note, labels=None):
        n = len(rows)
        h = 56 + n * 42 + 64
        f.card(15, top, 610, h, color)
        f.text(320, top + 34, head, 22, color, halo=False)
        ry = top + 80
        for i, (stem, leaves) in enumerate(rows):
            f.text(60, ry, str(stem), 22, NAVY, halo=False)
            if labels:
                f.text(118, ry, labels[i], 20, GREY, halo=False)
            for k, lf in enumerate(leaves):
                f.text(200 + k * 36 if labels else 130 + k * 36, ry, str(lf), 22, INK, halo=False)
            ry += 42
        xl = 165 if labels else 95
        f.line(xl, top + 56, xl, ry - 26, NAVY, 3)
        f.wrap(320, ry + 10, note, 580, 20, color)
        return top + h

    d = stems(COMMUTE)
    ordinary = [(s, d[s]) for s in sorted(d)]
    b = panel(y + 24, "Ordinary stems (width 10)", ordinary, RED,
              "Only 3 rows: the data look like one lump.")
    split, labs = [], []
    for s in sorted(d):
        split.append((s, [l for l in d[s] if l <= 4])); labs.append("(0–4)")
        split.append((s, [l for l in d[s] if l >= 5])); labs.append("(5–9)")
    b = panel(b + 18, "Split stems (width 5)", split, GREEN,
              "6 rows: a clear peak at 35–44 minutes.", labs)
    y = textcard(f, 15, b + 18, 610, "Key: 4 | 2 means 42 minutes",
                 "In the split diagram the first 4 holds leaves 0–4 and the second 4 holds leaves 5–9.", ORANGE)
    fit_height(f, y)
    f.save(P(3))


def fig4():
    sq = quart(SWIM); oq = quart(OFFICE)
    assert sq == (55, 60, 64) and oq == (66, 72, 77)
    f = Fig(640, 900)
    y = f.title("A back-to-back diagram shares one stem",
                "Pulse rates (bpm): 15 swimmers, 15 office workers")
    y0 = y + 48
    cx = 320
    f.text(cx - 50, y0, "Swimmers", 22, BLUE, "end")
    f.text(cx, y0, "Stem", 20, NAVY)
    f.text(cx + 50, y0, "Office", 22, ORANGE, "start")
    sd, od = stems(SWIM), stems(OFFICE)
    ry = y0 + 46
    colmap = {0: BLUE, 1: RED, 2: GREEN}
    for s in range(4, 9):
        f.text(cx, ry, str(s), 24, NAVY)
        for k, lf in enumerate(sd.get(s, [])):
            x = cx - 56 - k * 33
            f.text(x, ry, str(lf), 24, INK)
        for k, lf in enumerate(od.get(s, [])):
            f.text(cx + 56 + k * 33, ry, str(lf), 24, INK)
        ry += 54
    # circle the quartile leaves (by position in the ordered list: 4th, 8th, 12th)
    def ring(data, side):
        v = sorted(data)
        for qi, p in enumerate((3, 7, 11)):
            s, lf = v[p] // 10, v[p] % 10
            row = [x for x in v if x // 10 == s]
            k = p - v.index(row[0])   # position of the leaf within its row
            x = cx + side * (56 + k * 33)
            yy = y0 + 46 + (s - 4) * 54 - 8
            f.circle(x, yy, 17, colmap[qi])
    ring(SWIM, -1); ring(OFFICE, +1)
    f.line(cx - 30, y0 + 16, cx - 30, ry - 30, NAVY, 3)
    f.line(cx + 30, y0 + 16, cx + 30, ry - 30, NAVY, 3)
    ly = ry + 4
    legend(f, 150, ly, [(BLUE, "Q₁", None), (RED, "median", None), (GREEN, "Q₃", None)], kind="dot")
    b = textcard(f, 15, ly + 22, 610, None, "Key: 8 | 5 | 2 means 58 bpm for a swimmer and 52 bpm for an office worker", ORANGE)
    b1 = textcard(f, 15, b + 16, 300, "Swimmers", "median = 60\nQ₁ = 55, Q₃ = 64\nIQR = 64 − 55 = 9", BLUE)
    textcard(f, 325, b + 16, 300, "Office workers", "median = 72\nQ₁ = 66, Q₃ = 77\nIQR = 77 − 66 = 11", ORANGE)
    fit_height(f, b1)
    f.save(P(4))


def fig5():
    f = Fig(640, 700)
    y = f.title("A stem-and-leaf diagram is a bar chart on its side",
                "The 19 apple masses (g) from Worked Example 2")
    top = y + 26
    d = stems(APPLES)
    h = 60 + 5 * 52 + 40
    f.card(15, top, 300, h, GREEN)
    f.wrap(165, top + 32, "Stem-and-leaf: values kept", 280, 20, GREEN, halo=False)
    f.card(325, top, 300, h, BLUE)
    f.wrap(475, top + 32, "Grouped: values lost", 280, 20, BLUE, halo=False)
    ry = top + 92
    for i, s in enumerate(sorted(d)):
        f.text(50, ry, str(s), 22, NAVY, halo=False)
        for k, lf in enumerate(d[s]):
            f.text(96 + k * 34, ry, str(lf), 22, INK, halo=False)
        cnt = len(d[s])
        f.text(420, ry, "%d–%d" % (s * 10, s * 10 + 9), 20, INK, "end", halo=False)
        f.rect(432, ry - 22, cnt * 24, 28, BLUE, BLUE, 1)
        f.text(432 + cnt * 24 + 8, ry, str(cnt), 20, NAVY, "start", halo=False)
        ry += 52
    f.line(76, top + 60, 76, ry - 30, NAVY, 3)
    f.text(165, top + h - 18, "Key: 12 | 4 means 124 g", 20, ORANGE, halo=False)
    f.text(475, top + h - 18, "class (g) and frequency", 20, GREY, halo=False)
    y = f.wrap(320, top + h + 36, "Each row of leaves is as long as its bar. Only the stem-and-leaf diagram "
               "lets you read the exact median (121 g).", 600, 20, NAVY)
    fit_height(f, y)
    f.save(P(5))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4, fig5):
        fn()
