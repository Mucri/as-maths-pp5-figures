"""Canvas Lite lesson builder for 9709 Paper 5 (Empiras Global Academy).

Follows the project doc "Lesson Brief" (4 Dec 2026): inline styles only, no
<style>/class/script/svg/grid/flex, pure ASCII output, <details> answer buttons.
Write lesson content with Unicode maths symbols; asc() converts every
non-ASCII character to an HTML entity.
"""
import html, re

NAVY = "#141033"; ORANGE = "#E67E22"; TEXT = "#2C3E50"; BG = "#F4F7F9"
GREEN = "#2F855A"; RED = "#C0392B"; GREY = "#718096"
REPO_RAW = "https://raw.githubusercontent.com/Mucri/as-maths-pp5-figures/main"
SYLLABUS_URL = "https://www.cambridgeinternational.org/Images/697427-2026-2027-syllabus.pdf"

NAMED = {
    "−": "&minus;", "≤": "&le;", "≥": "&ge;", "√": "&radic;",
    "×": "&times;", "÷": "&divide;", "θ": "&theta;", "α": "&alpha;",
    "β": "&beta;", "π": "&pi;", "°": "&deg;", "→": "&rarr;",
    "⇔": "&hArr;", "⇒": "&rArr;", "≠": "&ne;", "≈": "&asymp;",
    "≡": "&equiv;", "∈": "&isin;", "ℝ": "&#8477;", "–": "&ndash;",
    "—": "&mdash;", "·": "&middot;", "‘": "&lsquo;", "’": "&rsquo;",
    "“": "&ldquo;", "”": "&rdquo;", "½": "&frac12;", "±": "&plusmn;",
    "∞": "&infin;", "…": "&hellip;", " ": "&nbsp;", "•": "&bull;",
    "μ": "&mu;", "σ": "&sigma;", "Σ": "&Sigma;", "Φ": "&Phi;", "∩": "&cap;", "∪": "&cup;",
    "²": "&sup2;", "³": "&sup3;", "x̄": "x&#772;", "≠": "&ne;", "∼": "~", "₁": "&#8321;", "₂": "&#8322;",
    "∫": "&int;", "∴": "&there4;", "λ": "&lambda;", "′": "&prime;",
}

def asc(s):
    out = []
    for ch in s:
        if ord(ch) < 128:
            out.append(ch)
        elif ch in NAMED:
            out.append(NAMED[ch])
        else:
            out.append("&#%d;" % ord(ch))
    return "".join(out)

# ---------------------------------------------------------------- components
def wrapper(inner):
    return ('<div style="font-family:\'Segoe UI\',Tahoma,Geneva,Verdana,sans-serif;'
            'background:%s;color:%s;max-width:900px;margin:0 auto;line-height:1.7;'
            'font-size:16px;">\n%s\n</div>\n' % (BG, TEXT, inner))

def header(n, title, subtitle):
    return ('<div style="background:%s;color:#ffffff;padding:32px 20px 26px;text-align:center;">'
            '<h1 style="font-family:Georgia,\'Times New Roman\',serif;color:#ffffff;font-size:30px;'
            'line-height:1.3;margin:0 0 8px 0;">Lesson %d: %s</h1>'
            '<p style="margin:0;font-size:17px;color:#E2E8F0;">%s</p></div>' % (NAVY, n, title, subtitle))

def body_open():
    return '<div style="padding:22px 16px 10px;">'

def body_close():
    return '</div>'

CARD = "background:#ffffff;border-radius:8px;padding:22px 20px;margin:0 0 24px 0;box-shadow:0 2px 8px rgba(0,0,0,0.06);"

def card(inner, extra=""):
    return '<div style="%s%s">%s</div>' % (CARD, extra, inner)

def h2(text):
    return ('<h2 style="font-family:Georgia,\'Times New Roman\',serif;color:%s;font-size:24px;'
            'border-bottom:2px solid #E2E8F0;padding-bottom:6px;margin:0 0 14px 0;">%s</h2>' % (NAVY, text))

def h3(text):
    return ('<h3 style="font-family:Georgia,\'Times New Roman\',serif;color:%s;font-size:19px;'
            'margin:20px 0 8px 0;">%s</h3>' % (NAVY, text))

def p(text, extra=""):
    return '<p style="margin:0 0 12px 0;%s">%s</p>' % (extra, text)

def ul(items):
    return ('<ul style="margin:0 0 12px 0;padding-left:22px;">' +
            "".join('<li style="margin-bottom:6px;">%s</li>' % i for i in items) + '</ul>')

