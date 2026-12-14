"""يبني عرض التوعية بالاختبار المعياري (الصف الرابع) بصيغتين من محتوى واحد:
  1) ملف PowerPoint للسبورة الذكية (خط Sakkal Majalla عريض).
  2) صفحة ويب docs/g4/std/slides.html (خط Noto Naskh Arabic عريض).
التشغيل من جذر المستودع:  python3 الصف-الرابع/الاختبار-المعياري/أدوات/build_slides.py
"""
import html
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
STD = os.path.join(ROOT, 'docs', 'g4', 'std')
OUT_PPTX = os.path.join(ROOT, 'الصف-الرابع', 'الاختبار-المعياري', 'عرض-التوعية-بالاختبار-المعياري.pptx')
OUT_HTML = os.path.join(STD, 'slides.html')
BOARD = os.path.join(STD, 'img', 'board.jpg')
QR = os.path.join(STD, 'img', 'qr-std.png')

SW, SH = 13.333, 7.5
# منطقة الكتابة داخل السبورة (بالكسور من عرض الشريحة وارتفاعها)
CX, CY, CW, CH = 0.335, 0.215, 0.62, 0.55
# لوحة المشبك (اسم الاستراتيجية)
PX, PY, PW, PH = 0.168, 0.37, 0.145, 0.33

GREEN, LEAF, NAVY, PINK, VIOLET, BLUE, GOLD, RED = '1B5E20', '2F8A3A', '34405E', 'C2366F', '6B4FC0', '1E7FB8', 'B48A14', 'D23B3B'
FILLS = ['E3F4D7', 'DFF1FB', 'FDE4EC', 'FFF3C4', 'EEE8FB', 'FFE9D6']
EDGES = [LEAF, BLUE, PINK, GOLD, VIOLET, 'E67E22']

