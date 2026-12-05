"""Lesson 15 figures: the binomial distribution."""
import os, sys
from math import comb
from itertools import product
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p5fig import *
from fig_l14 import pchart

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "p5-lesson15-binomial-distribution")
P = lambda n: os.path.join(OUT, "l15-fig%d.png" % n)
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def binom(n, p):
    return [comb(n, r) * p ** r * (1 - p) ** (n - r) for r in range(n + 1)]


def vtable(f, x, top, rows, head=("r", "P(X = r)"), colw=(50, 150), rh=32, hl=()):
    """A narrow two-column table of values, used beside charts that have too many bars to label."""
    f.rect(x, top, sum(colw), rh, NAVY, NAVY, 1)
    f.text(x + colw[0] / 2, top + 23, head[0], 20, "#ffffff", halo=False)
    f.text(x + colw[0] + colw[1] / 2, top + 23, head[1], 20, "#ffffff", halo=False)
    for i, (a, b) in enumerate(rows):
        yy = top + rh * (i + 1)
        c = hl[i] if hl else None
        f.rect(x, yy, sum(colw), rh, LIGHT.get(c, "#ffffff") if c else ("#F7FAFC" if i % 2 else "#ffffff"), "#E2E8F0", 1)
        f.text(x + colw[0] / 2, yy + 23, a, 20, c or INK, halo=False)
        f.text(x + colw[0] + colw[1] / 2, yy + 23, b, 20, c or INK, halo=False)
    return top + rh * (len(rows) + 1)


def fig1():
    p = 0.3
    seqs = ["".join(s) for s in product("SF", repeat=3)]
    pr = {s: p ** s.count("S") * (1 - p) ** s.count("F") for s in seqs}
    P2 = sum(v for s, v in pr.items() if s.count("S") == 2)
    assert round(P2, 3) == 0.189 and abs(sum(pr.values()) - 1) < 1e-12
    f = Fig(640, 900)
    y = f.title("Where ⁿCᵣ comes from: count the orders",
                "Three trials, P(S) = 0.3, P(F) = 0.7: all 8 sequences, grouped by the number of successes r")
    cols = [GREY, BLUE, ORANGE, GREEN]
    top = y + 30
    for r in range(4):
        cx, cy = 15 + (r % 2) * 310, top + (r // 2) * 300
        group = sorted([s for s in seqs if s.count("S") == r], reverse=True)
        f.card(cx, cy, 300, 284, cols[r])
        f.text(cx + 150, cy + 34, "r = %d" % r, 22, NAVY, halo=False)
        for i, s in enumerate(group):
            yy = cy + 74 + i * 46
            for j, ch in enumerate(s):
                c = RED if ch == "S" else "#A0AEC0"
                f.add('<circle cx="%.1f" cy="%.1f" r="16" fill="%s"/>' % (cx + 40 + j * 38, yy, c))
                f.text(cx + 40 + j * 38, yy + 7, ch, 20, "#ffffff", halo=False, check=False)
            f.text(cx + 280, yy + 7, "%.3f" % pr[s], 20, INK, "end", halo=False)
        n = len(group)
        f.text(cx + 150, cy + 226, "%d order%s = ³C%s" % (n, "" if n == 1 else "s", str(r).translate(SUB)),
               20, NAVY, halo=False)
        tot = sum(pr[s] for s in group)
        f.text(cx + 150, cy + 258, "P(X = %d) = %.3f" % (r, tot), 20, RED, halo=False)
    b = f.wrap(320, top + 600 + 30, "Every sequence with r successes has the same probability 0.3ʳ × 0.7³⁻ʳ, so "
               "P(X = r) = (number of orders) × (probability of one order).", 600, 20, NAVY)
    b = f.wrap(320, b + 32, "Total: 0.343 + 0.441 + 0.189 + 0.027 = 1", 600, 20, GREEN)
    fit_height(f, b)
    f.save(P(1))


def fig2():
    ps = binom(8, 0.3)
    assert abs(sum(ps) - 1) < 1e-12 and round(ps[2], 4) == 0.2965
    f = Fig(640, 700)
    y = f.title("X ~ B(8, 0.3): every bar from the formula",
                "P(X = r) = ⁸Cᵣ (0.3)ʳ (0.7)⁸⁻ʳ; the bar for r = 2 (orange) is Worked Example 2")
    cols = [ORANGE if r == 2 else BLUE for r in range(9)]
    a = pchart(f, y + 80, list(range(9)), ps, [None] * 9, cols, 0.32, [0, 0.1, 0.2, 0.3], "r (number of successes)",
               x0=80, w=330, ylab="P(X = r)", bw=0.33)
    rows = [(str(r), "%.4f" % v if v >= 0.001 else "%.5f" % v) for r, v in enumerate(ps)]
    vtable(f, 430, y + 50, rows, colw=(50, 140), hl=[ORANGE if r == 2 else None for r in range(9)])
    b = f.wrap(320, a.Y(0) + 110, "The nine probabilities add to 1. The peak is at r = 2, close to np = 2.4.", 600, 20, NAVY)
    fit_height(f, b)
    f.save(P(2))


def fig3():
    ps = binom(10, 0.25)
    le2 = sum(ps[:3])
    assert round(le2, 4) == 0.5256 and round(1 - le2, 4) == 0.4744
    f = Fig(640, 700)
    y = f.title("“At least 3” is quicker as 1 minus “at most 2”",
                "X ~ B(10, 0.25): blue bars r = 0, 1, 2 (three terms); orange bars r = 3 to 10 (eight terms)")
    cols = [BLUE if r <= 2 else ORANGE for r in range(11)]
    labs = ["%.3f" % ps[r] if r <= 2 else None for r in range(11)]
    a = pchart(f, y + 80, list(range(11)), ps, labs, cols, 0.32, [0, 0.1, 0.2, 0.3], "r (number of correct guesses)",
               ylab="P(X = r)", bw=0.36, pad=1.0)
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "P(X ≤ 2) = 0.0563 + 0.1877 + 0.2816 = 0.5256\nP(X ≥ 3) = 1 − 0.5256 = 0.4744", ORANGE,
                 body_color=NAVY)
    fit_height(f, b)
    f.save(P(3))


