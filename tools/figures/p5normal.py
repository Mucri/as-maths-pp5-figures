"""Helpers for the normal-distribution sketches (Lessons 17-20). Curves are drawn from the normal pdf."""
import math
from p5fig import *

Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))


def pdf(x, mu=0.0, sd=1.0):
    return np.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))


def invPhi(p):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        m = (lo + hi) / 2
        if Phi(m) < p: lo = m
        else: hi = m
    return (lo + hi) / 2


def npanel(f, top, title, mu, sd, shades, ticks, result, xlab="z", span=3.6, h=150, res_color=GREEN,
           x0=40, w=None, card=True, lines=None, notes=()):
    """One normal sketch. shades = [(a, b, colour)] in x units (None = infinite tail);
    ticks = [(x, label, sublabel or None)]; lines = x positions for red dashed boundaries
    (default: every finite shade edge). Tick labels are staggered automatically so they never overlap.
    Returns the bottom y of the panel."""
    w = w or (600 - x0 - 30 - tw(xlab, 20))
    nsub = any(t[2] for t in ticks)
    row_h = 50 if nsub else 26
    a0 = Axes(f, (x0, 0, w, 10), (mu - span * sd, mu + span * sd), (0, 1))
    layout = place_ticks(a0, ticks, mu)
    lab_rows = 1 + max([r for _, r in layout] + [0])
    ph = 40 + h + 14 + row_h * lab_rows + 40
    if card:
        f.card(15, top, 610, ph + 6, GREY)
    if title:
        f.text(320, top + 30, title, 20, NAVY, halo=False)
    a = Axes(f, (x0, top + 44, w, h), (mu - span * sd, mu + span * sd), (0, pdf(mu, mu, sd) * 1.12))
    xs = np.linspace(mu - span * sd, mu + span * sd, 600)
    for lo, hi, col in shades:
        lo = mu - span * sd if lo is None else lo
        hi = mu + span * sd if hi is None else hi
        seg = np.linspace(lo, hi, 300)
        pts = [(a.X(x), a.Y(pdf(x, mu, sd))) for x in seg]
        f.polygon(pts + [(a.X(hi), a.Y(0)), (a.X(lo), a.Y(0))], col, 0.5)
    if lines is None:
        lines = sorted(set(e for lo, hi, _ in shades for e in (lo, hi) if e is not None))
    for x in lines:
        f.line(a.X(x), a.Y(pdf(x, mu, sd)), a.X(x), a.Y(0), RED, 2.5, "6,5")
    f.poly([(a.X(x), a.Y(pdf(x, mu, sd))) for x in xs], NAVY, 3)
    ay = a.Y(0)
    f.line(a.X(mu - span * sd), ay, a.X(mu + span * sd) + 10, ay, NAVY, 2.5)
    f.polygon([(a.X(mu + span * sd) + 20, ay), (a.X(mu + span * sd) + 8, ay - 6), (a.X(mu + span * sd) + 8, ay + 6)], NAVY)
    f.text(a.X(mu + span * sd) + 26, ay + 7, xlab, 20, NAVY, "start")
    for (x, lab, sub), row in layout:
        X = a.X(x)
        f.line(X, ay, X, ay + 7 + row * row_h, NAVY if row == 0 else "#A0AEC0", 2)
        ty = ay + 28 + row * row_h
        f.text(X, ty, lab, 20, INK)
        if sub:
            f.text(X, ty + 24, sub, 20, BLUE)
    for x, txt in notes:
        f.text(a.X(x) + 10, a.Y(pdf(x, mu, sd)) - 10, txt, 20, RED, "start")
    if result:
        f.text(320, top + ph - 10, result, 20, res_color, halo=False)
    return top + ph + 6


def place_ticks(a, ticks, mu):
    """Stagger tick labels over two rows so they never overlap. The label at the mean (no z-value) is
    left out if it does not fit, because the mean is always named in the panel title or caption."""
    rows = [[], []]
    out = []
    def span(t):
        x, lab, sub = t
        wd = max(tw(lab, 20), tw(sub, 20) if sub else 0)
        return a.X(x) - wd / 2 - 6, a.X(x) + wd / 2 + 6
    def free(r, t):
        lo, hi = span(t)
        return all(hi <= l or lo >= h for l, h in rows[r])
    main = [t for t in ticks if not (abs(t[0] - mu) < 1e-9 and not t[2])]
    meanv = [t for t in ticks if abs(t[0] - mu) < 1e-9 and not t[2]]
    for t in sorted(main, key=lambda t: t[0]):
        r = 0 if free(0, t) else 1
        rows[r].append(span(t)); out.append((t, r))
    for t in meanv:
        if free(0, t):
            rows[0].append(span(t)); out.append((t, 0))
    return out


def binom_pmf(n, p):
    from math import comb
    return [comb(n, r) * p ** r * (1 - p) ** (n - r) for r in range(n + 1)]