# ———————————————— محتوى العرض ————————————————
SLIDES = [
    dict(strat='الترحيب والتهيئة', tip='نبدأ بحماس!', title='استعدّي للاختبار المعياري! 🔬',
         body=[('date', 'اليوم: الاثنين ٥ رجب ١٤٤٨هـ • ١٤ ديسمبر ٢٠٢٦م'),
               ('big', 'قياس التقدم في العلوم'),
               ('big2', 'الثلاثاء ٦ رجب ١٤٤٨هـ • ١٥ ديسمبر ٢٠٢٦م'),
               ('text', 'العلوم • الصف الرابع الابتدائي • معلمة العلوم: أ/ شامه البقمي')]),
    dict(strat='الحوار والمناقشة', tip='ماذا تعرفين عنه؟', title='ما الاختبار المعياري؟',
         body=[('text', 'اختبار يقيس قدرتك على <b>توظيف ما تعلّمتِه</b> في مواقف من حياتنا، وليس حفظ الكلمات فقط.'),
               ('cards', 3, [('🔎', 'أفهم الظواهر', 'أفهم ما يحدث حولي في الطبيعة وأفسّره علميًّا'),
                             ('🧪', 'أستقصي', 'أخطّط تجربة، وألاحظ، وأقيس، وأقرأ النتائج'),
                             ('💡', 'أستنتج بالدليل', 'أبني إجابتي على الأدلة من الجدول والرسم')])]),
    dict(strat='خط الزمن', tip='أين نحن الآن؟', title='رحلتنا في الحلقة الأولى 🚂',
         body=[('timeline', [('✔', 'قياس تشخيصي', '١ ديسمبر'), ('✔', 'المعالجة الموجّهة', '٢–١٤ ديسمبر'),
                             ('📍', 'قياس التقدم', '١٥ ديسمبر'), ('🛠️', 'المعالجة المعمّقة', '١٦–٢٨ ديسمبر'),
                             ('🏁', 'قياس الأثر', '٢٩ ديسمبر')]),
               ('text', 'بعد كل قياس نعرف نقاط قوّتنا، ونتدرّب على المهارات التي نحتاجها 💪')]),
    dict(strat='البطاقات المعلوماتية', tip='أقرأ وأتذكّر', title='مواصفات الاختبار 📋',
         body=[('cards', 3, [('📝', '٢٥ سؤالًا', 'في العلوم، و٢٥ في الرياضيات'),
                             ('🔘', 'اختيار من متعدد', 'أختار إجابة واحدة من أربع'),
                             ('⏱️', '٨٠ دقيقة', 'للمادتين معًا في جلسة واحدة'),
                             ('💻', 'إلكتروني', 'من أي جهاز متصل بالإنترنت'),
                             ('🕐', '٢٤ ساعة', 'يبقى الاختبار متاحًا يومًا كاملًا'),
                             ('⚡', 'تصحيح فوري', 'تظهر النتيجة تلقائيًّا')])]),
    dict(strat='التصنيف', tip='ثلاثة مجالات', title='ماذا يقيس الاختبار؟ 🧭',
         body=[('cards', 3, [('🌿', 'علم الأحياء', 'الأنظمة البيئية والسلاسل الغذائية، الأمراض والعدوى، التغذية والصحة، النباتات والحيوانات'),
                             ('⚡', 'العلوم الفيزيائية', 'حالات المادة، القوى والحركة، المغناطيس، الكهرباء، الضوء والصوت، الحرارة'),
                             ('🌍', 'علوم الأرض', 'دورة الماء، الطقس، الصخور والتربة، الأرض والشمس والقمر')])]),
    dict(strat='أقرئي الصور', tip='أنماط الأسئلة', title='كيف تبدو الأسئلة؟ 👀',
         body=[('cards', 2, [('🏡', 'موقف من الحياة', '«أخرجت أمّ ليان علبة عصير باردة فتكوّنت قطرات ماء عليها…»'),
                             ('📊', 'جدول أو رسم بياني', 'أقرأ العنوان والأرقام، ثم أقارن'),
                             ('🧪', 'تجربة علمية', '«ما الشيء الذي غيّرته الطالبة في تجربتها؟»'),
                             ('🖼️', 'شكل أو صورة', 'سلسلة غذائية، دائرة كهربائية، هرم طاقة')])]),
    dict(strat='النمذجة – فكّري بصوت عالٍ', tip='نحلّ معًا', title='نحلّ معًا: سؤال جدول 📊',
         body=[('q', 'أذابت ملاك ملعقة سكّر في ماء بارد وماء ساخن، وقاست الزمن. ماذا تستنتج؟',
                [['الماء', 'زمن الذوبان (ثانية)'], ['بارد', '٩٠'], ['ساخن', '٢٥']],
                ['① أقرأ عنوان الجدول: زمن الذوبان.', '② أقارن: ٢٥ أقل من ٩٠.', '③ أستنتج: <b>يذوب السكّر أسرع في الماء الساخن</b> ✔'])]),
    dict(strat='النمذجة – فكّري بصوت عالٍ', tip='نحلّ معًا', title='نحلّ معًا: سؤال تجربة 🧪',
         body=[('q', 'دحرجت الطالبات كرة على البلاط والخشب والسجّاد بالقوة نفسها. على أيّ سطح يكون الاحتكاك <u>أكبر</u>؟',
                [['السطح', 'المسافة (سم)'], ['بلاط', '٢٤٠'], ['خشب', '١٧٠'], ['سجّاد', '٦٠']],
                ['① الكلمة المهمة: <u>أكبر</u> احتكاك.', '② الاحتكاك الكبير يوقف الكرة بسرعة، فتقطع مسافة قصيرة.', '③ أقصر مسافة على <b>السجّاد</b> ✔'])]),
    dict(strat='خطوات حل المشكلات', tip='خمس خطوات', title='خطواتي لحلّ أيّ سؤال ✋',
         body=[('steps', [('١', 'أقرأ السؤال كاملًا بهدوء'), ('٢', 'أحدّد الكلمة المهمة: <u>غير</u>، <u>أكبر</u>، <u>أقل</u>'),
                          ('٣', 'أنظر إلى الشكل أو الجدول وعنوانه'), ('٤', 'أحذف الخيارات الخاطئة'),
                          ('٥', 'أختار الأفضل وأتأكّد')])]),
    dict(strat='إدارة الوقت', tip='الوقت كنز', title='أُدير وقتي بذكاء ⏱️',
         body=[('cards', 2, [('⌛', 'حوالي ٤٠ دقيقة للعلوم', 'أي دقيقة ونصف تقريبًا لكل سؤال'),
                             ('🚩', 'سؤال صعب؟', 'أتركه وأنتقل للتالي، ثم أرجع إليه'),
                             ('✅', 'لا أترك سؤالًا', 'أجيب عن كل الأسئلة قبل الإرسال'),
                             ('👀', 'أراجع قبل الإرسال', 'أتأكّد أنني اخترت ما أريد')])]),
    dict(strat='قائمة التحقق', tip='جاهزة؟', title='قبل الاختبار وفي يومه ✅',
         body=[('checks', ['أنام مبكرًا وأتناول فطورًا صحيًّا 🍎', 'جهازي مشحون والإنترنت يعمل 🔋',
                           'أعرف طريقة الدخول إلى حسابي في منصة الاختبار 🔐', 'أختار مكانًا هادئًا 🤫',
                           'أخبر أهلي بموعد الاختبار 👨‍👩‍👧'])]),
    dict(strat='التعلّم باللعب – التحدي', tip='من تجيب أولًا؟', title='تحدّي سريع ⚡',
         body=[('q', 'أخرجت أمّ ليان علبة عصير باردة، فتكوّنت قطرات ماء على سطحها الخارجي. من أين جاءت القطرات؟',
                None, ['أ) تسرّب العصير  ب) <b>تكثّف بخار الماء في الهواء</b> ✔', 'ج) ذوبان العلبة  د) انصهار الثلج داخلها',
                       'لأن بخار الماء في الهواء يبرد عند العلبة الباردة فيتكثّف.'])]),
    dict(strat='التعزيز الإيجابي', tip='أنتِ قادرة!', title='أنتِ قادرة يا عالمتي الصغيرة! 🌟',
         body=[('qr', 'امسحي الرمز وتدرّبي على أربعة نماذج، منها أسئلة دروسنا، مع النتيجة فورًا.'),
               ('text', 'بالعلم نرتقي، وبالإبداع نتميّز ✨')]),
]

