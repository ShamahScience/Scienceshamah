"""Chapter 6 review on the book pages themselves (pp. 154–158): each answer box of the book is covered by «؟»;
a click removes the cover so the book's own answer shows, with claps and a word of encouragement for the girl who answered."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "kit"))
from kit import *
import kit
kit.FONT = 'Sakkal Majalla'
kit.SCALE = 1.2

ROOT = sys.argv[1]; REV = sys.argv[2]; OUT = sys.argv[3]
A = lambda n: f'{REV}/art/{n}'
PG = lambda n: f'{ROOT}/pg/{n}.png'
S = lambda s, n: snd(s, f'{REV}/snd/{n}.wav')
J = json.load(open(f'{ROOT}/pg/boxes.json'))
INK, DTEAL, GOLD, PINK, GREEN, RED, ORANGE, BLUE = '#3A2340', '#1E5049', '#FFC93C', '#E85A8B', '#22A06B', '#E5484D', '#E8792B', '#2B4FA0'
TEACHER = 'أ/ شامه البقمي'
CHEER = ['أَحْسَنْتِ يَا عَالِمَةُ!', 'رَائِعَةٌ! إِجَابَةٌ صَحِيحَةٌ', 'مُمْتَازَةٌ! أَنْتِ بَطَلَةٌ', 'إِجَابَةٌ ذَكِيَّةٌ!', 'مَا شَاءَ اللهُ عَلَيْكِ!', 'أَبْدَعْتِ!', 'فَخُورَةٌ بِكِ!', 'نَجْمَةُ الْعُلُومِ!']
D = Deck()
n_cheer = [0]


def chrome(s, title, page):
    tbox(s, 3.3, .18, 6.7, .8, title, 26 if len(title) < 28 else 22, '#FFFFFF', DTEAL, GOLD, align='c', lw=3, radius=.4)
    tbox(s, 10.6, .3, 2.5, .56, page, 17, '#FFFFFF', ORANGE, '#FFFFFF', align='c', radius=.5, lw=2)
    tbox(s, .18, 7.02, 2.0, .38, TEACHER, 13, DTEAL, '#FFFFFF', align='c', radius=.5, margin=.03)


def page_slide(name, title, page, area=(3.2, 1.15, 9.85, 5.75), cover_text='؟', note='', wide=False):
    if wide:
        area = (.3, 1.1, 12.73, 5.85)
    s = D.slide(A('bg.jpg'), 'push')
    chrome(s, title, page)
    # the encouragement corner
    if not wide:
        tbox(s, .25, 1.15, 2.75, 5.75, '', 10, fill='#FFFFFF', line=GOLD, lw=3, radius=.1)
        tbox(s, .35, 1.3, 2.55, 1.2, 'اضْغَطِي عَلَى ❓ لِتَظْهَرَ إِجَابَةُ الْكِتَابِ', 17, INK, align='c', margin=.04)
        pic(s, A('st0.png'), .95, 2.7, w=1.35)
    CX, CY = (.35, 4.3) if not wide else (5.4, 5.75)
    W, H = J[name]['size']
    ax, ay, aw, ah = area
    k = min(aw / W, ah / H); w, h = W * k, H * k
    x0 = ax + (aw - w) / 2; y0 = ay + (ah - h) / 2
    im = pic(s, PG(name), x0, y0, w=w, h=h)
    im.line.color.rgb = rgb('#FFFFFF'); im.line.width = Pt(4)
    for b in J[name]['boxes']:
        bx, by, bw, bh = x0 + (b[0] - 3) * k, y0 + (b[1] - 3) * k, (b[2] - b[0] + 6) * k, (b[3] - b[1] + 6) * k
        big = bh > .9
        cov = tbox(s, bx, by, bw, bh, cover_text if big else '؟', 22 if big else min(20, max(13, bh * 40)), BLUE, '#EAF2FF', BLUE,
                   align='c', lw=2, dash=True, radius=.2, margin=.01)
        msg = CHEER[n_cheer[0] % len(CHEER)]; n_cheer[0] += 1
        ch = tbox(s, CX, CY, 2.55, 1.2, msg, 22, '#FFFFFF', GREEN, '#FFFFFF', align='c', radius=.3, lw=2)
        stx = star(s, CX + 2.1, CY - .25, .55)
        trigger_steps(s, cov, ([cov, 'out', S(s, 'claps')], [ch, 'zoom'], [stx, 'zoom']), ([ch, 'pulse'],), ([ch, 'out'], [stx, 'out']))
    notes(s, note)
    return s, (x0, y0, k)


def star(s, x, y, size=.55):
    return tbox(s, x, y, size, size * .92, '', 10, fill='#FFD54F', line='#D99A00', shape='star')


# ================================================================ 1. cover
s = D.slide(A('bg.jpg'), 'fade')
tbox(s, .8, 1.2, 11.7, 1.3, 'مُرَاجَعَةُ الْفَصْلِ السَّادِسِ مِنْ كِتَابِي', 38, '#FFFFFF', None, align='c')
tbox(s, .8, 2.45, 11.7, .9, 'مَوَارِدُ الْأَرْضِ · صَفَحَاتُ ١٥٤–١٥٨', 32, GOLD, None, align='c')
tbox(s, 2.6, 3.7, 8.1, 1.2, 'نَحُلُّ عَلَى صَفَحَاتِ الْكِتَابِ نَفْسِهَا… اضْغَطِي عَلَى ❓ لِتَظْهَرَ الْإِجَابَةُ كَمَا فِي الْكِتَابِ!', 22, INK, '#FFFFFF', GOLD, align='c', lw=3, radius=.3)
for i, n in enumerate((0, 2, 3, 4, 8)):
    pic(s, A(f'st{n}.png'), 3.2 + i * 1.45, 5.2, w=1.2)
tbox(s, .18, 7.02, 2.0, .38, TEACHER, 13, DTEAL, '#FFFFFF', align='c', radius=.5, margin=.03)
notes(s, 'مراجعة الفصل السادس على صفحات الكتاب (١٥٤–١٥٨). كل إجابة مغطاة بـ «؟»؛ تجيب الطالبة ثم اضغطي «؟» فتظهر إجابة الكتاب مع تصفيق وعبارة تشجيع.')

# ================================================================ 2–7. the book sections
page_slide('vocab', 'الْمُفْرَدَاتُ', 'صفحة ١٥٤', note='المفردات (ص١٥٤): اضغطي «؟» بعد إجابة الطالبة. الإجابات: ١ المعادن، ٢ الصخور، ٣ الدبال، ٤ التربة، ٥ الموارد الطبيعية.')
page_slide('q67', 'الْمَهَارَاتُ وَالْأَفْكَارُ الْعِلْمِيَّةُ: ٦ وَ٧', 'صفحة ١٥٥', cover_text='❓ الْإِجَابَةُ', wide=True,
           note='السؤالان ٦ و٧ (ص١٥٥): إجابة كل سؤال في المربع الذي بجانب الصفحة كما في الكتاب.')
page_slide('q89', 'مُشْكِلَةٌ وَحَلٌّ · الْفِكْرَةُ الْعَامَّةُ', 'صفحة ١٥٥', cover_text='❓ الْإِجَابَةُ', wide=True,
           note='السؤال ٨ (المربع الأيمن) والسؤال ٩ الفكرة العامة (المربع الأيسر)، ص١٥٥.')
s, (x0, y0, k) = page_slide('table', 'تَقْوِيمُ الْأَدَاءِ: خَصَائِصُ التُّرْبَةِ', 'صفحة ١٥٧',
                            note='تقويم الأداء «خصائص التربة» (ص١٥٧): اضغطي «؟» في كل خانة بعد وصف الطالبات للتربة.')
for (yy, lab) in [(160, 'جَافَّةٌ أَمْ رَطْبَةٌ'), (222, 'حَجْمُ الْفُتَاتِ')]:
    tbox(s, x0 + 482 * k, y0 + yy * k, 186 * k, 56 * k, lab, 20, '#5B3A1E', None, align='c', margin=0)
page_slide('test1', 'نَمُوذَجُ اخْتِبَارٍ ١', 'صفحة ١٥٨', note='نموذج اختبار ١ (ص١٥٨): الإجابة (د) تسع صخور قاسية.')
page_slide('test2', 'نَمُوذَجُ اخْتِبَارٍ ٢', 'صفحة ١٥٨', note='نموذج اختبار ٢ (ص١٥٨): الإجابة (د) بقايا نباتات وحيوانات متحللة.')

# ================================================================ 8. closing
s = D.slide(A('bg.jpg'), 'zoom')
tbox(s, .8, .6, 11.73, 6.2, '', 10, fill='#FFFBFD', line=PINK, lw=6, radius=.08)
tbox(s, 1.5, 1.0, 10.3, 1.2, 'أَتْقَنَّا مُرَاجَعَةَ الْفَصْلِ السَّادِسِ!', 36, PINK, None, align='c')
tbox(s, 1.5, 2.3, 10.3, .7, 'حَلَلْنَا صَفَحَاتِ الْكِتَابِ كُلَّهَا… أَحْسَنْتُنَّ يَا عَالِمَاتِي!', 22, INK, None, align='c')
sts = [pic(s, A(f'st{i}.png'), 2.0 + j * 1.9, 3.3, w=1.5) for j, i in enumerate((0, 2, 3, 4, 8))]
tbox(s, 5.0, 5.8, 3.3, .55, TEACHER, 20, DTEAL, align='c')
click(s, tuple([st, 'zoom', S(s, 'applause')] if j == 0 else [st, 'zoom'] for j, st in enumerate(sts)))
tbox(s, .18, 7.02, 2.0, .38, TEACHER, 13, DTEAL, '#FFFFFF', align='c', radius=.5, margin=.03)
notes(s, 'الختام: نقرة تُظهر الجوائز مع تصفيق.')
D.save(OUT)
print('slides', len(D.slides))
