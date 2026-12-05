"""Find coursebook text and its printed page: python3 pg.py PATTERN
Needs /home/claude/work/book.txt = project doc paper5-lessons/coursebook-ocr.md
(OCR of Dobbs, Miller & Gilbey 2016; markers '=== PDF page N (printed page P) ===').
Cite pages only from claude/p5-coursebook-page-index.md."""
import re, sys
MARK = re.compile(r'^=== PDF page (\d+) \(printed page (-?\d+)\) ===')
def find(pat, path='/home/claude/work/book.txt'):
    out, cur = [], None
    for i, l in enumerate(open(path).read().splitlines()):
        m = MARK.match(l)
        if m: cur = int(m.group(2)); continue
        if re.search(pat, l, re.I): out.append((cur, i, l.strip()[:100]))
    return out
if __name__ == '__main__':
    for r in find(sys.argv[1], *(sys.argv[2:3])): print(r)