# ———————————————— PowerPoint ————————————————
FONT = 'Sakkal Majalla'


def rgb(h):
    return RGBColor.from_string(h)


def set_rtl(par):
    pPr = par._p.get_or_add_pPr()
    pPr.set('rtl', '1')
    pPr.set('algn', pPr.get('algn', 'r'))


def add_text(slide, x, y, w, h, runs_html, size=24, color=NAVY, align='r', bold=True, anchor='t', fill=None, edge=None, radius=False):
    """runs_html: نص فيه <b> و<u> بسيطة. الإحداثيات بالبوصة."""
    shp_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    if fill or edge:
        sh = slide.shapes.add_shape(shp_type, Inches(x), Inches(y), Inches(w), Inches(h))
        if fill:
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
        else:
            sh.fill.background()
        if edge:
            sh.line.color.rgb = rgb(edge); sh.line.width = Pt(2.25)
        else:
            sh.line.fill.background()
        if radius:
            sh.adjustments[0] = 0.12
        sh.shadow.inherit = False
        tf = sh.text_frame
    else:
        sh = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[anchor]
    lines = runs_html if isinstance(runs_html, list) else [runs_html]
    for li, line in enumerate(lines):
        par = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
        par.alignment = {'r': PP_ALIGN.RIGHT, 'c': PP_ALIGN.CENTER, 'l': PP_ALIGN.LEFT}[align]
        set_rtl(par)
        for seg, b, u in parse_runs(line):
            r = par.add_run(); r.text = seg
            f = r.font; f.name = FONT; f.size = Pt(size); f.bold = bold or b; f.color.rgb = rgb(PINK if (b or u) else color)
            f.underline = u
            rPr = r._r.get_or_add_rPr()
            for tag in ('a:cs',):
                el = rPr.find(qn(tag))
                if el is None:
                    el = etree.SubElement(rPr, qn(tag))
                el.set('typeface', FONT)
            rPr.set('lang', 'ar-SA')
    return sh


