# Lesson build tools (9709 Paper 5, Canvas Lite)

Adapted on 5 Dec 2026 from the Paper 2 toolchain (Mucri/as-maths-pp2-figures/tools). Copy this folder to /home/claude/work, then:

- `lessons/lNN.py` holds one lesson's content (uses `builder.py`); `lessons/fig_lNN.py` draws its figures into `../p5-lessonNN-slug/` (house colours, rsvg-convert -z 2).
- `videos.py` holds the checked videos per lesson (`__VIDEOS__` placeholder is filled by `render.py`).
- `python3 render.py N ...` writes `out/<file>.html` and runs the format checks (ASCII, forbidden markup, balanced tags, 5 questions/answers, 2 misconception pairs, Key Terms only in L7, L10, L13, L16, L20, at most 3 videos).
- `python3 shots.py N ...` renders at 1000 px and 375 px (images from the local clone) and reports horizontal overflow.
- `pg.py PATTERN` greps the coursebook OCR (`book.txt` = project doc `paper5-lessons/coursebook-ocr.md`); cite pages only from `claude/p5-coursebook-page-index.md`.
- `build_cartridge.py` packages all lessons and quizzes as one Canvas Common Cartridge.
- `models-p2/` holds two Paper 2 lessons (l01, l04 with figures) as models of the builder pattern only. Their content is Paper 2.
