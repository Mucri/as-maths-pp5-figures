# Paper 5 figure scripts

Redrawn December 2026 for phones: each figure is about 640 px wide (the width it is shown at in the lessons),
all text is Liberation Sans bold at 20 px or larger, house colours, and every chart is drawn to scale from
the lesson's own data (the scripts assert the numbers quoted in the captions).

- `p5fig.py`: shared helpers (Fig, Axes, cards, legends, box plots). `Fig.save()` measures every label with
  the real font and prints `CHECK` lines for overlapping labels, labels on marks, or labels off the canvas.
- `fig_lNN.py`: one script per lesson; it writes `../../p5-lessonNN-slug/lNN-figN.png` (names unchanged,
  so the lesson links stay the same).

Run `python3 fig_l05.py` (needs numpy, Pillow and rsvg-convert, from the librsvg2-bin package), then open
every PNG before pushing.