def parse_runs(s):
    """يقسم نصًا فيه <b>…</b> و<u>…</u> إلى أجزاء."""
    out, b, u, buf, i = [], False, False, '', 0
    while i < len(s):
        for tag in ('<b>', '</b>', '<u>', '</u>'):
            if s.startswith(tag, i):
                if buf:
                    out.append((buf, b, u)); buf = ''
                if tag == '<b>': b = True
                elif tag == '</b>': b = False
                elif tag == '<u>': u = True
                else: u = False
                i += len(tag); break
        else:
            buf += s[i]; i += 1
    if buf:
        out.append((buf, b, u))
    return out


def build_pptx():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(SW), Inches(SH)
    blank = prs.slide_layouts[6]
    for n, sd in enumerate(SLIDES):
        s = prs.slides.add_slide(blank)
        s.shapes.add_picture(BOARD, 0, 0, prs.slide_width, prs.slide_height)
        # اسم الاستراتيجية داخل لوحة المشبك
        add_text(s, PX * SW + .1, (PY + .03) * SH, PW * SW - .2, PH * SH * .6, sd['strat'], size=16, color=GREEN, align='c', anchor='m')
        add_text(s, PX * SW, (PY + PH * .62) * SH, PW * SW, PH * SH * .3, sd['tip'], size=15, color=VIOLET, align='c', anchor='t')
        x0, y0, w0, h0 = CX * SW, CY * SH, CW * SW, CH * SH
        add_text(s, x0, y0, w0, .75, sd['title'], size=34, color=GREEN, align='c', anchor='m')
        y = y0 + .85
        for blk in sd['body']:
            y = pptx_block(s, blk, x0, y, w0, y0 + h0 - y)
        add_notes(s, sd)
    prs.save(OUT_PPTX)


