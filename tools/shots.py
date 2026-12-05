"""Render each lesson at 1000px and 375px; report horizontal overflow; save full-page screenshots.
Image URLs are pointed at the local clone so figures show before the repo is public."""
import sys, re
from playwright.sync_api import sync_playwright
from render import FILES
REPO = "https://raw.githubusercontent.com/Mucri/as-maths-pp5-figures/main"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for a in sys.argv[1:]:
        n = int(a)
        src = open('/home/claude/work/out/' + FILES[n]).read().replace(REPO, "file:///home/claude/as-maths-pp5-figures")
        page_html = '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head><body style="margin:0">' + src + '</body></html>'
        tmp = '/home/claude/work/out/_preview_%d.html' % n
        open(tmp, 'w').write(page_html)
        for w in (1000, 375):
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.goto('file://' + tmp)
            pg.wait_for_timeout(400)
            sw = pg.evaluate("document.documentElement.scrollWidth")
            broken = pg.evaluate("Array.from(document.images).filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)")
            # open all details so answers are visible in the screenshot
            pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
            pg.screenshot(path='/home/claude/work/out/shot_%02d_%d.png' % (n, w), full_page=True)
            print(n, w, "scrollWidth", sw, "OK" if sw <= w else "OVERFLOW", "broken imgs:", broken)
            pg.close()
    b.close()