def fig4():
    ns = list(range(14, 23))
    q = [0.85 ** n for n in ns]
    first = next(n for n in ns if 0.85 ** n < 0.05)
    assert first == 19 and round(0.85 ** 18, 4) == 0.0536 and round(0.85 ** 19, 4) == 0.0456
    f = Fig(640, 760)
    y = f.title("Finding the least n: P(no success) = 0.85ⁿ",
                "P(at least one success) = 1 − 0.85ⁿ > 0.95 exactly when 0.85ⁿ < 0.05")
    cols = [GREEN if n >= 19 else "#A0AEC0" for n in ns]
    a = pchart(f, y + 80, ns, q, [None] * 9, cols, 0.11, [0, 0.025, 0.05, 0.075, 0.1], "n (number of trials)",
               x0=90, w=330, ylab="P(X = 0)", bw=0.34, yfmt=lambda t: "%.3f" % t if t else "0")
    f.line(a.X(13.4), a.Y(0.05), a.X(22.6), a.Y(0.05), RED, 2.5, "8,6")
    rows = [(str(n), "%.4f" % v) for n, v in zip(ns, q)]
    vtable(f, 440, y + 50, rows, head=("n", "0.85ⁿ"), colw=(50, 130),
           hl=[GREEN if n >= 19 else None for n in ns])
    b = textcard(f, 20, a.Y(0) + 90, 600, None,
                 "Red line: 0.05\nn = 18: 0.0536 is too big\nn = 19: 0.0456 < 0.05, so P(at least one) = 0.9544\n"
                 "The least number of trials is 19.", GREEN, body_color=NAVY)
    fit_height(f, b)
    f.save(P(4))


if __name__ == "__main__":
    for fn in (fig1, fig2, fig3, fig4):
        fn()