def pptx_block(s, blk, x0, y, w0, hleft):
    kind = blk[0]
    if kind == 'big':
        add_text(s, x0, y + .3, w0, .9, blk[1], size=44, color=PINK, align='c', anchor='m'); return y + 1.3
    if kind == 'big2':
        add_text(s, x0 + .6, y, w0 - 1.2, .8, blk[1], size=26, color=NAVY, align='c', anchor='m', fill='FFF3C4', edge=GOLD, radius=True); return y + 1.0
    if kind == 'date':
        add_text(s, x0, y, w0, .45, blk[1], size=15, color=GREEN, align='c', anchor='m'); return y + .4
    if kind == 'text':
        add_text(s, x0, y, w0, .9, blk[1], size=21, align='c', anchor='m'); return y + .8
    if kind == 'cards':
        cols, items = blk[1], blk[2]
        rows = (len(items) + cols - 1) // cols
        gap = .18; cw = (w0 - gap * (cols - 1)) / cols; ch = min(1.9, (hleft - gap * (rows - 1)) / rows)
        for i, (ic, head, txt) in enumerate(items):
            r, c = divmod(i, cols)
            x = x0 + w0 - (c + 1) * cw - c * gap; yy = y + r * (ch + gap)
            add_text(s, x, yy, cw, ch, [f'{ic} {head}', txt], size=16, align='c', anchor='m', fill=FILLS[i % 6], edge=EDGES[i % 6], radius=True)
            # العنوان أكبر وبلون الحافة
            tf = s.shapes[-1].text_frame
            for r_ in tf.paragraphs[0].runs:
                r_.font.size = Pt(21); r_.font.color.rgb = rgb(GREEN)
        return y + rows * (ch + gap)
    if kind == 'timeline':
        items = blk[1]; n = len(items); gap = .28; bw = (w0 - gap * (n - 1)) / n
        for i, (ic, head, date) in enumerate(items):
            x = x0 + w0 - (i + 1) * bw - i * gap
            hot = ic == '📍'
            add_text(s, x, y + .1, bw, 1.75, [ic, head, date], size=14, align='c', anchor='m',
                     fill='FFF3C4' if hot else ('E3F4D7' if ic == '✔' else 'F1F4F8'), edge=PINK if hot else (LEAF if ic == '✔' else NAVY), radius=True)
            if i < n - 1:
                add_text(s, x - gap, y + .75, gap, .5, '←', size=26, color='E67E22', align='c', anchor='m')
        return y + 2.05
    if kind == 'steps':
        items = blk[1]; hh = min(.72, (hleft - .1 * len(items)) / len(items))
        for i, (num, txt) in enumerate(items):
            yy = y + i * (hh + .1)
            add_text(s, x0 + w0 - .8, yy, .8, hh, num, size=24, color='FFFFFF', align='c', anchor='m', fill=EDGES[i], radius=True)
            add_text(s, x0 + .3, yy, w0 - 1.2, hh, txt, size=21, align='r', anchor='m', fill=FILLS[i], radius=True)
        return y + len(items) * (hh + .1)
    if kind == 'checks':
        items = blk[1]; hh = .5
        for i, t in enumerate(items):
            add_text(s, x0 + .4, y + i * (hh + .08), w0 - .8, hh, '☐  ' + t, size=19, align='r', anchor='m', fill=FILLS[i % 6], radius=True)
        return y + len(items) * (hh + .08)
    if kind == 'q':
        qtxt, table, sol = blk[1], blk[2], blk[3]
        add_text(s, x0, y, w0, .95, qtxt, size=19, align='r', anchor='m', fill='FFFFFF', edge=NAVY, radius=True)
        y += 1.1
        if table:
            rows, cols = len(table), 2
            tw = min(4.2, w0 * .48); th = .42 * rows
            gt = s.shapes.add_table(rows, cols, Inches(x0 + w0 - tw), Inches(y), Inches(tw), Inches(th)).table
            for r in range(rows):
                for c in range(cols):
                    cell = gt.cell(r, cols - 1 - c); cell.text = table[r][c]
                    p = cell.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; set_rtl(p)
                    f = p.runs[0].font; f.name = FONT; f.size = Pt(16); f.bold = True
                    f.color.rgb = rgb('FFFFFF' if r == 0 else NAVY)
                    cell.fill.solid(); cell.fill.fore_color.rgb = rgb(GREEN if r == 0 else ('F4FAEF' if r % 2 else 'FFFFFF'))
            add_text(s, x0, y, w0 - tw - .2, max(th, 1.6), sol, size=16, align='r', anchor='t', fill='FFF3C4', edge=GOLD, radius=True)
            return y + max(th, 1.6) + .1
        add_text(s, x0, y, w0, 1.8, sol, size=19, align='r', anchor='m', fill='FFF3C4', edge=GOLD, radius=True)
        return y + 1.9
    if kind == 'qr':
        q = 1.9
        s.shapes.add_picture(QR, Inches(x0 + w0 - q - .2), Inches(y), Inches(q), Inches(q))
        add_text(s, x0, y, w0 - q - .5, q, [blk[1], 'shamahscience.github.io/Scienceshamah/g4/std'], size=19, align='r', anchor='m', fill='E3F4D7', edge=LEAF, radius=True)
        return y + q + .15
    return y


def add_notes(s, sd):
    notes = {
        'استعدّي للاختبار المعياري! 🔬': 'عرض توعوي للطالبات قبل قياس التقدم. يُعرض في حصة الاستعداد (الإثنين ١٤ ديسمبر). التاريخ من النشرة التعريفية للوزارة.',
        'رحلتنا في الحلقة الأولى 🚂': 'المواعيد من النشرة التعريفية ١٤٤٨هـ: قياس تشخيصي ١ ديسمبر، معالجة موجّهة ٢–١٤، قياس التقدم ١٥، معالجة معمّقة ١٦–٢٨، قياس الأثر ٢٩، تحليل وتحسين ٣٠–٣١ ديسمبر.',
        'مواصفات الاختبار 📋': 'من عرض الوزارة: ٢٥ فقرة لكل مادة، اختيار من متعدد، ٨٠ دقيقة للمادتين في جلسة واحدة، تطبيق إلكتروني عن بُعد، إتاحة ٢٤ ساعة، تصحيح آلي فوري.',
        'ماذا يقيس الاختبار؟ 🧭': 'وصف المهارة من الوزارة: تقيس قدرة الطلاب على فهم الظواهر الطبيعية وتفسيرها علميًّا، وتوظيف ممارسات الاستقصاء العلمي، وبناء الاستنتاجات على الأدلة. مجالات الرابع: علم الأحياء، العلوم الفيزيائية، علوم الأرض.',
        'قبل الاختبار وفي يومه ✅': 'يؤدّى عبر منصة مدرستي (نظام اختبار). ذكّري الطالبات بأن يؤدّين الاختبار بأنفسهن، وأن يتواصل ولي الأمر مع المدرسة إن تعذّر الأداء من البيت.',
        'تحدّي سريع ⚡': 'اطرحي السؤال واطلبي التصويت بالأصابع (١/٢/٣/٤) قبل كشف الحل.',
    }
    t = notes.get(sd['title'], 'من إعداد المعلمة.')
    s.notes_slide.notes_text_frame.text = f"الاستراتيجية: {sd['strat']}\n{t}"