def objectives(sections, prior):
    """sections: list of dict(name, rows=[(bullet, note)], extra_note, page)"""
    out = [h2("Learning Objectives")]
    for s in sections:
        out.append('<div style="background:#FCE8EA;color:%s;font-weight:700;padding:8px 12px;'
                   'border-radius:4px 4px 0 0;">%s</div>' % (NAVY, s["name"]))
        rows = "".join(
            '<tr><td style="border:1px solid #E2E8F0;padding:8px 10px;vertical-align:top;width:55%%;">'
            '<ul style="margin:0;padding-left:18px;"><li>%s</li></ul></td>'
            '<td style="border:1px solid #E2E8F0;padding:8px 10px;vertical-align:top;">%s</td></tr>' % (b, n)
            for b, n in s["rows"])
        out.append('<table style="width:100%%;border-collapse:collapse;margin:0 0 8px 0;font-size:15px;">'
                   '<tr><th style="border:1px solid #E2E8F0;padding:8px 10px;text-align:left;background:#F8FAFC;color:%s;">Candidates should be able to:</th>'
                   '<th style="border:1px solid #E2E8F0;padding:8px 10px;text-align:left;background:#F8FAFC;color:%s;">Notes and examples</th></tr>%s</table>'
                   % (NAVY, NAVY, rows))
        if s.get("extra_note"):
            out.append(p(s["extra_note"], "font-size:15px;"))
        out.append(p("Cambridge International AS &amp; A Level Mathematics 9709 syllabus for 2026 and 2027, Section %s, page %s." % (s["num"], s["page"]),
                     "color:%s;font-size:14px;" % GREY))
    out.append('<div style="border-top:2px dashed #CBD5E0;margin:16px 0 12px 0;"></div>')
    out.append('<h3 style="font-family:Georgia,\'Times New Roman\',serif;color:%s;font-size:19px;margin:0 0 8px 0;">Prior Knowledge</h3>' % NAVY)
    out.append(prior)
    return card("".join(out), "border-left:5px solid %s;" % ORANGE)

def formula(text, sub=""):
    s = ('<div style="background:#FBEBDA;border:1px solid #F0D5B4;border-radius:6px;padding:14px 16px;'
         'margin:14px 0;text-align:center;font-weight:700;font-size:19px;color:#1A1540;">%s' % text)
    if sub:
        s += '<div style="font-weight:400;font-size:15px;color:#4A5568;margin-top:6px;">%s</div>' % sub
    return s + '</div>'

def note(title, text):
    return ('<div style="background:#FFF4E6;border-left:5px solid %s;border-radius:6px;padding:12px 14px;margin:14px 0;">'
            '<div style="color:%s;font-weight:700;text-transform:uppercase;font-size:14px;letter-spacing:0.5px;margin-bottom:4px;">%s</div>'
            '<div>%s</div></div>' % (ORANGE, ORANGE, title, text))

def table(headers, rows, widths=None):
    th = "".join('<th style="background:%s;color:#ffffff;padding:8px 10px;text-align:left;border:1px solid %s;">%s</th>' % (NAVY, NAVY, h) for h in headers)
    trs = ""
    for k, r in enumerate(rows):
        bg = "#F8FAFC" if k % 2 else "#ffffff"
        trs += "<tr>" + "".join('<td style="border:1px solid #E2E8F0;padding:8px 10px;vertical-align:top;background:%s;">%s</td>' % (bg, c) for c in r) + "</tr>"
    return '<table style="width:100%%;border-collapse:collapse;margin:12px 0 16px 0;font-size:15px;"><tr>%s</tr>%s</table>' % (th, trs)

def figure(folder, fname, label, caption, alt, width=640):
    url = "%s/%s/%s" % (REPO_RAW, folder, fname)
    return ('<div style="text-align:center;margin:18px 0;">'
            '<img src="%s" alt="%s" style="max-width:100%%;width:%dpx;height:auto;border:1px solid #E2E8F0;border-radius:6px;background:#ffffff;" />'
            '<p style="margin:8px 0 0 0;font-size:14px;color:#4A5568;font-style:italic;"><strong>%s</strong> %s</p></div>'
            % (url, html.escape(alt, quote=True), width, label, caption))

def worked(n, question, steps):
    return ('<div style="background:#ffffff;border:1px solid #E2E8F0;border-top:4px solid %s;border-radius:6px;padding:16px 16px 6px;margin:18px 0;">'
            '<div style="display:inline-block;background:%s;color:#ffffff;font-size:13px;font-weight:700;letter-spacing:0.8px;padding:3px 10px;border-radius:4px;margin-bottom:10px;">WORKED EXAMPLE %d</div>'
            '%s<div style="border-top:1px dashed #CBD5E0;margin:12px 0;"></div>'
            '<div style="color:%s;font-weight:700;margin-bottom:6px;">Solution</div>%s</div>'
            % (NAVY, NAVY, n, question, ORANGE, steps))

