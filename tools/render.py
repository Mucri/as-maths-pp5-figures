"""Render lessons: python3 render.py 1 2 3 ... -> out/<file>.html and checks."""
import sys, importlib, html as H
sys.path.insert(0, '/home/claude/work'); sys.path.insert(0, '/home/claude/work/lessons')
from builder import videos, asc, check
from videos import V

FILES = {1: "5-1-lesson-01-stem-and-leaf-diagrams.html", 2: "5-1-lesson-02-histograms.html",
         3: "5-1-lesson-03-cumulative-frequency.html", 4: "5-1-lesson-04-mean-median-mode.html",
         5: "5-1-lesson-05-box-and-whisker-plots.html", 6: "5-1-lesson-06-variance-standard-deviation.html",
         7: "5-1-lesson-07-coded-data-combining-sets.html", 8: "5-2-lesson-08-permutations-repeated-objects.html",
         9: "5-2-lesson-09-restricted-arrangements.html", 10: "5-2-lesson-10-combinations-selections.html",
         11: "5-3-lesson-11-equally-likely-outcomes.html", 12: "5-3-lesson-12-exclusive-independent-events.html",
         13: "5-3-lesson-13-conditional-probability.html", 14: "5-4-lesson-14-discrete-random-variables.html",
         15: "5-4-lesson-15-binomial-distribution.html", 16: "5-4-lesson-16-binomial-mean-geometric.html",
         17: "5-5-lesson-17-normal-distribution-tables.html", 18: "5-5-lesson-18-standardising-normal.html",
         19: "5-5-lesson-19-finding-mean-sd-normal.html", 20: "5-5-lesson-20-normal-approximation-binomial.html"}
LAST_OF_TOPIC = {7, 10, 13, 16, 20}

import os
os.makedirs('/home/claude/work/out', exist_ok=True)
for a in sys.argv[1:]:
    n = int(a)
    mod = importlib.import_module("l%02d" % n)
    vl = []
    for v in V[n]:
        v = dict(v); v["title_html"] = H.escape(v["title"]); vl.append(v)
    out = mod.HTML.replace("__VIDEOS__", asc(videos(vl)))
    path = '/home/claude/work/out/' + FILES[n]
    open(path, 'w').write(out)
    errs = check(out, expect_key_terms=(n in LAST_OF_TOPIC))
    print(n, FILES[n], len(out), "OK" if not errs else errs)
