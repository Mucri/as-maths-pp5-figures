#!/usr/bin/env python3
"""Build one Canvas Common Cartridge (.imscc) holding the whole Paper 5 course
as ONE module: a sub-header per topic, the topic's lessons as wiki pages, then
the topic quiz.

Usage:
    python3 build_cartridge.py course.json OUT.imscc

course.json:
{
  "module": "Paper 5: Probability & Statistics 1 (9709)",
  "topics": [
    {"header": "Topic 5.1 Representation of data",
     "lessons": [{"title": "Lesson 1: ...", "html": "out/5-1-lesson-01-....html"}, ...],
     "quiz": "quizzes/p5-quiz01-....zip"},        # text2qti output zip, or null
    ...
  ]
}

Lessons are stored as Canvas wiki pages (wiki_content/<slug>.html); their <body>
content is used, so a lesson file may be a full HTML document or a fragment.
Quizzes are taken from text2qti zips and written in the layout Canvas itself
uses when it exports a course (assessment_qti.xml plus assessment_meta.xml and
non_cc_assessments/<id>.xml.qti). Everything imports unpublished. No
course_settings.xml is written, so importing does not change the course name
or settings.
"""
import json, os, re, sys, zipfile, html
import xml.etree.ElementTree as ET

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:80]

def body_of(text):
    m = re.search(r'<body[^>]*>(.*)</body>', text, re.S | re.I)
    return m.group(1).strip() if m else text

def page_html(ident, title, body):
    return ('<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8">\n'
            f'<title>{html.escape(title)}</title>\n'
            f'<meta name="identifier" content="{ident}"/>\n'
            '<meta name="editing_roles" content="teachers"/>\n'
            '<meta name="workflow_state" content="unpublished"/>\n'
            f'</head>\n<body>\n{body}\n</body>\n</html>\n')

def read_quiz(zpath, new_id):
    """Return (title, points, n_items, meta_xml, qti_xml) with ids renamed."""
    z = zipfile.ZipFile(zpath)
    meta = [n for n in z.namelist() if n.endswith('/assessment_meta.xml')]
    assert len(meta) == 1, f'{zpath}: expected one quiz, found {len(meta)}'
    folder = meta[0].rsplit('/', 1)[0]
    old_id = folder
    qti = [n for n in z.namelist() if n.startswith(folder + '/') and n != meta[0] and n.endswith('.xml')]
    assert len(qti) == 1, f'{zpath}: QTI file not found'
    meta_xml = z.read(meta[0]).decode('utf-8')
    qti_xml = z.read(qti[0]).decode('utf-8')
    suffix = old_id.split('_')[-1]
    for a, b in [(old_id, new_id),
                 ('text2qti_assignment_' + suffix, new_id + '_assignment'),
                 ('text2qti_assignment-group_' + suffix, new_id + '_group')]:
        meta_xml = meta_xml.replace(a, b)
        qti_xml = qti_xml.replace(a, b)
    ns = {'c': 'http://canvas.instructure.com/xsd/cccv1p0'}
    root = ET.fromstring(meta_xml.encode())
    title = root.find('c:title', ns).text
    points = float(root.find('c:points_possible', ns).text)
    n_items = qti_xml.count('<item ')
    return title, points, n_items, meta_xml, qti_xml

