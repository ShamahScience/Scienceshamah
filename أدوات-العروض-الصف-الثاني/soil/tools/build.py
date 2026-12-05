"""Grade 2 science «التربة» (book pp. 146–151): the teacher's 16 visual slides in lesson order,
with interactive layers, plus book-page slides with page numbers and the book's questions answered on click."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "forest", "tools"))
from kit import *
import kit
kit.FONT = 'Sakkal Majalla'
kit.SCALE = 1.2

ROOT = sys.argv[1]; OUT = sys.argv[2]
V = lambda n: f'{ROOT}/vis/{n}.jpg'
BK = lambda n: f'{ROOT}/book/{n}.jpg'
S = lambda s, n: snd(s, f'{ROOT}/snd/{n}.wav')
F = 1 / 144            # panel px (1920 wide) -> inches
INK, BROWN, DBROWN, GREEN, DGREEN, SKY, GOLD, RED, CREAM = '#3B2A1E', '#8D5A3B', '#5D3A22', '#4E8A3A', '#2F6B2A', '#2F7FB0', '#F5A623', '#C0392B', '#FFF8EC'
D = Deck()


def px(s, x, y, w, h, paras, size, color=INK, fill=None, line=None, **kw):
    return tbox(s, x * F, y * F, w * F, h * F, paras, size, color, fill, line, **kw)


def sig(s):
    tbox(s, .15, 7.02, 2.1, .38, 'أ/ شامه البقمي', 13, DBROWN, CREAM, '#D9C3A0', align='c', radius=.5, lw=1.5, margin=.03)


def star(s, x, y, size=.55):
    return tbox(s, x, y, size, size * .92, '', 10, fill='#FFD54F', line=GOLD, shape='star')


def vis(name, note, page=None):
    s = D.slide(V(name), 'fade'); s._name = name
    sig(s)
    if page:
        tbox(s, 11.0, 7.02, 2.2, .38, page, 13, '#FFFFFF', SKY, align='c', radius=.5, margin=.03)
    notes(s, note)
    return s


def reveal(s, trig, *targets, sound='chime'):
    trigger_steps(s, trig, tuple([[targets[0], 'zoom', S(s, sound)]] + [[t, 'zoom'] for t in targets[1:]]))


def answer(s, x, y, w, h, text, size=18, label='الإجابة: '):
    return tbox(s, x, y, w, h, [[(label, '#FFF59D'), (text, '#FFFFFF')]], size, '#FFFFFF', DGREEN, '#FFFFFF', lw=2.5, radius=.25)


def qa(s, x, y, w, q, a, qh=.75, ah=.75, qsize=19, asize=17, label='الإجابة: '):
    qb = tbox(s, x, y, w, qh, q, qsize, INK, '#FFFFFF', RED, lw=3, radius=.25)
    ab = answer(s, x, y + qh + .08, w, ah, a, asize, label)
    reveal(s, qb, ab, star(s, x - .2, y + qh - .3, .5))
    return qb


def hl(text, words, base=INK, mark=RED):
    runs, rest = [], text
    while rest:
        hits = [(rest.find(w), w) for w in words if rest.find(w) >= 0]
        if not hits:
            runs.append((rest, base)); break
        i, w = min(hits)
        if i: runs.append((rest[:i], base))
        runs.append((w, mark)); rest = rest[i + len(w):]
    return [runs]


def guided(title, page_name, label, before, sents, after_q, after_a, note, name=None):
    """Guided reading: a purpose before reading, the book text sentence by sentence with key words, then a question after reading."""
    s = bookslide(title, page_name, label, note)
    if name: s._name = name
    tbox(s, .4, 1.15, 7.5, .78, [[('📖 قَبْلَ الْقِرَاءَةِ: ', '#8E44AD'), (before, INK)]], 18, fill='#F3E5F5', line='#CE93D8', lw=2.5, radius=.3)
    y = 2.05; boxes = []
    for txt, words, h in sents:
        boxes.append(tbox(s, .4, y, 7.5, h, hl(txt, words), 17, INK, '#FFFFFF', BROWN, lw=2.5, radius=.2)); y += h + .1
    click(s, *[[b, 'rise', S(s, 'pop')] for b in boxes])
    qa(s, .4, y + .05, 7.5, '✔ بَعْدَ الْقِرَاءَةِ: ' + after_q, after_a, qh=.6, ah=1.0, qsize=17, asize=14)
    return s



def video_slide(name, path, poster, secs, note):
    s = D.slide(None, 'fade'); s._name = name
    mv = s.shapes.add_movie(path, 0, 0, D.prs.slide_width, D.prs.slide_height, poster_frame_image=poster, mime_type='video/mp4')
    old = s._element.find(qn('p:timing'))
    if old is not None:
        s._element.remove(old)
    vid = mv.shape_id
    s._extra_timing = etree.fromstring(
        f'<p:timing xmlns:p="{NS_P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
        '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
        '<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>'
        '<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
        '<p:par><p:cTn id="5" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="afterEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
        f'<p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="6" dur="{int(secs * 1000)}" fill="hold"/><p:tgtEl><p:spTgt spid="{vid}"/></p:tgtEl></p:cBhvr></p:cmd>'
        '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
        f'<p:video><p:cMediaNode vol="80000"><p:cTn id="7" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn>'
        f'<p:tgtEl><p:spTgt spid="{vid}"/></p:tgtEl></p:cMediaNode></p:video>'
        '</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
    notes(s, note)
    return s

def bookslide(title, page_name, page_label, note):
    s = D.slide(f'{ROOT}/art/bg.jpg', 'push'); s._name = page_name
    tbox(s, 3.2, .2, 6.9, .85, title, 30, '#FFFFFF', BROWN, '#FFFFFF', align='c', lw=3, radius=.4)
    p = pic(s, BK(page_name), 8.15, 1.5, h=5.35, border='#FFFFFF')
    p.line.color.rgb = rgb(BROWN); p.line.width = Pt(3)
    tbox(s, 8.15, 1.1, p.width / 914400, .36, 'من كتابي – ' + page_label, 14, '#FFFFFF', SKY, align='c', radius=.5, margin=.02)
    sig(s)
    notes(s, note)
    return s


# ================================================================ 1. welcome (visual 1)
s = vis('welcome', 'الترحيب: «مرحبًا بكن عالماتي». اكتبي اليوم والتاريخ في المربعين أعلى السبورة. الاستراتيجية: التهيئة.')
px(s, 560, 125, 250, 70, '……', 18, align='c', shape='rect', margin=.02)
px(s, 1235, 125, 250, 70, '…/…/١٤٤٨هـ', 14, align='c', shape='rect', margin=.02)

# ================================================================ 2. lesson title (visual 2)
s = vis('title', 'درسنا اليوم: التربة (الصفحات ١٤٦–١٥١).', 'صفحات ١٤٦–١٥١')

# ================================================================ 3. rules (visual 4)
s = vis('rules', 'قوانين تعلّمنا: كل نقرة تضع نجمة تحت قانون (من اليمين): أنتظر دوري، أشارك بإيجابية، أصغي باحترام، أتعاون مع زميلاتي، أحافظ على الهدوء.')
click(s, *[[star(s, x * F - .3, 6.25, .6), 'zoom', S(s, 'pop')] for x in (1640, 1310, 990, 670, 340)])

# ================================================================ 4. objectives (visual 3)
s = vis('objectives', 'أهدافي اليوم: أتعرف مكونات التربة، أميز بين أنواع التربة، أوضح كيف تتكون التربة. نعود إليها في بطاقة الخروج.')

# ================================================================ 4-b. lesson map: skills, strategies, pages
s = D.slide(f'{ROOT}/art/bg.jpg', 'fade'); s._name = 'map'
tbox(s, 3.2, .2, 6.9, .85, 'خَرِيطَةُ الدَّرْسِ', 32, '#FFFFFF', BROWN, '#FFFFFF', align='c', lw=3, radius=.4)
HEAD = [('الْمَهَارَةُ الْمُسْتَهْدَفَةُ', 8.2, 4.7), ('الِاسْتِرَاتِيجِيَّاتُ', 3.0, 5.1), ('الصَّفَحَاتُ', .4, 2.5)]
for txt, x, w in HEAD:
    tbox(s, x, 1.3, w, .65, txt, 20, '#FFFFFF', DBROWN, '#FFFFFF', align='c', radius=.3, lw=2)
MAP = [('١ أَتَعَرَّفُ مُكَوِّنَاتِ التُّرْبَةِ', 'أنظر وأتساءل · الاستقصاء · بطاقات المفردات · القراءة الموجهة', 'ص١٤٦–١٤٨ و١٥١', GREEN),
       ('٢ أُمَيِّزُ بَيْنَ أَنْوَاعِ التُّرْبَةِ', 'الملاحظة والمقارنة · أقرأ الصورة · القراءة الموجهة · تقويم تكويني', 'ص١٤٨–١٤٩', '#C98A3A'),
       ('٣ أُوَضِّحُ كَيْفَ تَتَكَوَّنُ التُّرْبَةُ', 'التتابع · أقرأ الشكل · القراءة الموجهة · فكّر – زاوج – شارك', 'ص١٥٠–١٥١', SKY)]
for i, (sk, st, pg, c) in enumerate(MAP):
    y = 2.15 + i * 1.5
    r = [tbox(s, 8.2, y, 4.7, 1.3, sk, 21, '#FFFFFF', c, '#FFFFFF', align='c', lw=2.5, radius=.25),
         tbox(s, 3.0, y, 5.1, 1.3, st, 17, INK, '#FFFFFF', c, align='c', lw=2.5, radius=.25),
         tbox(s, .4, y, 2.5, 1.3, pg, 19, INK, CREAM, c, align='c', lw=2.5, radius=.25)]
    click(s, tuple([b, 'rise', S(s, 'pop')] if j == 0 else [b, 'rise'] for j, b in enumerate(r)))
sig(s)
notes(s, 'خريطة الدرس: لكل مهارة مستهدفة استراتيجياتها وصفحات الكتاب. كل نقرة تُظهر صفًّا. في أسفل كل شريحة شارة الاستراتيجية والمهارة.')

# ================================================================ 5. exploration mission (visual 5)
s = vis('mission', 'مهمة استكشافية: «لندخل معًا إلى عالم مخفي تحت أقدامنا». تشويق قبل أنظر وأتساءل.')

# ================================================================ 6. book p146: look and wonder
s = D.slide(f'{ROOT}/art/bg.jpg', 'push'); s._name = 'p146'
tbox(s, 3.2, .2, 6.9, .85, 'أَنْظُرُ وَأَتَسَاءَلُ', 30, '#FFFFFF', BROWN, '#FFFFFF', align='c', lw=3, radius=.4)
sig(s)
notes(s, 'أنظر وأتساءل بنص الكتاب (ص١٤٦). اسمعي توقعات الطالبات قبل الضغط على السؤال. الإجابة من نص الكتاب ص١٤٨.')
pic(s, BK('q146'), 2.4, 1.5, w=8.6, border='#FFFFFF')
tbox(s, 2.4, 1.15, 2.6, .34, 'من كتابي – صفحة ١٤٦', 12, '#FFFFFF', SKY, align='c', radius=.5, margin=.02)
qa(s, 2.4, 3.0, 8.6, 'تَتَكَوَّنُ التُّرْبَةُ مِنْ فُتَاتِ الصُّخُورِ. مَاذَا نَجِدُ أَيْضًا فِي التُّرْبَةِ؟',
   'قطعًا صغيرة من بقايا النباتات والحيوانات الميتة. (من كتابي ص١٤٨)', qh=.85, ah=1.0, qsize=24, asize=20)

# ================================================================ 7. look and wonder (visual 6)
s = vis('look', 'أنظر وأتساءل بالصورة: ماذا ألاحظ في الصورة؟ ممّ تتكون التربة؟ ثم نقرة تُظهر ما في الصورة.')


# ================================================================ 8. vocabulary (visual 7)
s = vis('vocab', 'مفردات الدرس: اضغطي على البطاقة ليظهر معناها. التربة والدبال من الكتاب (ص١٤٨ و١٥١)، و«الصخور» من ص١٥٠.', 'صفحتا ١٤٨ و١٥١')
DEF = [(1280, 'الصخور', 'تَتَفَتَّتُ الصُّخُورُ وَالْمَعَادِنُ إِلَى قِطَعٍ أَصْغَرَ'), (710, 'التربة', 'خَلِيطٌ مِنْ فُتَاتِ الصُّخُورِ، وَقِطَعٍ صَغِيرَةٍ مِنْ بَقَايَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ الْمَيِّتَةِ'),
       (140, 'الدبال', 'تُرْبَةٌ تَحْوِي الْكَثِيرَ مِنْ بَقَايَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ الْمُتَحَلِّلَةِ')]
for x, n, d in DEF:
    hot = px(s, x, 430, 520, 400, '', 10, fill='#FFFFFF', alpha=1)
    card = px(s, x + 10, 440, 500, 390, [[(n, RED, 22)], [(d, INK, 18)]], 18, fill='#FFFBF2', line=BROWN, align='c', lw=3, radius=.15)
    reveal(s, hot, card)

# ================================================================ 9. explore (visual 8)
s = vis('explore', 'أستكشف: ماذا يوجد في التربة؟ ننتقل إلى خطوات الكتاب في الشريحة التالية.', 'صفحة ١٤٧')

# ================================================================ 10. book p147: the investigation
s = bookslide('أَسْتَكْشِفُ', 'p147', 'صفحة ١٤٧',
              'خطوات النشاط بنص الكتاب: كل نقرة تُظهر خطوة. نفّذيها مع المجموعات وتوقفي بعد كل خطوة للملاحظة.')
ST = ['١ أَضَعُ قَلِيلًا مِنَ التُّرْبَةِ فِي مِصْفَاةٍ، ثُمَّ أَهُزُّهَا بِرِفْقٍ فَوْقَ طَبَقٍ.',
      '٢ أُلَاحِظُ. أَنْظُرُ إِلَى التُّرْبَةِ فِي الطَّبَقِ بِاسْتِخْدَامِ عَدَسَةٍ مُكَبِّرَةٍ، وَأَرْسُمُ مَا أَرَاهُ.',
      '٣ أَضَعُ مَا تَبَقَّى مِنَ التُّرْبَةِ فِي الْمِصْفَاةِ عَلَى طَبَقٍ آخَرَ، ثُمَّ أُلَاحِظُ التُّرْبَةَ، وَأَرْسُمُ مَا أَرَاهُ.',
      '٤ أَسْتَكْشِفُ أَكْثَرَ: أَتَوَاصَلُ. أُكَرِّرُ النَّشَاطَ مُسْتَخْدِمًا تُرْبَةً مُخْتَلِفَةً.']
for i, t in enumerate(ST):
    c = tbox(s, .4, 1.3 + i * 1.32, 7.5, 1.18, t, 18, INK, '#FFFFFF', [SKY, GREEN, BROWN, RED][i], lw=3, radius=.2)
    click(s, [c, 'rise', S(s, 'pop')])

# ================================================================ 10-b. simulated investigation (after the book steps)
s = D.slide(f'{ROOT}/art/bg.jpg', 'zoom'); s._name = 'sim'
tbox(s, 3.2, .2, 6.9, .85, 'تَجْرِبَةٌ مُحَاكِيَةٌ: أَسْتَكْشِفُ', 30, '#FFFFFF', BROWN, '#FFFFFF', align='c', lw=3, radius=.4)
SIMG = lambda n: f'{ROOT}/sim/{n}.png'
pile = pic(s, SIMG('pile'), 4.6, 4.6, w=2.2)
sieve = pic(s, SIMG('sieve'), 7.3, 1.5, w=3.4)
plate1 = pic(s, SIMG('plate'), 7.1, 4.1, w=2.9)
plate2 = pic(s, SIMG('plate'), 10.4, 5.6, w=2.7)
fine = pic(s, SIMG('fine'), 7.75, 4.15, w=1.6)
fall = pic(s, SIMG('fall'), 8.06, 3.0, w=1.0)
scoop = pic(s, SIMG('scoop'), 4.83, 4.75, w=1.75)
coarse = pic(s, SIMG('coarse'), 7.8, 1.55, w=1.5)
lens = pic(s, SIMG('lens'), 4.7, 2.0, w=1.3)
lens2 = pic(s, SIMG('lens'), 11.7, 4.75, w=1.3)
magf = pic(s, SIMG('mag_fine'), 11.05, 1.2, w=2.0)
capf = tbox(s, 10.85, 3.25, 2.4, .5, 'حُبَيْبَاتٌ صَغِيرَةٌ', 17, '#FFFFFF', DBROWN, align='c', radius=.5, margin=.02)
magc = pic(s, SIMG('mag_coarse'), 11.05, 1.2, w=2.0)
capc = tbox(s, 10.7, 3.25, 2.6, .75, 'قِطَعُ صُخُورٍ صَغِيرَةٍ وَبَقَايَا نَبَاتَاتٍ', 15, '#FFFFFF', DGREEN, align='c', radius=.3, margin=.02)
tbox(s, 4.6, 6.1, 2.2, .4, 'تُرْبَةٌ', 15, DBROWN, CREAM, '#D9C3A0', align='c', radius=.5, margin=.02)
tbox(s, 7.6, 5.12, 1.9, .4, 'الطَّبَقُ الْأَوَّلُ', 14, DBROWN, CREAM, '#D9C3A0', align='c', radius=.5, margin=.02)
tbox(s, 10.75, 6.5, 2.0, .4, 'طَبَقٌ آخَرُ', 14, DBROWN, CREAM, '#D9C3A0', align='c', radius=.5, margin=.02)
BTN = ['١ أَضَعُ التُّرْبَةَ فِي الْمِصْفَاةِ', '٢ أَهُزُّهَا بِرِفْقٍ فَوْقَ طَبَقٍ', '٣ أُلَاحِظُ بِالْعَدَسَةِ الْمُكَبِّرَةِ، وَأَرْسُمُ مَا أَرَاهُ', '٤ أَضَعُ مَا تَبَقَّى عَلَى طَبَقٍ آخَرَ، ثُمَّ أُلَاحِظُ']
bs = [tbox(s, .35, 1.3 + i * .9, 3.95, .78, b, 16, '#FFFFFF', [SKY, GREEN, '#8E44AD', BROWN][i], '#FFFFFF', align='c', lw=2.5, radius=.4, margin=.03) for i, b in enumerate(BTN)]
trigger_steps(s, bs[0], [scoop, ('move', .2141, -.4333), S(s, 'whoosh')])
trigger_steps(s, bs[1], [sieve, ('spin', 7), S(s, 'pop')], [sieve, ('spin', -14)], [sieve, ('spin', 7)],
              ([fall, 'fade'], [fine, 'rise', S(s, 'chime')]), [fall, 'out'])
trigger_steps(s, bs[2], [lens, ('move', .24, .2), S(s, 'whoosh')], ([magf, 'zoom', S(s, 'sparkle')], [capf, 'zoom']))
trigger_steps(s, bs[3], ([scoop, 'out'], [coarse, 'fade']), [coarse, ('move', .2438, .54), S(s, 'whoosh')],
              ([magf, 'out'], [capf, 'out'], [lens, 'out']), [lens2, 'zoom'], ([magc, 'zoom', S(s, 'sparkle')], [capc, 'zoom']))
q = tbox(s, .35, 4.95, 3.95, .7, 'مَاذَا وَجَدْنَا فِي التُّرْبَةِ؟', 17, INK, '#FFF6D6', GOLD, align='c', lw=2.5, radius=.4)
ans = tbox(s, .35, 5.72, 4.1, 1.22, [[('من كتابي: ', '#FFF59D'), ('التُّرْبَةُ خَلِيطٌ مِنْ فُتَاتِ الصُّخُورِ، وَقِطَعٍ صَغِيرَةٍ مِنْ بَقَايَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ الْمَيِّتَةِ.', '#FFFFFF')]], 14,
           fill=DGREEN, line='#FFFFFF', lw=2, radius=.25, margin=.04)
trigger_steps(s, q, ([ans, 'zoom', S(s, 'fanfare')], [star(s, 4.0, 4.8, .5), 'zoom']))
sig(s)
notes(s, 'تجربة محاكية لنشاط أستكشف (ص١٤٧) بعد عرض الخطوات. اضغطي الأزرار بالترتيب: '
         '١ تنتقل التربة إلى المصفاة، ٢ تهتز المصفاة وتنزل حبيبات صغيرة إلى الطبق الأول، ٣ تتحرك العدسة ويظهر المنظر المكبّر، '
         '٤ ينتقل ما تبقى إلى طبق آخر وتظهر قطع الصخور وبقايا النباتات مكبّرة. ثم «ماذا وجدنا؟» تُظهر جملة الكتاب (ص١٤٨). '
         'اطلبي من الطالبات الرسم بعد الخطوتين ٣ و٤ كما في الكتاب. الأفضل تنفيذ التجربة الحقيقية أيضًا.')

# ================================================================ 10-c. simulated investigation: explore more (repeat with a different soil)
s = D.slide(f'{ROOT}/art/bg.jpg', 'push'); s._name = 'sim2'
tbox(s, 3.2, .2, 6.9, .85, 'مُحَاكَاةٌ: أَسْتَكْشِفُ أَكْثَرَ', 28, '#FFFFFF', BROWN, '#FFFFFF', align='c', lw=3, radius=.4)
tbox(s, 4.6, 1.12, 8.55, .45, 'أُكَرِّرُ النَّشَاطَ مُسْتَخْدِمًا تُرْبَةً مُخْتَلِفَةً (ص١٤٧)', 15, DBROWN, CREAM, '#D9C3A0', align='c', radius=.5, margin=.02)
SIMG = lambda n: f'{ROOT}/sim/{n}.png'
COLS = [(8.95, 'التُّرْبَةُ الْأُولَى', False), (4.65, 'التُّرْبَةُ الثَّانِيَةُ', True)]
parts = []
for cx, name, gravelly in COLS:
    tbox(s, cx + .55, 1.7, 3.0, .42, name, 16, '#FFFFFF', DBROWN, '#FFFFFF', align='c', radius=.5, lw=1.5, margin=.02)
    plate = pic(s, SIMG('plate'), cx + .6, 3.95, w=2.8)
    sieve = pic(s, SIMG('sieve'), cx + .55, 2.2, w=2.9)
    fall = pic(s, SIMG('fall'), cx + 1.2, 3.05, w=.95)
    if gravelly:
        top = pic(s, SIMG('fine'), cx + .95, 2.15, w=1.2)
        stay = pic(s, SIMG('gravel'), cx + .82, 2.18, w=1.6)
        down = pic(s, SIMG('fine'), cx + 1.45, 3.88, w=1.2)
        magv, cap = SIMG('mag_gravel'), 'خَشِنَةٌ فِيهَا الْكَثِيرُ مِنَ الْحَصَى'
    else:
        top = pic(s, SIMG('fine'), cx + .82, 2.15, w=1.6)
        stay = None
        down = pic(s, SIMG('fine'), cx + 1.2, 3.75, w=1.75)
        magv, cap = SIMG('mag_fine'), 'نَاعِمَةٌ، تَنْزِلُ كُلُّهَا مِنَ الْمِصْفَاةِ'
    m = pic(s, magv, cx + .25, 5.0, w=1.6)
    c = tbox(s, cx + 1.95, 5.3, 2.1, 1.05, cap, 15, '#FFFFFF', DGREEN if not gravelly else BROWN, '#FFFFFF', align='c', radius=.25, lw=2, margin=.04)
    parts.append((sieve, fall, top, stay, down, m, c))
BTN = ['١ أَهُزُّ مِصْفَاةَ التُّرْبَةِ الْأُولَى', '٢ أَهُزُّ مِصْفَاةَ التُّرْبَةِ الثَّانِيَةِ', '٣ أُلَاحِظُ بِالْعَدَسَةِ وَأُقَارِنُ']
bs = [tbox(s, .35, 1.3 + i * .9, 3.95, .78, b, 16, '#FFFFFF', [SKY, GREEN, '#8E44AD'][i], '#FFFFFF', align='c', lw=2.5, radius=.4, margin=.03) for i, b in enumerate(BTN)]
for b, (sieve, fall, top, stay, down, m, c) in zip(bs[:2], parts):
    trigger_steps(s, b, [sieve, ('spin', 7), S(s, 'pop')], [sieve, ('spin', -14)], [sieve, ('spin', 7)],
                  ([fall, 'fade'], [top, 'out'], [down, 'rise', S(s, 'chime')]), [fall, 'out'])
trigger_steps(s, bs[2], ([parts[0][5], 'zoom', S(s, 'sparkle')], [parts[0][6], 'zoom']), ([parts[1][5], 'zoom', S(s, 'sparkle')], [parts[1][6], 'zoom']))
q = tbox(s, .35, 4.2, 3.95, .7, 'فِيمَ تَخْتَلِفُ التُّرْبَتَانِ؟', 18, INK, '#FFF6D6', GOLD, align='c', lw=2.5, radius=.4)
ans = tbox(s, .35, 4.98, 4.1, 1.95, [[('من كتابي ص١٤٩: ', '#FFF59D'), ('تَخْتَلِفُ التُّرَبُ فِي لَوْنِهَا وَمَلْمَسِهَا. بَعْضُ أَنْوَاعِ التُّرْبَةِ نَاعِمٌ، وَبَعْضُهَا الْآخَرُ خَشِنٌ فِيهِ الْكَثِيرُ مِنَ الْحَصَى.', '#FFFFFF')]], 14,
           fill=DGREEN, line='#FFFFFF', lw=2, radius=.25, margin=.05)
trigger_steps(s, q, ([ans, 'zoom', S(s, 'fanfare')], [star(s, 4.0, 4.05, .5), 'zoom']))
sig(s)
notes(s, 'أستكشف أكثر (ص١٤٧): «أكرر النشاط مستخدمًا تربة مختلفة». اضغطي الأزرار بالترتيب: '
         '١ تهتز مصفاة التربة الأولى فتنزل كلها إلى الطبق، ٢ تهتز مصفاة التربة الثانية فتنزل الحبيبات الصغيرة ويبقى الحصى في المصفاة، '
         '٣ يظهر المنظر المكبّر للتربتين. ثم «فيمَ تختلف التربتان؟» تُظهر جملة الكتاب ص١٤٩. اطلبي من الطالبات الرسم والمقارنة.')

# ================================================================ 11. components (visual 9)
s = vis('components', 'مكونات التربة بالصورة: حبيبات صغيرة، وقطع صخور صغيرة، وبقايا نباتات وحيوانات (الدبال).', 'صفحة ١٤٨')

# ================================================================ 12. book p148: guided reading
s = guided('أَقْرَأُ وَأَتَعَلَّمُ: مَا التُّرْبَةُ؟', 'p148', 'صفحة ١٤٨', 'ابحثي في النص: ممّ تتكون التربة؟',
           [('السُّؤَالُ الْأَسَاسِيُّ: كَيْفَ تَتَكَوَّنُ التُّرْبَةُ؟ الْمُفْرَدَاتُ: التُّرْبَةُ، الدُّبَالُ.', ['السُّؤَالُ الْأَسَاسِيُّ:', 'التُّرْبَةُ،', 'الدُّبَالُ'], .8),
            ('التُّرْبَةُ خَلِيطٌ مِنْ فُتَاتِ الصُّخُورِ، وَقِطَعٍ صَغِيرَةٍ مِنْ بَقَايَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ الْمَيِّتَةِ.', ['التُّرْبَةُ', 'فُتَاتِ الصُّخُورِ', 'بَقَايَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ'], 1.05),
            ('هَذِهِ الْقِطَعُ تَصِيرُ جُزْءًا مِنَ التُّرْبَةِ، وَتُسَاعِدُ النَّبَاتَاتِ عَلَى النُّمُوِّ.', ['تُسَاعِدُ النَّبَاتَاتِ عَلَى النُّمُوِّ'], .75)],
           'مِمَّ تَتَكَوَّنُ التُّرْبَةُ؟ (صفحة ١٤٩)', 'من فتات الصخور، وقطع صغيرة من بقايا النباتات والحيوانات الميتة.',
           'القراءة الموجهة (ص١٤٨): اقرئي هدف القراءة، ثم كل نقرة تُظهر جملة من الكتاب تقرؤها الطالبات معًا، والكلمات الحمراء مفتاحية. ثم سؤال ✔ من الكتاب ص١٤٩.')

# ================================================================ 13. types (visual 10)
s = vis('types', 'أنواع التربة: تربة رملية، تربة طينية، تربة زراعية (سطحية). النقرة تُظهر جملة الكتاب (ص١٤٩).', 'صفحتا ١٤٨–١٤٩')
tb = px(s, 160, 905, 1600, 90, 'تَخْتَلِفُ التُّرَبُ فِي لَوْنِهَا وَمَلْمَسِهَا. التُّرْبَةُ الدَّاكِنَةُ تَحْتَفِظُ بِمَاءٍ أَكْثَرَ.', 17, '#FFFFFF', BROWN, '#FFFFFF', align='c', radius=.4, lw=2)
click(s, [tb, 'zoom', S(s, 'pop')])

# ================================================================ 13-b. video: soil types
video_slide('v_types', f'{ROOT}/vid/types.mp4', f'{ROOT}/vid/types.jpg', 10,
            'فيديو أنواع التربة (١٠ ثوانٍ): يعمل تلقائيًا، وتشرحه المعلمة. المرجع في العرض هو الكتاب (ص١٤٩): «التربة الداكنة تحتفظ بماء أكثر».')

# ================================================================ 14. book p149: guided reading
s = guided('أَقْرَأُ وَأَتَعَلَّمُ: أَنْوَاعُ التُّرْبَةِ', 'p149', 'صفحة ١٤٩', 'ابحثي في النص: فيمَ تختلف أنواع التربة؟',
           [('تَخْتَلِفُ التُّرَبُ فِي لَوْنِهَا وَمَلْمَسِهَا. التُّرْبَةُ الدَّاكِنَةُ تَحْتَفِظُ بِمَاءٍ أَكْثَرَ.', ['لَوْنِهَا وَمَلْمَسِهَا', 'الدَّاكِنَةُ تَحْتَفِظُ بِمَاءٍ أَكْثَرَ'], 1.05),
            ('بَعْضُ أَنْوَاعِ التُّرْبَةِ نَاعِمٌ، وَبَعْضُهَا الْآخَرُ خَشِنٌ فِيهِ الْكَثِيرُ مِنَ الْحَصَى.', ['نَاعِمٌ', 'خَشِنٌ'], .8),
            ('كَمَا أَنَّ بَعْضَهَا رَمْلِيٌّ، وَبَعْضَهَا الْآخَرَ طِينِيٌّ.', ['رَمْلِيٌّ', 'طِينِيٌّ'], .7)],
           'أَقْرَأُ الصُّورَةَ: أَصِفُ كُلَّ نَوْعٍ مِنْ أَنْوَاعِ التُّرْبَةِ.', 'تختلف الترب في لونها وملمسها: بعضها ناعم، وبعضها خشن فيه الكثير من الحصى، وبعضها رملي، وبعضها طيني.',
           'القراءة الموجهة (ص١٤٩): هدف القراءة، ثم الجمل نقرة نقرة، ثم «أقرأ الصورة» من الكتاب.')

# ================================================================ 15. compare (visual 11)
s = vis('compare', 'أقارن بين أنواع التربة: الجدول تملؤه الطالبات بالنقاش بعد الملاحظة. من كتابي (ص١٤٩): التربة الداكنة تحتفظ بماء أكثر، وبعضها ناعم وبعضها خشن فيه الكثير من الحصى.')
pass

# ================================================================ 16. formation (visual 12)
s = vis('formation', 'كيف تتكون التربة؟ صخور ← تتفتت إلى قطع صغيرة ← تختلط مع بقايا النباتات والحيوانات ← تتكون التربة. النقرة تُظهر عبارة الكتاب.', 'صفحة ١٥٠')
t16 = px(s, 330, 920, 1200, 75, 'تَحْتَاجُ التُّرْبَةُ إِلَى وَقْتٍ طَوِيلٍ لِتَتَكَوَّنَ', 18, '#FFFFFF', DGREEN, '#FFFFFF', align='c', radius=.5, lw=3)
click(s, [t16, 'zoom', S(s, 'chime')])

# ================================================================ 17. book p150: guided reading
s = guided('أَقْرَأُ وَأَتَعَلَّمُ: تَكَوُّنُ التُّرْبَةِ', 'p150', 'صفحة ١٥٠', 'ابحثي في النص: ماذا يحدث للصخور؟ ولبقايا النباتات؟',
           [('تَحْتَاجُ التُّرْبَةُ إِلَى وَقْتٍ طَوِيلٍ لِتَتَكَوَّنَ؛ حَيْثُ تَتَفَتَّتُ الصُّخُورُ وَالْمَعَادِنُ إِلَى قِطَعٍ أَصْغَرَ،', ['وَقْتٍ طَوِيلٍ', 'تَتَفَتَّتُ الصُّخُورُ'], 1.05),
            ('وَتَتَحَلَّلُ بَقَايَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ الْمَيِّتَةِ، لِتُصْبِحَ جُزْءًا مُغَذِّيًا فِي التُّرْبَةِ،', ['تَتَحَلَّلُ', 'جُزْءًا مُغَذِّيًا'], 1.05),
            ('مِمَّا يَجْعَلُ التُّرْبَةَ أَفْضَلَ لِلزِّرَاعَةِ.', ['أَفْضَلَ لِلزِّرَاعَةِ'], .62)],
           'كَيْفَ تَتَكَوَّنُ التُّرْبَةُ؟ (السُّؤَالُ الْأَسَاسِيُّ)', 'تتفتت الصخور والمعادن إلى قطع أصغر، وتتحلل بقايا النباتات والحيوانات الميتة، لتصبح جزءًا مغذيًا في التربة.',
           'القراءة الموجهة (ص١٥٠). بعدها شريحة طبقات التربة: الطبقة السطحية الأفضل لنمو النباتات (من الشكل في الكتاب).')

# ================================================================ 18. layers (visual 13)
s = vis('layers', 'طبقات التربة. السؤال من الكتاب (ص١٥١): أي طبقات التربة أفضل لزراعة النباتات؟ ملاحظة: الصورة تسمي الطبقة الوسطى، والكتاب يسميها «التربة تحت السطحية».', 'صفحتا ١٥٠–١٥١')
q = px(s, 40, 790, 1000, 85, '✔ أَيُّ طَبَقَاتِ التُّرْبَةِ أَفْضَلُ لِزِرَاعَةِ النَّبَاتَاتِ؟', 15, INK, '#FFFFFF', RED, align='c', radius=.4, lw=3)
a = px(s, 40, 885, 1000, 95, [[('الإجابة: ', '#FFF59D'), ('التربة السطحية؛ لأنها تحتوي على بقايا نباتات وحيوانات متحللة.', '#FFFFFF')]], 14, '#FFFFFF', DGREEN, '#FFFFFF', align='c', radius=.3, lw=2)
reveal(s, q, a, star(s, 7.0, 5.3, .55))

# ================================================================ 18-c. simulated dig: the soil layers (book p150)
s = D.slide(f'{ROOT}/art/bg.jpg', 'zoom'); s._name = 'simL'
tbox(s, 3.2, .2, 6.9, .85, 'تَجْرِبَةٌ مُحَاكِيَةٌ: طَبَقَاتُ التُّرْبَةِ', 28, '#FFFFFF', BROWN, '#FFFFFF', align='c', lw=3, radius=.4)
SIMG = lambda n: f'{ROOT}/sim/{n}.png'
SX, SY, SW = 4.75, 1.6, 4.4
SH = SW * 760 / 1000
k = SH / 760
pic(s, SIMG('section'), SX, SY, w=SW)
c1 = tbox(s, SX + .03, SY + 88 * k, SW - .06, 242 * k, 'أَحْفِرُ… 👇', 20, '#FFFFFF', '#9C8A76', '#FFFFFF', align='c', shape='rect', lw=1.5)
c2 = tbox(s, SX + .03, SY + 330 * k, SW - .06, 425 * k, 'أَحْفِرُ أَعْمَقَ… 👇', 20, '#FFFFFF', '#B5A48F', '#FFFFFF', align='c', shape='rect', lw=1.5)
shovel = pic(s, SIMG('shovel'), SX + SW - .55, SY - .55, w=.62)
plant = pic(s, SIMG('seedling'), SX + 1.6, SY - .58, w=1.05)
CARD = [(SY - .05, 'التُّرْبَةُ السَّطْحِيَّةُ', 'فِيهَا بَقَايَا نَبَاتَاتٍ وَحَيَوَانَاتٍ مُتَحَلِّلَةٌ', 'mag_top', '#4A2E1A'),
        (SY + 1.9, 'التُّرْبَةُ تَحْتَ السَّطْحِيَّةِ', 'تَحْتَ التُّرْبَةِ السَّطْحِيَّةِ', 'mag_sub', '#B5742E')]
cards = []
for y, nm, d, mg, col in CARD:
    bx = tbox(s, 9.4, y, 3.8, 1.75, '', 10, fill='#FFFFFF', line=col, lw=3, radius=.15)
    m = pic(s, SIMG(mg), 9.5, y + .27, w=1.2)
    t = tbox(s, 10.75, y + .1, 2.4, 1.55, [[(nm, col, 16)], [(d, INK, 13)]], 14, align='c', margin=.03)
    ar = tbox(s, 9.0, y + .6, .45, .45, '', 10, fill=GOLD, shape='arrow')
    cards.append((bx, m, t, ar))
BTN = ['١ أَحْفِرُ فِي التُّرْبَةِ', '٢ أَحْفِرُ أَعْمَقَ', '٣ أُلَاحِظُ الطَّبَقَةَ الْأُولَى بِالْعَدَسَةِ', '٤ أُلَاحِظُ الطَّبَقَةَ الثَّانِيَةَ بِالْعَدَسَةِ']
bs = [tbox(s, .35, 1.3 + i * .88, 3.95, .76, b, 16, '#FFFFFF', [BROWN, DBROWN, GREEN, '#C98A3A'][i], '#FFFFFF', align='c', lw=2.5, radius=.4, margin=.03) for i, b in enumerate(BTN)]
trigger_steps(s, bs[0], [shovel, ('spin', -25), S(s, 'whoosh')], [shovel, ('spin', 25)], [c1, 'out', S(s, 'pop')])
trigger_steps(s, bs[1], [shovel, ('spin', -25), S(s, 'whoosh')], [shovel, ('spin', 25)], [c2, 'out', S(s, 'pop')])
for b, (bx, m, t, ar) in zip(bs[2:], cards):
    trigger_steps(s, b, ([bx, 'zoom', S(s, 'sparkle')], [m, 'zoom'], [t, 'zoom'], [ar, 'fade']))
q = tbox(s, .35, 4.95, 3.95, .75, '✔ أَيُّ طَبَقَاتِ التُّرْبَةِ أَفْضَلُ لِزِرَاعَةِ النَّبَاتَاتِ؟', 16, INK, '#FFF6D6', GOLD, align='c', lw=2.5, radius=.3)
o1 = tbox(s, 2.45, 5.85, 1.85, .55, 'السَّطْحِيَّةُ 🌱', 15, INK, '#FFFFFF', GREEN, align='c', lw=2.5, radius=.5, margin=.02)
o2 = tbox(s, .35, 5.85, 2.0, .55, 'تَحْتَ السَّطْحِيَّةِ', 13, INK, '#FFFFFF', '#C98A3A', align='c', lw=2.5, radius=.5, margin=.02)
ok = tbox(s, 4.05, 5.65, .45, .45, '✔', 14, '#FFFFFF', '#27AE60', '#FFFFFF', shape='oval', align='c', margin=0)
no = tbox(s, 2.1, 5.65, .45, .45, '✘', 14, '#FFFFFF', '#D23B3B', '#FFFFFF', shape='oval', align='c', margin=0)
ans = tbox(s, 4.75, 6.1, 8.45, .85, [[('من كتابي ص١٥٠: ', '#FFF59D'), ('التُّرْبَةُ السَّطْحِيَّةُ هِيَ الْأَفْضَلُ لِنُمُوِّ النَّبَاتَاتِ؛ لِأَنَّهَا تَحْتَوِي عَلَى بَقَايَا نَبَاتَاتٍ وَحَيَوَانَاتٍ مُتَحَلِّلَةٍ.', '#FFFFFF')]], 15,
           fill=DGREEN, line='#FFFFFF', lw=2, radius=.25, margin=.05)
trigger_steps(s, o1, ([ok, 'zoom', S(s, 'chime')], [plant, 'rise']), ([ans, 'zoom', S(s, 'fanfare')], [star(s, 4.4, 5.9, .5), 'zoom']))
trigger_steps(s, o2, ([no, 'zoom', S(s, 'wrong')],))
sig(s)
notes(s, 'محاكاة طبقات التربة (ص١٥٠): ١ «أحفر» يحرك المجرفة ويكشف الطبقة الأولى، ٢ «أحفر أعمق» يكشف الطبقة الثانية، '
         '٣ و٤ تظهر الطبقة مكبّرة باسمها من الكتاب: التربة السطحية فيها بقايا نباتات وحيوانات متحللة، ثم التربة تحت السطحية. '
         'ثم سؤال الكتاب: تختار الطالبة الطبقة؛ «السطحية» ✔ وتنمو النبتة وتظهر جملة الكتاب، و«تحت السطحية» ✘. '
         'الكتاب يسمي طبقتين فقط؛ صورتكِ قبلها فيها «الطبقة الصخرية» أيضًا.')

# ================================================================ 18-a. video: soil layers
video_slide('v_layers', f'{ROOT}/vid/layers.mp4', f'{ROOT}/vid/layers.jpg', 10,
            'فيديو طبقات التربة (١٠ ثوانٍ): يعمل تلقائيًا، وتشرحه المعلمة. المرجع في العرض هو الكتاب (ص١٥٠): التربة السطحية والتربة تحت السطحية.')

# ================================================================ 18-b. book p151: humus guided reading
s = guided('أَقْرَأُ وَأَتَعَلَّمُ: الدُّبَالُ', 'p151', 'صفحة ١٥١', 'ابحثي في النص: ما الدبال؟',
           [('يُمْكِنُ أَنْ أُلَاحِظَ تَحَلُّلَ الْأَشْيَاءِ فِي التُّرْبَةِ مِنْ خِلَالِ التَّغَيُّرَاتِ الَّتِي تَحْدُثُ فِيهَا، وَذَلِكَ بِعَمَلِ كَوْمَةِ دُبَالٍ.', ['تَحَلُّلَ الْأَشْيَاءِ', 'كَوْمَةِ دُبَالٍ'], 1.05),
            ('الدُّبَالُ تُرْبَةٌ تَحْوِي الْكَثِيرَ مِنْ بَقَايَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ الْمُتَحَلِّلَةِ.', ['الدُّبَالُ', 'الْمُتَحَلِّلَةِ'], .8),
            ('هَذَا الْجِذْعُ الْمُتَآكِلُ وَالْمُتَعَفِّنُ سَيَتَحَلَّلُ وَيُصْبِحُ جُزْءًا مِنَ التُّرْبَةِ.', ['سَيَتَحَلَّلُ', 'جُزْءًا مِنَ التُّرْبَةِ'], .8)],
           'أَيُّ طَبَقَاتِ التُّرْبَةِ أَفْضَلُ لِزِرَاعَةِ النَّبَاتَاتِ؟', 'التربة السطحية؛ لأنها تحتوي على بقايا نباتات وحيوانات متحللة.',
           'القراءة الموجهة (ص١٥١): الدبال. نشاط الكتاب «أعمل كومة دبال» يُقترح واجبًا أو نشاطًا صفيًّا طويلًا (ملاحظة مرة في الأسبوع).', name='p151h')

# ================================================================ 19. book p151: humus + think talk write
s = bookslide('أُفَكِّرُ وَأَتَحَدَّثُ وَأَكْتُبُ', 'p151', 'صفحة ١٥١', 'ص١٥١: أسئلة الكتاب بنصها؛ اضغطي على السؤال لتظهر الإجابة. ثم «العلوم والصحة» واجبًا.')
QS = [('١- التَّتَابُعُ. مَا مَرَاحِلُ تَكَوُّنِ التُّرْبَةِ؟', 'تتفتت الصخور والمعادن إلى قطع أصغر ← تتحلل بقايا النباتات والحيوانات الميتة ← تصبح جزءًا من التربة.'),
      ('٢- أَتَحَدَّثُ. مَا الْأَنْوَاعُ الْمُخْتَلِفَةُ لِلتُّرْبَةِ؟', 'تربة رملية، وتربة طينية، وتربة زراعية (سطحية).'),
      ('٣- السُّؤَالُ الْأَسَاسِيُّ. كَيْفَ تَتَكَوَّنُ التُّرْبَةُ؟', 'تحتاج التربة إلى وقت طويل لتتكوّن؛ تتفتت الصخور والمعادن إلى قطع أصغر، وتتحلل بقايا النباتات والحيوانات الميتة، لتصبح جزءًا مغذيًا في التربة.')]
for i, (q_, a_) in enumerate(QS):
    qa(s, .4, 1.3 + i * 1.85, 7.5, q_, a_, qh=.62, ah=1.0, qsize=18, asize=14)

# ================================================================ 20. life and homeland (visual 14)
s = vis('link', 'ربط بالحياة والوطن: التربة الجيدة تساعد في زراعة النباتات وتدعم الأمن الغذائي في المملكة العربية السعودية.')

# ================================================================ 21. formative (visual 15)
s = vis('formative', 'تقويم تكويني: تضغط الطالبة على الدائرة تحت الإجابة. حسب نص الكتاب (ص١٤٩): «التربة الداكنة تحتفظ بماء أكثر» فالإجابة الزراعية (الداكنة). '
             'نبّهي إلى أن هذا ما يذكره الكتاب.', 'صفحة ١٤٩')
for x, ok in [(796, True), (1220, False), (1636, False)]:
    hot = px(s, x - 150, 800, 300, 200, '', 10, fill='#FFFFFF', alpha=1)
    if ok:
        m = px(s, x - 45, 905, 90, 90, '✔', 22, '#FFFFFF', '#27AE60', '#FFFFFF', shape='oval', align='c', margin=0)
        st = star(s, (x + 40) * F, 5.4, .6)
        trigger_steps(s, hot, ([m, 'zoom', S(s, 'chime')], [st, 'zoom', S(s, 'sparkle')]))
    else:
        m = px(s, x - 45, 905, 90, 90, '✘', 22, '#FFFFFF', '#D23B3B', '#FFFFFF', shape='oval', align='c', margin=0)
        trigger_steps(s, hot, ([m, 'zoom', S(s, 'wrong')],))
why = px(s, 560, 200, 1260, 70, 'من كتابي: التُّرْبَةُ الدَّاكِنَةُ تَحْتَفِظُ بِمَاءٍ أَكْثَرَ.', 15, '#FFFFFF', DGREEN, align='c', radius=.5)
click(s, [why, 'rise', S(s, 'pop')])

# ================================================================ 22. exit card (visual 16)
s = vis('exit', 'بطاقة الخروج: اسألي كل سؤال، ثم نقرة تُظهره مع إجابته على السطر.')
EX = [('١ مِمَّ تَتَكَوَّنُ التُّرْبَةُ؟', 'من فتات الصخور، وبقايا النباتات والحيوانات الميتة'), ('٢ اذْكُرِي نَوْعًا مِنْ أَنْوَاعِ التُّرْبَةِ', 'تربة رملية / تربة طينية / تربة زراعية'),
      ('٣ كَيْفَ تَتَكَوَّنُ التُّرْبَةُ؟', 'تتفتت الصخور، وتتحلل بقايا النباتات والحيوانات')]
for i, (q_, a_) in enumerate(EX):
    y = 545 + i * 140
    b = px(s, 700, y, 1050, 115, [[(q_ + ': ', RED, 16), (a_, DGREEN, 15)]], 15, fill='#FFFDF6', align='r', shape='rect', margin=.04)
    click(s, [b, 'fade', S(s, 'pop')])

# ---------------------------------------------------------------- strategy + target-skill badges on every slide
SK = {1: ('المهارة ١: مكونات التربة', GREEN), 2: ('المهارة ٢: أنواع التربة', '#C98A3A'), 3: ('المهارة ٣: كيف تتكون التربة', SKY)}
META = {'welcome': ('التهيئة – الترحيب', 0), 'title': ('التهيئة', 0), 'rules': ('إدارة الصف', 0), 'objectives': ('عرض الأهداف', 0),
        'map': ('خريطة الدرس', 0), 'mission': ('التشويق بالقصة', 1), 'p146': ('أنظر وأتساءل', 1), 'look': ('التعلم البصري – ألاحظ', 1),
        'vocab': ('بطاقات المفردات', 1), 'explore': ('الاستقصاء العملي', 1), 'p147': ('الاستقصاء – التعلم التعاوني', 1),
        'components': ('التعلم البصري', 1), 'p148': ('القراءة الموجهة', 1), 'types': ('الملاحظة والمقارنة', 2),
        'p149': ('القراءة الموجهة – أقرأ الصورة', 2), 'compare': ('المقارنة بالجداول', 2), 'formation': ('التتابع', 3),
        'p150': ('القراءة الموجهة', 3), 'layers': ('أقرأ الشكل', 3), 'p151h': ('القراءة الموجهة', 1), 'p151': ('فكّر – زاوج – شارك', 3),
        'link': ('الربط بالحياة والوطن', 0), 'formative': ('تقويم تكويني', 2), 'exit': ('تذكرة الخروج', 0), 'sim': ('تجربة محاكية', 1), 'sim2': ('محاكاة – أستكشف أكثر', 2), 'simL': ('محاكاة – أقرأ الشكل', 3), 'v_types': ('التعلم بالفيديو – ألاحظ', 2), 'v_layers': ('التعلم بالفيديو – أقرأ الشكل', 3)}
for s in D.slides:
    st, k = META[s._name]
    tbox(s, 2.35, 7.02, 3.9, .38, [[('الاستراتيجية: ', '#FFF59D', 12), (st, '#FFFFFF', 12)]], 12, fill=DBROWN, line='#FFFFFF', align='c', radius=.5, lw=1.5, margin=.02)
    lab, c = SK[k] if k else ('تهيئة وتقويم', '#7E57C2')
    tbox(s, 6.35, 7.02, 3.3, .38, lab, 12, '#FFFFFF', c, '#FFFFFF', align='c', radius=.5, lw=1.5, margin=.02)

D.save(OUT)
print('slides', len(D.slides))