# ———————————————— صفحة الويب ————————————————
def h(s):
    # يسمح بوسوم <b> و<u> فقط
    out = html.escape(s, quote=False)
    for t in ('b', 'u'):
        out = out.replace(f'&lt;{t}&gt;', f'<{t}>').replace(f'&lt;/{t}&gt;', f'</{t}>')
    return out


def html_block(blk):
    k = blk[0]
    if k == 'big': return f'<div class="big">{h(blk[1])}</div>'
    if k == 'big2': return f'<div class="big2">{h(blk[1])}</div>'
    if k == 'date': return f'<div class="txt" style="font-size:1.5cqw;color:#{GREEN}">{h(blk[1])}</div>'
    if k == 'text': return f'<div class="txt">{h(blk[1])}</div>'
    if k == 'cards':
        return f'<div class="cards c{blk[1]}">' + ''.join(
            f'<div style="background:#{FILLS[i % 6]};border-color:#{EDGES[i % 6]}"><b>{ic} {h(hd)}</b><span>{h(t)}</span></div>'
            for i, (ic, hd, t) in enumerate(blk[2])) + '</div>'
    if k == 'timeline':
        return '<div class="tl">' + '<i>←</i>'.join(
            f'<div class="{"hot" if ic == "📍" else ("ok" if ic == "✔" else "")}"><em>{ic}</em><b>{h(hd)}</b><span>{h(d)}</span></div>'
            for ic, hd, d in blk[1]) + '</div>'
    if k == 'steps':
        return '<div class="steps">' + ''.join(
            f'<div style="background:#{FILLS[i]}"><em style="background:#{EDGES[i]}">{n}</em>{h(t)}</div>' for i, (n, t) in enumerate(blk[1])) + '</div>'
    if k == 'checks':
        return '<div class="checks">' + ''.join(f'<label style="background:#{FILLS[i % 6]}"><input type="checkbox"> {h(t)}</label>' for i, t in enumerate(blk[1])) + '</div>'
    if k == 'q':
        tb = ''
        if blk[2]:
            tb = '<table>' + ''.join('<tr>' + ''.join((f'<th>{c}</th>' if r == 0 else f'<td>{c}</td>') for c in row) + '</tr>' for r, row in enumerate(blk[2])) + '</table>'
        sol = ''.join(f'<p>{h(x)}</p>' for x in blk[3])
        return f'<div class="qq">{h(blk[1])}</div><div class="qrow">{tb}<div class="sol" onclick="this.classList.add(\'open\')"><span class="cover">👆 اضغطي لكشف الحل</span>{sol}</div></div>'
    if k == 'qr':
        return f'<div class="qrbox"><img src="img/qr-std.png" alt="رمز QR"><div>{h(blk[1])}<br><a href="index.html">افتحي التدريب الآن ←</a></div></div>'
    return ''


def build_html():
    slides = []
    for sd in SLIDES:
        body = ''.join(html_block(b) for b in sd['body'])
        slides.append(f'''<section class="slide"><img class="bg" src="img/board.jpg" alt="">
<div class="clip"><b>{h(sd['strat'])}</b><span>{h(sd['tip'])}</span></div>
<div class="content"><h2>{h(sd['title'])}</h2>{body}</div></section>''')
    page = f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>عرض التوعية بالاختبار المعياري – علوم رابع ١٤٤٨هـ</title>