def videos(vlist):
    """vlist: dict(id, title, channel, length, section, look)"""
    out = [h2("Watch and Learn")]
    for v in vlist:
        out.append('<div style="margin:0 0 18px 0;">'
                   '<iframe width="560" height="315" style="width:100%%;max-width:560px;height:315px;border:0;display:block;margin:0 auto;" '
                   'src="https://www.youtube.com/embed/%s?start=0&amp;end=600" title="%s" '
                   'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen="allowfullscreen"></iframe>'
                   '<p style="margin:8px 0 0 0;font-size:15px;"><strong>%s</strong><br />Channel: %s &middot; Length: %s &middot; Supports: %s</p>'
                   '%s</div>' % (v["id"], html.escape(v["title"], quote=True), v["title_html"], v["channel"], v["length"], v["section"],
                                  ('<p style="margin:4px 0 0 0;font-size:15px;color:#4A5568;">%s</p>' % v["look"]) if v.get("look") else ""))
    return card("".join(out))

def misconceptions(pairs):
    out = [h2("Common Misconceptions")]
    for wrong, right in pairs:
        out.append('<div style="background:#FDECEA;border-left:4px solid %s;color:%s;border-radius:6px;padding:10px 12px;margin:12px 0 6px 0;">&#10060; %s</div>' % (RED, RED, wrong))
        out.append('<div style="background:#EAF7EF;border-left:4px solid %s;color:#22543D;border-radius:6px;padding:10px 12px;margin:0 0 14px 0;">&#10004; %s</div>' % (GREEN, right))
    return card("".join(out))

def applications(items):
    assert len(items) == 4
    def cell(t, d):
        return ('<td style="width:50%%;vertical-align:top;padding:6px;">'
                '<div style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:6px;padding:12px;">'
                '<div style="color:%s;font-weight:700;text-transform:uppercase;font-size:14px;letter-spacing:0.5px;margin-bottom:6px;">%s</div>'
                '<div style="font-size:15px;">%s</div></div></td>' % (ORANGE, t, d))
    rows = "<tr>%s%s</tr><tr>%s%s</tr>" % (cell(*items[0]), cell(*items[1]), cell(*items[2]), cell(*items[3]))
    return card(h2("Real-World Applications") + '<table style="width:100%%;border-collapse:collapse;">%s</table>' % rows)

def summary(items):
    return card(h2("Summary") + ul(items))

def key_terms(topic, rows):
    return card(h2("Key Terms for Topic %s" % topic) + table(["Term", "Meaning"], rows))

def practice(qs):
    """qs: list of (question_html, answer_html)"""
    assert len(qs) == 5
    out = [h2("Practice Questions"),
           p("<em>Try each question fully on paper before you open its answer.</em>", "color:%s;" % GREY)]
    for k, (q, a) in enumerate(qs, 1):
        out.append('<div style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:6px;padding:14px 14px 10px;margin:0 0 14px 0;">'
                   '<h3 style="font-family:Georgia,\'Times New Roman\',serif;color:%s;font-size:18px;margin:0 0 6px 0;">Question %d</h3>%s'
                   '<details style="margin-top:6px;"><summary style="display:inline-block;background:%s;color:#ffffff;font-weight:700;padding:6px 14px;border-radius:20px;cursor:pointer;">See the answer</summary>'
                   '<div style="background:#EAF7EF;border-radius:6px;padding:10px 12px;margin-top:8px;">%s</div></details></div>'
                   % (NAVY, k, q, GREEN, a))
    return card("".join(out))

def resources(book_html, syl_section, syl_page):
    out = [h2("Additional Resources"),
           '<h3 style="font-family:Georgia,\'Times New Roman\',serif;color:%s;font-size:18px;margin:6px 0 6px 0;">Coursebook</h3>' % NAVY,
           p("Dobbs, S., Miller, J. &amp; Gilbey, J. (2016). <em>Cambridge International AS and A Level Mathematics: Statistics 1 Coursebook</em> (Revised edition). Cambridge University Press. Pages are the printed page numbers."),
           book_html,
           '<h3 style="font-family:Georgia,\'Times New Roman\',serif;color:%s;font-size:18px;margin:14px 0 6px 0;">Syllabus</h3>' % NAVY,
           p('<a href="%s" target="_blank" style="color:#1565C0;font-weight:600;">Cambridge International AS &amp; A Level Mathematics 9709 syllabus for 2026 and 2027</a>, Section %s, page %s.' % (SYLLABUS_URL, syl_section, syl_page))]
    return card("".join(out))

