"""Grade 2 honor ceremony deck («مسرح تكريم متميزاتنا») for one class: curtain with applause, the names wall,
a slide per girl (crown, her name, a cheer, applause and rising balloons), and a closing. Applause only, no music.
Usage: build_honor.py MOMROOT SND HONOR_IMG NAMES.txt CLS OUT.pptx"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), '..', 'kit'))
from kit import *
import kit
kit.FONT = 'Sakkal Majalla'; kit.SCALE = 1.2; kit.DUR['move'] = 5200
ROOT, SND, HERO, NF, CLS, OUT = sys.argv[1:7]
NAMES = [x.strip() for x in open(NF).read().split('\n') if x.strip()]
A = lambda n: f'{ROOT}/art/{n}'
S = lambda s, n: snd(s, f'{SND}/{n}.wav')
PLUM, PINK, ROSE, GOLD, PURPLE = '#5B2A6E', '#E86A9C', '#C2568A', '#D9A441', '#8E5BD8'
CHEERS = ['صَفِّقُوا لَهَا بِحَرَارَةٍ! 👏', 'فَخُورُونَ بِكِ! 💜', 'أَبْدَعْتِ يَا بَطَلَةَ الْعُلُومِ! 🔬', 'مَا شَاءَ اللهُ عَلَيْكِ! 🌟',
          'تَمَيُّزٌ وَإِبْدَاعٌ! ✨', 'أَنْتِ قُدْوَةٌ لِزَمِيلَاتِكِ! 🌸', 'عَالِمَةٌ صَغِيرَةٌ مُتَمَيِّزَةٌ! 🏆', 'نَجْمَةُ الصَّفِّ الثَّانِي! ⭐']
D = Deck()

def sig(s):
    tbox(s, .2, 7.02, 2.0, .38, 'أ/ شامه البقمي', 13, PLUM, '#FFFFFF', '#E3C8F0', align='c', radius=.5, lw=1.5, margin=.03)

def balloons(s, xs):
    out = []
    for k, x in enumerate(xs):
        b = pic(s, A(f'bal{k % 5}.png'), x, 7.7 + (k % 3) * .35, w=.95 + (k % 2) * .25)
        out.append([b, ('move', (-.02 if k % 2 else .02), -1.45 - (k % 3) * .08)])
    return out

# 1. curtain over the honor stage
s = D.slide(HERO, 'fade')
band = tbox(s, 2.4, 5.75, 8.5, 1.05, [[('تَكْرِيمُ مُتَمَيِّزَاتِ ', '#FFFFFF', 40), (CLS, '#FFE08A', 40)]], 40, fill=PURPLE, line='#FFFFFF', lw=3, align='c', radius=.5)
bal = balloons(s, [.4, 1.5, 2.6, 9.9, 11.0, 12.1])
cl = pic(s, A('curt_l.jpg'), 0, 0, w=6.67, h=7.5); cr = pic(s, A('curt_r.jpg'), 6.66, 0, w=6.67, h=7.5)
ct = tbox(s, 2.5, 2.7, 8.3, 1.9, [[('مُفَاجَأَةٌ لِبَطَلَاتِنَا…', '#FFFFFF', 48)], [('اضْغَطِي لِرَفْعِ السِّتَارَةِ', '#FFE3EE', 24)]], 40, align='c')
click(s, ([ct, 'out'], [cl, ('move', -.5, 0), S(s, 'applause')], [cr, ('move', .5, 0)]), ([band, 'zoom'],) + tuple(bal))
sig(s)
notes(s, 'نقرة: تنفتح الستارة على مسرح التكريم مع تصفيق، ويظهر «تكريم متميزات ' + CLS + '» وترتفع البالونات. الأصوات تصفيق فقط.')

# 2. the names wall
s = D.slide(A('stage.jpg'), 'zoom')
tbox(s, 1.5, .4, 10.3, .95, f'بَطَلَاتُنَا الْمُتَمَيِّزَاتُ · {CLS} 👑', 38, PLUM, None, align='c')
n = len(NAMES); cols = 6 if n > 20 else (5 if n > 16 else 4)
w = {6: 2.0, 5: 2.42}.get(cols, 3.0)
cells = []
for k, nm in enumerate(NAMES):
    r, c = divmod(k, cols)
    x = 12.75 - (c + 1) * w - c * .1 - max(0, 4 - cols) * 1.6; y = 1.5 + r * {6: .88, 5: 1.05}.get(cols, 1.22)
    cells.append(tbox(s, x, y, w, {6: .78, 5: .9}.get(cols, 1.0), [[('★ ', GOLD, 11), (nm, PLUM, {6: 14, 5: 15}.get(cols, 19))]], 15, fill='#FFFBF7', line='#E3C8F0', lw=2.5, align='c', radius=.4, margin=.03))
click(s, tuple([c_, 'zoom', S(s, 'applause')] if k == 0 else [c_, 'zoom'] for k, c_ in enumerate(cells)))
sig(s)
notes(s, 'لوحة الأسماء: نقرة تُظهر أسماء البنات كلها مع تصفيق.')

# 3. one slide per girl
for k, nm in enumerate(NAMES):
    s = D.slide(A('stage.jpg'), 'zoom')
    hero = pic(s, HERO, 9.35, .35, w=3.6)
    crown = tbox(s, 4.9, .55, 3.5, 1.5, '👑', 80, GOLD, None, align='c')
    card = tbox(s, 1.0, 2.45, 11.3, 2.6, '', 10, fill='#FFFBF7', line=GOLD, lw=5, radius=.12)
    lab = tbox(s, 1.3, 2.55, 10.7, .65, 'الطَّالِبَةُ الْمُتَمَيِّزَةُ', 26, ROSE, None, align='c')
    fs = 66 if len(nm) <= 11 else (56 if len(nm) <= 14 else 48)
    name = tbox(s, 1.3, 3.2, 10.7, 1.6, nm, fs, PLUM, None, align='c')
    cheer = tbox(s, 2.4, 5.35, 8.5, .8, CHEERS[k % len(CHEERS)], 30, '#FFFFFF', PURPLE, '#FFFFFF', align='c', radius=.5, lw=3)
    num = tbox(s, 11.0, 7.0, 2.1, .4, f'{k + 1} / {n}'.translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')), 13, PLUM, '#FFFFFF', '#E3C8F0', align='c', radius=.5, lw=1.5, margin=.02)
    bal = balloons(s, [.15, .95, 11.7, 12.45] if k % 2 else [.3, 1.2, 11.9])
    auto(s, ([crown, 'zoom'], [name, 'zoom', S(s, 'applause')]), tuple(bal[:2]), tuple(bal[2:]))
    click(s, ([cheer, 'zoom', S(s, 'claps')],))
    sig(s)
    notes(s, f'تكريم الطالبة: {nm}. يظهر التاج والاسم مع تصفيق تلقائيًا، ونقرة تُظهر عبارة التشجيع مع تصفيق.')

# 4. closing
s = D.slide(HERO, 'zoom')
t1 = tbox(s, 1.8, 5.0, 9.7, 1.0, 'أَنْتُنَّ فَخْرُنَا يَا بَطَلَاتِ الْعُلُومِ! 💜', 40, '#FFFFFF', PURPLE, '#FFFFFF', align='c', radius=.5, lw=3)
t2 = tbox(s, 3.6, 6.15, 6.1, .6, 'مُعَلِّمَتُكُنَّ: أ/ شامه البقمي', 22, PLUM, '#FFFFFF', '#E3C8F0', align='c', radius=.5, lw=2)
bal = balloons(s, [.5, 1.6, 2.7, 9.9, 11.0, 12.1])
click(s, ([t1, 'zoom', S(s, 'applause')], [t2, 'rise']) + tuple(bal))
sig(s)
notes(s, 'الختام: نقرة تُظهر العبارة مع تصفيق وترتفع البالونات.')
D.save(OUT)
print('slides', len(D.slides))