<link rel="stylesheet" href="std.css">
<style>
  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; height: 100%; background: #1d2a1f; font-family: 'Naskh', Tahoma, serif; font-weight: 700; color: #{NAVY}; overflow: hidden; }}
  .stage {{ position: absolute; inset: 0; display: grid; place-items: center; }}
  .deck {{ position: relative; width: min(100vw, 177.78vh); aspect-ratio: 16 / 9; container-type: inline-size; }}
  .slide {{ position: absolute; inset: 0; display: none; }}
  .slide.on {{ display: block; animation: fade .45s; }}
  @keyframes fade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
  .bg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  .clip {{ position: absolute; left: {PX * 100}%; top: {(PY + .03) * 100}%; width: {PW * 100}%; height: {PH * 90}%; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; gap: .6cqw; }}
  .clip b {{ color: #{GREEN}; font-size: 1.55cqw; line-height: 1.5; padding: 0 1cqw; }}
  .clip span {{ color: #{VIOLET}; font-size: 1.3cqw; }}
  .content {{ position: absolute; left: {CX * 100}%; top: {CY * 100}%; width: {CW * 100}%; height: {CH * 100}%; display: flex; flex-direction: column; gap: 1cqw; }}
  h2 {{ margin: 0; text-align: center; color: #{GREEN}; font-size: 2.9cqw; line-height: 1.5; }}
  .big {{ text-align: center; color: #{PINK}; font-size: 3.6cqw; margin-top: 2cqw; }}
  .big2 {{ align-self: center; background: #FFF3C4; border: .2cqw solid #{GOLD}; border-radius: 1.2cqw; padding: .6cqw 2cqw; font-size: 2.3cqw; }}
  .txt {{ text-align: center; font-size: 1.9cqw; line-height: 1.7; }}
  .txt b, .sol b, .steps b {{ color: #{PINK}; }}
  .cards {{ display: grid; gap: 1.1cqw; flex: 1; }}
  .cards.c3 {{ grid-template-columns: repeat(3, 1fr); }} .cards.c2 {{ grid-template-columns: repeat(2, 1fr); }}
  .cards div {{ border: .2cqw solid; border-radius: 1.3cqw; padding: .8cqw; display: flex; flex-direction: column; justify-content: center; text-align: center; gap: .3cqw; }}
  .cards b {{ color: #{GREEN}; font-size: 2cqw; }} .cards span {{ font-size: 1.55cqw; line-height: 1.6; }}
  .tl {{ display: flex; align-items: center; gap: .4cqw; margin-top: 1cqw; }}
  .tl > div {{ flex: 1; background: #F1F4F8; border: .2cqw solid #{NAVY}; border-radius: 1.2cqw; padding: .8cqw .3cqw; text-align: center; display: flex; flex-direction: column; gap: .2cqw; }}
  .tl > div.ok {{ background: #E3F4D7; border-color: #{LEAF}; }} .tl > div.hot {{ background: #FFF3C4; border-color: #{PINK}; transform: scale(1.08); box-shadow: 0 .4cqw 0 #e7a9c1; }}
  .tl em {{ font-style: normal; font-size: 2cqw; }} .tl b {{ font-size: 1.6cqw; }} .tl span {{ font-size: 1.3cqw; color: #{VIOLET}; }}
  .tl i {{ font-style: normal; color: #e67e22; font-size: 2cqw; }}
  .steps {{ display: flex; flex-direction: column; gap: .8cqw; }}
  .steps div {{ display: flex; align-items: center; gap: 1cqw; border-radius: 1.2cqw; padding: .5cqw 1cqw; font-size: 1.9cqw; }}
  .steps em {{ font-style: normal; color: #fff; width: 3.4cqw; height: 3.4cqw; border-radius: 1cqw; display: grid; place-items: center; flex: none; }}
  .checks {{ display: flex; flex-direction: column; gap: .45cqw; padding: 0 2cqw; }}
  .checks label {{ border-radius: 1.2cqw; padding: .3cqw 1.2cqw; font-size: 1.75cqw; cursor: pointer; }}
  .checks input {{ width: 1.8cqw; height: 1.8cqw; accent-color: #{LEAF}; vertical-align: middle; }}
  .qq {{ background: #fff; border: .2cqw solid #{NAVY}; border-radius: 1.2cqw; padding: .8cqw 1.2cqw; font-size: 1.9cqw; line-height: 1.7; }}
  .qrow {{ display: flex; gap: 1.2cqw; align-items: stretch; }}
  .qrow table {{ border-collapse: collapse; font-size: 1.6cqw; background: #fff; align-self: start; min-width: 34%; }}
  .qrow th, .qrow td {{ border: .15cqw solid #9cc79a; padding: .4cqw 1cqw; text-align: center; }} .qrow th {{ background: #{GREEN}; color: #fff; }}
  .sol {{ flex: 1; position: relative; background: #FFF3C4; border: .2cqw solid #{GOLD}; border-radius: 1.2cqw; padding: .6cqw 1.2cqw; font-size: 1.75cqw; line-height: 1.7; cursor: pointer; min-height: 12cqw; }}
  .sol p {{ margin: .2cqw 0; visibility: hidden; }} .sol.open p {{ visibility: visible; }}
  .sol .cover {{ position: absolute; inset: 0; display: grid; place-items: center; color: #{VIOLET}; font-size: 1.9cqw; }} .sol.open .cover {{ display: none; }}
  .qrbox {{ display: flex; gap: 2cqw; align-items: center; background: #E3F4D7; border: .2cqw solid #{LEAF}; border-radius: 1.4cqw; padding: 1.2cqw; font-size: 2cqw; line-height: 1.7; }}
  .qrbox img {{ width: 13cqw; height: 13cqw; border-radius: 1cqw; background: #fff; }}
  .qrbox a {{ color: #{BLUE}; }}
  .bar {{ position: fixed; bottom: 8px; left: 50%; transform: translateX(-50%); display: flex; gap: 8px; align-items: center; background: #0009; color: #fff; border-radius: 30px; padding: 4px 10px; font-size: 15px; z-index: 5; }}
  .bar button {{ font: inherit; border: 0; border-radius: 20px; padding: 4px 14px; cursor: pointer; background: #fff; color: #{GREEN}; }}
  @media print {{
    @page {{ size: 13.333in 7.5in; margin: 0; }}
    html, body {{ overflow: visible; height: auto; background: #fff; }}
    .stage {{ position: static; display: block; }} .deck {{ width: 13.333in; }}
    .slide {{ position: relative; display: block !important; width: 13.333in; height: 7.5in; break-after: page; animation: none; }}
    .bar {{ display: none; }} .sol p {{ visibility: visible; }} .sol .cover {{ display: none; }}
  }}
</style>
</head>
<body>
<div class="stage"><div class="deck" id="deck">
{chr(10).join(slides)}
</div></div>
<div class="bar"><button onclick="go(-1)">→</button><span id="num"></span><button onclick="go(1)">←</button><button onclick="document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen()">⛶</button><a href="index.html" style="color:#fff">التدريب</a></div>
<script>
const S = [...document.querySelectorAll('.slide')]; let i = 0;
const ar = n => String(n).replace(/\\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d]);
function show() {{ S.forEach((s, k) => s.classList.toggle('on', k === i)); document.getElementById('num').textContent = ar(i + 1) + ' / ' + ar(S.length); }}
function go(d) {{ i = Math.max(0, Math.min(S.length - 1, i + d)); show(); }}
addEventListener('keydown', e => {{ if (['ArrowLeft', 'PageDown', ' ', 'Enter'].includes(e.key)) go(1); if (['ArrowRight', 'PageUp', 'Backspace'].includes(e.key)) go(-1); }});
let x0 = null; addEventListener('touchstart', e => x0 = e.touches[0].clientX); addEventListener('touchend', e => {{ if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50) go(dx > 0 ? 1 : -1); x0 = null; }});
show();
</script>
</body>
</html>
'''
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(page)


if __name__ == '__main__':
    build_pptx()
    build_html()
    print('OK:', OUT_PPTX, OUT_HTML)