def end_badge(n):
    return ('<div style="text-align:center;margin:10px 0 18px 0;"><span style="display:inline-block;background:%s;color:#ffffff;'
            'font-weight:700;padding:8px 20px;border-radius:24px;">&#10004; End of Lesson %d</span></div>' % (GREEN, n))

def coming_next(title, sentence):
    return ('<div style="background:%s;color:#ffffff;border-radius:8px;padding:20px 20px;margin:0 0 24px 0;">'
            '<div style="color:%s;font-weight:700;letter-spacing:1.5px;font-size:13px;">COMING NEXT</div>'
            '<div style="font-family:Georgia,\'Times New Roman\',serif;font-size:21px;margin:6px 0 4px 0;">%s</div>'
            '<p style="margin:0;color:#E2E8F0;">%s</p></div>' % (NAVY, ORANGE, title, sentence))

def footer():
    return ('<div style="background:%s;color:#ECF0F1;text-align:center;padding:18px 12px;font-size:14px;">'
            'Empiras Global Academy &middot; Cambridge International AS &amp; A Level Mathematics (9709)</div>' % NAVY)

def lesson(n, title, subtitle, parts):
    inner = header(n, title, subtitle) + "\n" + body_open() + "\n".join(parts) + body_close() + "\n" + footer()
    return asc(wrapper(inner))

# ---------------------------------------------------------------- checks
FORBIDDEN = [r"<style", r"\sclass=", r"<script", r"<svg", r"display\s*:\s*(grid|flex)", r"grid-template",
             r"data:image", r"min-width", r"<blockquote", r"Did You Know", r"Think About It", r"Exam Tip",
             r"Beyond This Lesson", r"<ol\s+start"]

def check(htmltext, expect_key_terms=False):
    errs = []
    if any(ord(c) > 127 for c in htmltext):
        errs.append("non-ASCII characters present")
    for pat in FORBIDDEN:
        if re.search(pat, htmltext, re.I):
            errs.append("forbidden: " + pat)
    from html.parser import HTMLParser
    VOID = {"br", "img", "hr", "meta", "input", "link", "source", "wbr"}
    class P(HTMLParser):
        def __init__(s):
            super().__init__(); s.stack = []; s.bad = []
        def handle_starttag(s, t, a):
            if t not in VOID: s.stack.append(t)
        def handle_startendtag(s, t, a): pass
        def handle_endtag(s, t):
            if t in VOID: return
            if not s.stack or s.stack[-1] != t: s.bad.append((t, list(s.stack[-3:])));
            else: s.stack.pop()
    pr = P(); pr.feed(htmltext)
    if pr.bad or pr.stack:
        errs.append("unbalanced tags: %s / open %s" % (pr.bad[:3], pr.stack[-3:]))
    nq = len(re.findall(r">Question \d</h3>", htmltext))
    na = htmltext.count(">See the answer</summary>")
    if nq != 5 or na != 5:
        errs.append("questions %d answers %d" % (nq, na))
    nm = htmltext.count("&#10060;")
    if nm != 2:
        errs.append("misconception pairs %d" % nm)
    kt = "Key Terms for Topic" in htmltext
    if kt != expect_key_terms:
        errs.append("key terms presence %s, expected %s" % (kt, expect_key_terms))
    if len(re.findall(r"<iframe", htmltext)) > 3:
        errs.append("more than 3 videos")
    if re.search(r"\[\s*\]|PASTE_|TBC|TODO", htmltext):
        errs.append("placeholder present")
    return errs

def bookrefs(items):
    """items: list of dict(section, pages, examples, keypoints, exercise) -> stacked blocks (phone friendly)."""
    out = []
    for it in items:
        rows = [("Pages", it["pages"]), ("Worked examples", it.get("examples", "")), ("Key Points", it.get("keypoints", "")), ("Exercise", it.get("exercise", ""))]
        body = "".join('<div style="margin:2px 0;"><strong>%s:</strong> %s</div>' % (k, v) for k, v in rows if v)
        out.append('<div style="background:#F8FAFC;border-left:4px solid %s;border-radius:4px;padding:10px 12px;margin:0 0 10px 0;">'
                   '<div style="font-weight:700;color:%s;margin-bottom:4px;">%s</div>%s</div>' % (ORANGE, NAVY, it["section"], body))
    return "".join(out)
