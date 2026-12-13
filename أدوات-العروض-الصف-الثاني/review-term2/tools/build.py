"""Grade 2 science term review «صناديق مهاراتي» as PowerPoint: two videos, the celebration stage with messages for the girls,
a wall of nine surprise boxes linked to their skill slides, balloon rounds, sticker prizes and a class certificate.
Questions are the term skills file (the same as the interactive review). Sounds are claps, pops and clicks only (no music)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "kit"))
from kit import *
import kit
kit.FONT = 'Sakkal Majalla'
kit.SCALE = 1.2

ROOT = sys.argv[1]; OUT = sys.argv[2]
A = lambda n: f'{ROOT}/art/{n}'
IM = lambda n: f'{ROOT}/img/{n}.png'
S = lambda s, n: snd(s, f'{ROOT}/snd/{n}.wav')
INK, TEAL, DTEAL, GOLD, PINK, GREEN, RED, CREAM = '#3A2340', '#2C6B63', '#1E5049', '#FFC93C', '#E85A8B', '#22A06B', '#E5484D', '#FFF8EC'
COL = ['#E85A8B', '#8E5BD8', '#3DA5E8', '#FFB020', '#2FBF97', '#F2709C', '#6C63FF', '#20A4B8', '#F28C28']
TEACHER = 'أ/ شامه البقمي'
D = Deck()
LINKS = []   # (shape, slide) hyperlinks resolved at the end


def sig(s):
    tbox(s, .18, 7.02, 2.0, .38, TEACHER, 13, DTEAL, '#FFFFFF', align='c', radius=.5, margin=.03)


def chrome(s, title, box=None, color=TEAL):
    tbox(s, 3.3, .2, 6.7, .82, title, 28 if len(title) < 26 else 23, '#FFFFFF', DTEAL, '#FFFFFF', align='c', lw=3, radius=.4)
    if box is not None:
        tbox(s, 10.6, .3, 2.55, .6, f'الصُّنْدُوقُ {"١٢٣٤٥٦٧٨٩"[box]}', 18, '#FFFFFF', COL[box], '#FFFFFF', align='c', radius=.5, lw=2)
        home = tbox(s, .2, .3, 2.6, .6, '◀ الصَّنَادِيقُ', 18, INK, GOLD, '#FFFFFF', align='c', radius=.5, lw=2)
        LINKS.append((home, 'wall'))
    sig(s)


def star(s, x, y, size=.55):
    return tbox(s, x, y, size, size * .92, '', 10, fill='#FFD54F', line='#D99A00', shape='star')


def option(s, x, y, w, h, text, ok, size=18, img=None):
    b = tbox(s, x, y, w, h, text, size, INK, '#FFFFFF', '#F0D5E3', align='c', lw=3.5, margin=.04, radius=.3)
    if img:
        q_ = min(.7, h - .16); pic(s, f'{ROOT}/img/sq/{img}.png', x + .1, y + (h - q_) / 2, w=q_, h=q_); b.text_frame.margin_left = Inches(q_ + .18)
    if ok:
        m = tbox(s, x + w - .32, y - .22, .55, .55, '✔', 17, '#FFFFFF', GREEN, '#FFFFFF', shape='oval', align='c', margin=0)
        trigger_steps(s, b, ([m, 'zoom', S(s, 'claps')], [star(s, x - .25, y - .25, .5), 'zoom']))
    else:
        m = tbox(s, x + w - .32, y - .22, .55, .55, '✘', 17, '#FFFFFF', RED, '#FFFFFF', shape='oval', align='c', margin=0)
        trigger_steps(s, b, ([m, 'zoom', S(s, 'thud')],))
    return b


def question(s, x, y, w, q, opts, ok, img=None, qsize=22, oh=.8, osize=19):
    """A question card and its options in one row (right to left)."""
    tbox(s, x, y, w - (1.6 if img else 0), .9, q, qsize, INK, '#FFFFFF', COLNOW, align='r', lw=3, radius=.25)
    if img:
        pic(s, IM(img), x + w - 1.5, y - .15, h=1.2, border='#FFFFFF')
    n = len(opts); gap = .2; ow = (w - gap * (n - 1)) / n
    for k, o in enumerate(opts):
        lab, im = (o if isinstance(o, tuple) else (o, None))
        option(s, x + w - (k + 1) * ow - k * gap, y + 1.08, ow, oh, lab, k in ok, osize, im)


def prize(s, i, y=6.1):
    """«افتحي الجائزة»: a sticker zooms in with applause."""
    b = tbox(s, 9.6, y, 3.5, .72, 'افْتَحِي الْجَائِزَةَ 🎁', 20, INK, GOLD, '#FFFFFF', align='c', radius=.5, lw=3)
    st = pic(s, A(f'st{i}.png'), 7.9, y - .9, w=1.6)
    trigger_steps(s, b, ([st, 'zoom', S(s, 'applause')],))


def video_slide(path, poster, secs, note):
    s = D.slide(None, 'fade')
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


# ================================================================ 1. cover
s = D.slide(A('bg.jpg'), 'fade')
pic(s, A('banner.png'), 0, 0, w=13.333)
tbox(s, 2.2, 3.35, 8.9, 1.25, 'صَنَادِيقُ مَهَارَاتِي', 54, '#FFFFFF', None, align='c')
tbox(s, 1.2, 4.55, 10.9, .7, 'مُرَاجَعَةُ الْعُلُومِ · الصَّفُّ الثَّانِي · مَهَارَاتُ الْفَتْرَةِ الثَّانِيَةِ', 21, GOLD, None, align='c')
for i in range(9):
    pic(s, A(f'gift{i}.png'), .55 + i * 1.38, 5.45, w=1.25)
sig(s)
notes(s, 'غلاف المراجعة. الأصوات في هذا العرض تصفيق وفرقعة ونقرات فقط، بدون موسيقى.')

# ================================================================ 2–3. the two videos
video_slide(A('thanks.mp4'), A('post1.jpg'), 10.03, 'المحطة الأولى: فيديو «شكرًا لجنودنا البواسل» (١٠ ثوانٍ) يعمل تلقائيًا.')
video_slide(A('expo.mp4'), A('post2.jpg'), 53.8, 'المحطة الثانية: فيديو «معرض يامال العز» (٥٤ ثانية) يعمل تلقائيًا.')

# ================================================================ 4. the celebration stage
s = D.slide(A('stage.jpg'), 'zoom')
for i in range(20):
    tbox(s, .3 + i * .64, .05 + abs(9.5 - i) * .015, .5, .5, '', 10, fill=COL[i % 9], shape='rect').rotation = 180
t1 = tbox(s, 1.5, .55, 10.3, 1.1, 'مَبْرُوكٌ! أَنْهَيْنَا الْمَنْهَجَ', 50, '#FFD54F', None, align='c')
t2 = tbox(s, 1.5, 1.55, 10.3, .6, 'يَا بَطَلَاتِ الْعُلُومِ… اضْغَطِي ظَرْفًا، فِيهِ كَلَامٌ لَكِ!', 22, '#FFFFFF', None, align='c')
MSG = ['أَنْتِ نَجْمَةُ صَفِّنَا، وَأَنَا فَخُورَةٌ بِكِ كَثِيرًا!', 'كُلُّ سُؤَالٍ أَجَبْتِهِ زَرَعَ فِي عَقْلِكِ شَجَرَةَ عِلْمٍ.', 'تَعَلَّمْتِ الْمَوَاطِنَ وَالسِّلْسِلَةَ الْغِذَائِيَّةَ… صِرْتِ عَالِمَةً صَغِيرَةً!',
       'فُضُولُكِ وَأَسْئِلَتُكِ أَجْمَلُ مَا فِي حِصَّةِ الْعُلُومِ.', 'تَعَاوُنُكِ مَعَ زَمِيلَاتِكِ جَعَلَ صَفَّنَا حَدِيقَةً جَمِيلَةً.', 'اسْتَمِرِّي فِي الِاكْتِشَافِ… الْعَالَمُ يَنْتَظِرُ اكْتِشَافَاتِكِ!',
       'شُكْرًا لِأَنَّكِ كُنْتِ مُجْتَهِدَةً طَوَالَ الْفَصْلِ.', 'أَنْتِ قَادِرَةٌ عَلَى تَحْقِيقِ كُلِّ مَا تَحْلُمِينَ بِهِ.', 'ابْتِسَامَتُكِ فِي الْحِصَّةِ تُفْرِحُ قَلْبَ مُعَلِّمَتِكِ.', 'أُحِبُّكُنَّ يَا عَالِمَاتِي… مُعَلِّمَتُكُنَّ أ/ شامه البقمي']
EC = ['#FFE08A', '#FFC1D9', '#C9E6FF', '#C8F2E2', '#E3D4FF']
for i, m in enumerate(MSG):
    x = 10.75 - (i % 5) * 2.5; y = 2.35 + (i // 5) * 2.2
    card = tbox(s, x, y, 2.3, 2.0, m, 17, INK, '#FFF8E1', GOLD, align='c', lw=3, radius=.15, margin=.08)
    env = tbox(s, x, y, 2.3, 2.0, '', 10, fill=EC[i % 5], line=INK, lw=2.5, radius=.08)
    heart = tbox(s, x + .85, y + .75, .6, .55, '', 10, fill=RED, line='#FFFFFF', shape='heart', lw=2)
    num = tbox(s, x + 1.8, y + .1, .42, .42, '١٢٣٤٥٦٧٨٩٠'[i] if i < 9 else '١٠', 14, '#FFFFFF', PINK, align='c', shape='oval', margin=0)
    trigger_steps(s, heart, ([env, 'out', S(s, 'pop')], [heart, 'out'], [num, 'out']), ([card, 'zoom', S(s, 'claps')],))
    trigger_steps(s, env, ([env, 'out', S(s, 'pop')], [heart, 'out'], [num, 'out']), ([card, 'zoom', S(s, 'claps')],))
cl = pic(s, A('curt_l.jpg'), 0, 0, w=6.67, h=7.5); cr = pic(s, A('curt_r.jpg'), 6.66, 0, w=6.67, h=7.5)
ct = tbox(s, 3.2, 3.0, 6.9, 1.2, 'مُفَاجَأَةٌ خَلْفَ السِّتَارَةِ…', 40, '#FFD54F', None, align='c')
click(s, ([ct, 'out'], [cl, ('move', -.5, 0), S(s, 'applause')], [cr, ('move', .5, 0)]))
sig(s)
notes(s, 'مسرح الاحتفال: النقرة الأولى تفتح الستارة مع تصفيق. ثم تضغط كل طالبة على ظرف (أو على القلب) فيُفتح وتظهر العبارة الموجهة لها.')
STAGE = s

# ================================================================ 4-b. the skills of this review
s = D.slide(A('bg.jpg'), 'push'); SKILLS = s
tbox(s, 3.0, .2, 7.3, .9, 'مَهَارَاتِي فِي هَذِهِ الْمُرَاجَعَةِ', 28, '#FFFFFF', DTEAL, GOLD, align='c', lw=3, radius=.4)
SK = ['أُعَرِّفُ الْمَوْطِنَ، وَأُمَيِّزُ الْمَوْطِنَ الْمَائِيَّ.', 'أَرْبِطُ كُلَّ مَخْلُوقٍ حَيٍّ بِمَوْطِنِهِ الْمُنَاسِبِ.', 'أُوَضِّحُ حَاجَاتِ الْمَخْلُوقَاتِ الْحَيَّةِ لِلْمَاءِ وَالْحِمَايَةِ.',
      'أُمَيِّزُ بَيْنَ الْمُنْتِجِ وَالْمُسْتَهْلِكِ.', 'أُرَتِّبُ مَخْلُوقَاتٍ فِي سِلْسِلَةٍ غِذَائِيَّةٍ.', 'أَذْكُرُ كَيْفَ تَتَلَاءَمُ الْحَيَوَانَاتُ مَعَ مَوَاطِنِهَا.',
      'أَصِفُ الْغَابَاتِ فِي الْخَرِيفِ وَالْغَابَةَ الْمَطِيرَةَ.', 'أَصِفُ الصَّحْرَاءَ الْحَارَّةَ وَالْغَابَةَ الْمَطِيرَةَ وَالْمِنْطَقَةَ الْقُطْبِيَّةَ.', 'أَتَعَرَّفُ أَشْكَالَ سَطْحِ الْأَرْضِ: الْجَبَلَ وَالْوَادِيَ وَالسَّهْلَ.']
SK_ROWS = []
for i, k in enumerate(SK):
    c, r = i % 2 if i < 8 else 0, i // 2 if i < 8 else 4
    x = 6.75 - c * 6.35 if i < 8 else 3.6; y = 1.3 + r * 1.1
    w = 6.15
    row = tbox(s, x, y, w, .95, [[(f'{"١٢٣٤٥٦٧٨٩"[i]}  ', COL[i], 22), (k, INK, 17)]], 17, fill='#FFFFFF', line=COL[i], lw=3, radius=.25, margin=.1)
    row.text_frame.margin_left = Inches(.8)
    m = tbox(s, x + .12, y + .2, .55, .55, '✔', 17, '#FFFFFF', GREEN, '#FFFFFF', shape='oval', align='c', margin=0)
    trigger_steps(s, row, ([m, 'zoom', S(s, 'claps')],))
go = tbox(s, 10.0, 6.95, 3.15, .45, 'إِلَى الصَّنَادِيقِ ◀', 16, INK, GOLD, '#FFFFFF', align='c', radius=.5, lw=1.5, margin=.02)
LINKS.append((go, 'wall'))
sig(s)
notes(s, 'مهارات المراجعة (من ملف تقويم مهارات الفترة الثانية): اقرئيها مع الطالبات قبل الصناديق. '
         'بعد المراجعة ارجعي لهذه الشريحة: اضغطي كل مهارة أتقنتها الطالبات فتظهر ✔ مع تصفيق (تقويم ذاتي). المهارة رقم كل صندوق.')

# ================================================================ 5. the wall of boxes
WALL = D.slide(A('bg.jpg'), 'fade')
s = WALL
tbox(s, 3.0, .2, 7.3, .9, 'صَنَادِيقُ مَهَارَاتِي', 36, '#FFFFFF', DTEAL, GOLD, align='c', lw=3, radius=.4)
tbox(s, 2.0, 1.15, 9.3, .5, 'اخْتَارِي صُنْدُوقًا… فِي كُلِّ صُنْدُوقٍ مَهَارَةٌ وَلُعْبَةٌ وَجَائِزَةٌ!', 19, '#FFFFFF', None, align='c')
NAMES = ['الْمَوْطِنُ', 'كُلُّ مَخْلُوقٍ وَمَوْطِنُهُ', 'حَاجَاتُ الْمَخْلُوقَاتِ', 'الْمُنْتِجُ وَالْمُسْتَهْلِكُ', 'السِّلْسِلَةُ الْغِذَائِيَّةُ', 'حَيَوَانَاتٌ وَمَوَاطِنُ', 'الْغَابَاتُ', 'أَصِفُ الْمَوَاطِنَ', 'أَشْكَالُ سَطْحِ الْأَرْضِ']
WALL_TILES = []
for i, n in enumerate(NAMES):
    c, r = i % 3, i // 3
    x = 9.05 - c * 4.05; y = 1.75 + r * 1.75
    tile = tbox(s, x, y, 3.85, 1.6, '', 10, fill='#FFFFFF', line=COL[i], lw=4, radius=.15)
    pic(s, A(f'gift{i}.png'), x + 2.45, y + .15, h=1.3)
    tbox(s, x + .1, y + .2, 2.4, 1.2, [[(f'{"١٢٣٤٥٦٧٨٩"[i]} ', COL[i], 26)], [(n, INK, 19)]], 19, align='c', margin=.02)
    hot = tbox(s, x, y, 3.85, 1.6, '', 10, fill='#FFFFFF', alpha=1, radius=.15)
    WALL_TILES.append(hot)
sig(s)
notes(s, 'لوحة الصناديق: اضغطي على أي صندوق فينتقل العرض إلى مهارته. في كل شريحة زر «الصناديق» للرجوع إلى هنا.')

# ================================================================ boxes
FIRST = {}
def box_slide(i, title=None):
    global COLNOW
    COLNOW = COL[i]
    s = D.slide(A('bg.jpg'), 'zoom')
    pnl = tbox(s, .3, 1.2, 12.73, 5.65, '', 10, fill='#FFFFFF', line=COL[i], lw=4, radius=.06)
    chrome(s, title or NAMES[i], i)
    FIRST.setdefault(i, s)
    return s


# 1 habitat
s = box_slide(0)
question(s, .6, 1.45, 12.1, 'الْمَكَانُ الَّذِي يَعِيشُ فِيهِ الْمَخْلُوقُ الْحَيُّ وَيَحْصُلُ مِنْهُ عَلَى حَاجَاتِهِ يُسَمَّى:', ['الْغِذَاءَ', 'الْمَوْطِنَ', 'الْهَوَاءَ'], [1], 'lake_tree')
question(s, .6, 3.65, 12.1, 'أَيُّ الْأَمَاكِنِ الْآتِيَةِ يُعَدُّ مَوْطِنًا مَائِيًّا؟', [('الصَّحْرَاءُ', 'desert'), ('الْغَابَةُ', 'forest'), ('الْبُحَيْرَةُ', 'lake')], [2])
prize(s, 0)
notes(s, 'الصندوق ١ – الموطن. الصحيح ✔ مع تصفيق، والخطأ ✘. ثم «افتحي الجائزة».')

# 2 creatures and their habitats
s = box_slide(1)
HAB = [('الْبُحَيْرَةُ', 'lake'), ('الصَّحْرَاءُ', 'desert'), ('الْغَابَةُ', 'forest')]
for k, (a, img, ok) in enumerate([('أَيْنَ يَعِيشُ الْغَزَالُ؟', 'gazelle', [1, 2]), ('أَيْنَ يَعِيشُ الدُّبُّ؟', 'bear', [2]), ('أَيْنَ تَعِيشُ الْبَطَّةُ؟', 'duck', [0])]):
    y = 1.45 + k * 1.5
    pic(s, IM(img), 11.3, y, h=1.25, border='#FFFFFF')
    tbox(s, 8.2, y + .2, 3.0, .85, a, 22, INK, '#FFFFFF', COLNOW, align='c', lw=3, radius=.25)
    for j, (lab, im) in enumerate(HAB):
        option(s, 5.45 - j * 2.6, y + .15, 2.45, .95, lab, j in ok, 17, im)
prize(s, 1)
notes(s, 'الصندوق ٢ – كل مخلوق وموطنه (الغزال يُقبل في الصحراء أو الغابة، كما في ورقة التقويم).')

# 3 needs
s = box_slide(2)
pic(s, IM('nest'), .7, 1.55, h=2.0, border='#FFFFFF')
for k, (q, ok) in enumerate([('تَسْتَخْدِمُ بَعْضُ الْحَيَوَانَاتِ الْأَشْجَارَ مِنْ أَجْلِ الِاخْتِبَاءِ وَالْحِمَايَةِ.', 0), ('لَا تَحْتَاجُ الْمَخْلُوقَاتُ الْحَيَّةُ إِلَى الْمَاءِ لِتَعِيشَ.', 1)]):
    y = 1.55 + k * 2.1
    tbox(s, 3.6, y, 9.1, .9, q, 22, INK, '#FFFFFF', COLNOW, align='r', lw=3, radius=.25)
    option(s, 8.4, y + 1.05, 2.0, .8, 'صَحٌّ ✓', ok == 0, 22)
    option(s, 6.2, y + 1.05, 2.0, .8, 'خَطَأٌ ✗', ok == 1, 22)
prize(s, 2)
notes(s, 'الصندوق ٣ – حاجات المخلوقات: صح أو خطأ.')


# balloon rounds
def balloons(i, q, opts, ok, img=None, last=True):
    s = box_slide(i)
    tbox(s, .6, 1.4, 12.1 - (1.9 if img else 0), 1.0, 'فَرْقِعِي بَالُونَ: ' + q, 24, INK, '#FFFFFF', COLNOW, align='r', lw=3, radius=.25)
    if img:
        pic(s, IM(img), 10.9, 1.3, h=1.3, border='#FFFFFF')
    BC = ['#E85A8B', '#3DA5E8', '#8E5BD8']
    for k, o in enumerate(opts):
        x = 8.7 - k * 3.85
        line = s.shapes.add_connector(1, Inches(x + 1.45), Inches(5.45), Inches(x + 1.5), Inches(6.6)); line.line.color.rgb = rgb('#9a8aa0')
        b = tbox(s, x, 2.7, 2.9, 2.8, o, 22, '#FFFFFF', BC[k], '#FFFFFF', shape='oval', align='c', lw=3)
        if k in ok:
            yes = tbox(s, x + .3, 3.65, 2.3, .9, 'أَحْسَنْتِ!', 22, '#FFFFFF', GREEN, '#FFFFFF', align='c', radius=.5)
            trigger_steps(s, b, ([b, 'out', S(s, 'pop')], [line, 'out']), ([yes, 'zoom', S(s, 'claps')], [star(s, x + 1.15, 2.85, .6), 'zoom']))
        else:
            trigger_steps(s, b, [b, ('spin', 12), S(s, 'thud')], [b, ('spin', -24)], [b, ('spin', 12)])
    if last:
        prize(s, i)
    return s


balloons(3, 'الْمَخْلُوقُ الْحَيُّ الَّذِي يَصْنَعُ غِذَاءَهُ بِنَفْسِهِ', ['الْمُسْتَهْلِكُ', 'الْمُنْتِجُ', 'السِّلْسِلَةُ الْغِذَائِيَّةُ'], [1], last=False)
notes(D.slides[-1], 'الصندوق ٤ (١/٢): البالون الصحيح ينفجر مع تصفيق، والخطأ يهتز.')
balloons(3, 'انْتِقَالُ الْغِذَاءِ مِنْ مَخْلُوقٍ حَيٍّ إِلَى آخَرَ', ['السِّلْسِلَةُ الْغِذَائِيَّةُ', 'الْمُنْتِجُ', 'الْمُسْتَهْلِكُ'], [0])
notes(D.slides[-1], 'الصندوق ٤ (٢/٢)، ثم «افتحي الجائزة».')

# 5 food chain
s = box_slide(4)
tbox(s, .6, 1.4, 12.1, .9, 'رَتِّبِي السِّلْسِلَةَ الْغِذَائِيَّةَ: مَنْ يُؤْكَلُ أَوَّلًا ثُمَّ مَنْ يَأْكُلُهُ؟ اضْغَطِي كُلَّ مَخْلُوقٍ لِيَظْهَرَ تَرْتِيبُهُ.', 21, INK, '#FFFFFF', COLNOW, align='r', lw=3, radius=.25)
CH = [('جَرَادَةٌ', 'grasshopper', 2), ('ثُعْبَانٌ', 'snake', 4), ('عُشْبٌ', 'grass', 1), ('ضِفْدَعٌ', 'frog', 3)]
for k, (n, img, pos) in enumerate(CH):
    x = 9.75 - k * 3.0
    card = tbox(s, x, 2.5, 2.7, 2.45, '', 10, fill='#FFFFFF', line='#F0D5E3', lw=4, radius=.12)
    pic(s, IM(img), x + .45, 2.6, h=1.6)
    tbox(s, x, 4.25, 2.7, .6, n, 22, INK, align='c', margin=0)
    badge = tbox(s, x + 2.1, 2.25, .7, .7, '١٢٣٤'[pos - 1], 24, '#FFFFFF', COLNOW, '#FFFFFF', shape='oval', align='c', margin=0)
    trigger_steps(s, card, ([badge, 'zoom', S(s, 'click')],))
chain = tbox(s, .6, 5.15, 7.2, .7, 'عُشْبٌ ← جَرَادَةٌ ← ضِفْدَعٌ ← ثُعْبَانٌ', 26, '#FFFFFF', GREEN, '#FFFFFF', align='c', radius=.5, lw=2)
show = tbox(s, 7.95, 5.15, 1.5, .7, 'الْحَلُّ', 20, INK, '#FFFFFF', COLNOW, align='c', radius=.5, lw=3)
trigger_steps(s, show, ([chain, 'zoom', S(s, 'claps')],))
prize(s, 4)
notes(s, 'الصندوق ٥ – السلسلة الغذائية: تقول الطالبة الترتيب، ثم اضغطي كل مخلوق ليظهر رقمه، و«الحل» يُظهر السلسلة كاملة.')

# 6 animals and habitats
s = box_slide(5)
question(s, .6, 1.45, 12.1, 'أَيُّ الْحَيَوَانَاتِ الْآتِيَةِ تَعِيشُ فِي الْمِنْطَقَةِ الْقُطْبِيَّةِ؟', ['الدُّبُّ الْقُطْبِيُّ', 'الْجَمَلُ', 'الْبَبَّغَاءُ'], [0], 'polar')
question(s, .6, 3.65, 12.1, 'مَا الَّذِي يُسَاعِدُ الْجَمَلَ عَلَى السَّيْرِ فَوْقَ الرِّمَالِ؟', ['الْأَجْنِحَةُ', 'الزَّعَانِفُ', 'الْأَقْدَامُ الْعَرِيضَةُ'], [2], 'camel')
prize(s, 5)
notes(s, 'الصندوق ٦ – حيوانات ومواطن.')

# 7 forests
s = box_slide(6)
question(s, .6, 1.45, 12.1, 'مَاذَا يَحْدُثُ لِمُعْظَمِ أَشْجَارِ الْغَابَاتِ فِي فَصْلِ الْخَرِيفِ؟', ['تَعِيشُ فِي الْمَاءِ', 'يَتَغَيَّرُ لَوْنُ أَوْرَاقِهَا وَتَتَسَاقَطُ', 'تَنْمُو بِلَا أَوْرَاقٍ'], [1], 'autumn', osize=17)
question(s, .6, 3.65, 12.1, 'تَتَمَيَّزُ الْغَابَةُ الْمَطِيرَةُ بِأَنَّهَا:', ['تَتَسَاقَطُ عَلَيْهَا الْأَمْطَارُ كُلَّ يَوْمٍ تَقْرِيبًا', 'تَخْلُو مِنَ الْأَشْجَارِ', 'أَمْطَارُهَا قَلِيلَةٌ جِدًّا'], [0], 'rain', osize=16)
prize(s, 6)
notes(s, 'الصندوق ٧ – الغابات.')

# 8 describe the habitats
s = box_slide(7)
H3 = [('الصَّحْرَاءُ الْحَارَّةُ', 'desert2'), ('الْغَابَةُ الْمَطِيرَةُ', 'rain2'), ('الْمِنْطَقَةُ الْقُطْبِيَّةُ', 'polar2')]
for k, (d, ok) in enumerate([('مَوْطِنٌ تَتَسَاقَطُ عَلَيْهِ الْأَمْطَارُ كُلَّ يَوْمٍ تَقْرِيبًا', 1), ('مِنْطَقَةٌ شَدِيدَةُ الْبُرُودَةِ', 2), ('مَوْطِنٌ حَارٌّ جَافٌّ، أَمْطَارُهُ قَلِيلَةٌ جِدًّا', 0)]):
    y = 1.45 + k * 1.5
    tbox(s, 8.0, y + .1, 4.7, 1.1, d, 20, INK, '#FFFFFF', COLNOW, align='r', lw=3, radius=.25)
    for j, (lab, im) in enumerate(H3):
        option(s, 5.3 - j * 2.55, y + .15, 2.45, 1.0, lab, j == ok, 15, im)
prize(s, 7)
notes(s, 'الصندوق ٨ – أصف المواطن: لكل وصف موطنه.')

# 9 land forms (three balloon rounds)
balloons(8, 'أَرْضٌ مُرْتَفِعَةٌ وَلَهَا قِمَّةٌ', ['السَّهْلُ', 'الْوَادِي', 'الْجَبَلُ'], [2], 'mountain', last=False)
balloons(8, 'أَرْضٌ مُنْخَفِضَةٌ تَمْتَدُّ بَيْنَ الْجِبَالِ وَالتِّلَالِ', ['الْوَادِي', 'الْجَبَلُ', 'السَّهْلُ'], [0], 'valley', last=False)
balloons(8, 'أَرْضٌ وَاسِعَةٌ وَمُنْبَسِطَةٌ', ['الْجَبَلُ', 'السَّهْلُ', 'الْوَادِي'], [1], 'plain')
notes(D.slides[-1], 'الصندوق ٩ (٣/٣)، ثم «افتحي الجائزة».')

# ================================================================ certificate
s = D.slide(A('bg.jpg'), 'zoom'); CERT = s
tbox(s, .8, .5, 11.73, 6.4, '', 10, fill='#FFFBFD', line=PINK, lw=6, radius=.08)
tbox(s, 1.5, .75, 10.3, .6, 'شَهَادَةُ الصَّفِّ', 24, INK, None, align='c')
tbox(s, 1.5, 1.3, 10.3, 1.2, 'أَتْقَنَّا مَهَارَاتِنَا!', 58, PINK, None, align='c')
tbox(s, 1.5, 2.55, 10.3, .7, 'فَتَحْنَا الصَّنَادِيقَ التِّسْعَةَ، وَرَاجَعْنَا مَهَارَاتِ الْفَتْرَةِ الثَّانِيَةِ بِنَجَاحٍ.', 24, INK, None, align='c')
sts = [pic(s, A(f'st{i}.png'), 1.55 + i * 1.12, 3.45, w=1.0) for i in range(9)]
tbox(s, 1.5, 4.75, 10.3, .8, 'أَحْسَنْتُنَّ يَا بَطَلَاتِ الْعُلُومِ!', 32, INK, None, align='c')
tbox(s, 5.0, 5.75, 3.3, .55, TEACHER, 20, DTEAL, align='c')
click(s, tuple([st, 'zoom', S(s, 'applause')] if k == 0 else [st, 'zoom'] for k, st in enumerate(sts)))
sig(s)
notes(s, 'الشهادة: نقرة تُظهر الملصقات التسعة مع تصفيق.')

# ---------------------------------------------------------------- links: wall tiles → first slide of each box, home buttons → wall, a cert button on the wall
for i, hot in enumerate(WALL_TILES):
    link(hot, FIRST[i])
for sp, _ in LINKS:
    link(sp, WALL)
sb = tbox(WALL, 6.9, 7.0, 3.0, .42, 'الْمَهَارَاتُ ✔', 15, INK, '#FFFFFF', GOLD, align='c', radius=.5, lw=1.5, margin=.02)
link(sb, SKILLS)
cb = tbox(WALL, 10.2, 7.0, 3.0, .42, 'الشَّهَادَةُ 🏆', 15, INK, GOLD, '#FFFFFF', align='c', radius=.5, lw=1.5, margin=.02)
link(cb, CERT)
D.save(OUT)
print('slides', len(D.slides))