def main(cfg_path, out_path):
    cfg = json.load(open(cfg_path))
    base = os.path.dirname(os.path.abspath(cfg_path))
    files = {}          # path in zip -> str
    resources = []      # xml strings
    org_items = []
    mod_items = []
    pos = 0
    report = {'lessons': 0, 'quizzes': 0, 'items': 0, 'quiz_detail': []}

    def mod_item(ctype, title, ref=None, indent=0):
        nonlocal pos
        pos += 1
        x = (f'      <item identifier="mi{pos:03d}">\n'
             f'        <content_type>{ctype}</content_type>\n'
             '        <workflow_state>unpublished</workflow_state>\n'
             f'        <title>{html.escape(title)}</title>\n')
        if ref:
            x += f'        <identifierref>{ref}</identifierref>\n'
        x += f'        <position>{pos}</position>\n        <new_tab/>\n        <indent>{indent}</indent>\n      </item>\n'
        mod_items.append(x)

    for t_i, topic in enumerate(cfg['topics'], 1):
        mod_item('ContextModuleSubHeader', topic['header'])
        for les in topic['lessons']:
            src = os.path.join(base, les['html'])
            text = open(src, encoding='utf-8').read()
            ident = 'p5page_' + slug(les['title']).replace('-', '_')
            path = f'wiki_content/{slug(les["title"])}.html'
            files[path] = page_html(ident, les['title'], body_of(text))
            resources.append(f'    <resource identifier="{ident}" type="webcontent" href="{path}">\n'
                             f'      <file href="{path}"/>\n    </resource>\n')
            org_items.append(f'        <item identifier="oi_{ident}" identifierref="{ident}">\n'
                             f'          <title>{html.escape(les["title"])}</title>\n        </item>\n')
            mod_item('WikiPage', les['title'], ident, indent=1)
            report['lessons'] += 1
        if topic.get('quiz'):
            qid = f'p5quiz_{t_i:02d}'
            title, pts, n, meta_xml, qti_xml = read_quiz(os.path.join(base, topic['quiz']), qid)
            files[f'{qid}/assessment_qti.xml'] = qti_xml
            files[f'{qid}/assessment_meta.xml'] = meta_xml
            files[f'non_cc_assessments/{qid}.xml.qti'] = qti_xml
            resources.append(
                f'    <resource identifier="{qid}" type="imsqti_xmlv1p2/imscc_xmlv1p1/assessment">\n'
                f'      <file href="{qid}/assessment_qti.xml"/>\n'
                f'      <dependency identifierref="{qid}_meta"/>\n    </resource>\n'
                f'    <resource identifier="{qid}_meta" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" href="{qid}/assessment_meta.xml">\n'
                f'      <file href="{qid}/assessment_meta.xml"/>\n'
                f'      <file href="non_cc_assessments/{qid}.xml.qti"/>\n    </resource>\n')
            org_items.append(f'        <item identifier="oi_{qid}" identifierref="{qid}">\n'
                             f'          <title>{html.escape(title)}</title>\n        </item>\n')
            mod_item('Quizzes::Quiz', title, qid, indent=1)
            report['quizzes'] += 1
            report['quiz_detail'].append({'title': title, 'items': n, 'points': pts})

    report['items'] = pos
    module = cfg['module']
    files['course_settings/module_meta.xml'] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<modules xmlns="http://canvas.instructure.com/xsd/cccv1p0" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
        'xsi:schemaLocation="http://canvas.instructure.com/xsd/cccv1p0 https://canvas.instructure.com/xsd/cccv1p0.xsd">\n'
        '  <module identifier="p5module">\n'
        f'    <title>{html.escape(module)}</title>\n'
        '    <workflow_state>unpublished</workflow_state>\n    <position>1</position>\n'
        '    <require_sequential_progress>false</require_sequential_progress>\n'
        '    <locked>false</locked>\n    <items>\n' + ''.join(mod_items) +
        '    </items>\n  </module>\n</modules>\n')
    files['course_settings/canvas_export.txt'] = 'Q: What did the cartridge say to the LMS? A: Import me.\n'
    resources.append('    <resource identifier="p5settings" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" href="course_settings/canvas_export.txt">\n'
                     '      <file href="course_settings/module_meta.xml"/>\n'
                     '      <file href="course_settings/canvas_export.txt"/>\n    </resource>\n')
    files['imsmanifest.xml'] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<manifest identifier="p5cartridge" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1" '
        'xmlns:lom="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource" '
        'xmlns:lomimscc="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
        'xsi:schemaLocation="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1 http://www.imsglobal.org/profile/cc/ccv1p1/ccv1p1_imscp_v1p2_v1p0.xsd">\n'
        '  <metadata>\n    <schema>IMS Common Cartridge</schema>\n    <schemaversion>1.1.0</schemaversion>\n'
        f'    <lomimscc:lom><lomimscc:general><lomimscc:title><lomimscc:string>{html.escape(module)}</lomimscc:string></lomimscc:title></lomimscc:general></lomimscc:lom>\n'
        '  </metadata>\n  <organizations>\n    <organization identifier="org_1" structure="rooted-hierarchy">\n'
        '      <item identifier="LearningModules">\n'
        f'       <item identifier="p5module" >\n        <title>{html.escape(module)}</title>\n' + ''.join(org_items) +
        '       </item>\n      </item>\n    </organization>\n  </organizations>\n  <resources>\n' + ''.join(resources) +
        '  </resources>\n</manifest>\n')

    with zipfile.ZipFile(out_path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('imsmanifest.xml', files.pop('imsmanifest.xml'))
        for p, s in files.items():
            z.writestr(p, s)
    # self-check: every XML parses, every href exists
    z = zipfile.ZipFile(out_path)
    names = set(z.namelist())
    for n in names:
        if n.endswith(('.xml', '.qti')):
            ET.fromstring(z.read(n))
    for h in re.findall(r'href="([^"]+)"', z.read('imsmanifest.xml').decode()):
        assert h in names, f'missing {h}'
    print(json.dumps(report, indent=1))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
