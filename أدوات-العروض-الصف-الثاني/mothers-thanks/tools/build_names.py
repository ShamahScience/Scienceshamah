"""«بريد السعادة – من القلب إلى القلب» as a PowerPoint on a pink stage: the curtain opens with applause and rising balloons,
the thank-you letter to the mothers, then the five certificates (each with a box for the girl's name), and a closing slide.
Sounds are applause only (no music)."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "kit"))
from kit import *
import kit
kit.FONT = 'Sakkal Majalla'
kit.SCALE = 1.2
kit.DUR['move'] = 5200          # balloons drift up slowly

ROOT = sys.argv[1]; SND = sys.argv[2]; OUT = sys.argv[3]; ND = sys.argv[4]; CLS = sys.argv[5]
NAMES_LIST = [x.strip() for x in open(f'{ND}/names.txt').read().split('\n') if x.strip()]
A = lambda n: f'{ROOT}/art/{n}'
S = lambda s, n: snd(s, f'{SND}/{n}.wav')
PLUM, PINK, ROSE, GOLD = '#7B4570', '#E86A9C', '#C2568A', '#D9A441'
TEACHER = 'أ/ شامه البقمي'
TO = 'إلى أم عالمتي الغالية ..'
P1 = 'خلفَ كل صغيرة تتألق، أم عظيمة تبذل وتساند بكل حب.'
P2 = 'شكراً لكِ على تعاونكِ وحرصكِ ومساندتكِ لنا خلال رحلة التعلم عن بُعد، فقد كنتِ شريكة في النجاح، وأثراً جميلاً في رحلة ابنتكِ التعليمية.'
P3 = 'دمتِ عطاءً لا يَنضب، وقلباً يصنع التميز.'
D = Deck()


def sig(s):
    tbox(s, .2, 7.02, 2.0, .38, TEACHER, 13, PLUM, '#FFFFFF', '#F3C2D7', align='c', radius=.5, lw=1.5, margin=.03)


def balloons(s, xs, delay_pairs=True):
    """Balloons waiting under the stage that float up when the slide starts."""
    out = []
    for k, x in enumerate(xs):
        b = pic(s, A(f'bal{k % 5}.png'), x, 7.7 + (k % 3) * .35, w=.95 + (k % 2) * .25)
        out.append([b, ('move', (-.02 if k % 2 else .02), -1.45 - (k % 3) * .08)])
    return out


def rise(s, items, first_sound=None):
    steps = []
    for j in range(0, len(items), 2):
        grp = tuple(items[j:j + 2])
        steps.append(grp)
    auto(s, *steps)


def heart(s, x, y, w, color=PINK):
    return tbox(s, x, y, w, w * .9, '', 10, fill=color, line='#FFFFFF', shape='heart', lw=2)


# ================================================================ 1. the stage: curtain, applause, balloons
s = D.slide(A('stage.jpg'), 'fade')
t1 = tbox(s, 1.6, 1.0, 10.1, 1.3, 'شُكْرًا مِنَ الْقَلْبِ', 60, ROSE, None, align='c')
t2 = tbox(s, 1.6, 2.35, 10.1, .9, f'لِأُمَّهَاتِ عَالِمَاتِ {CLS}', 34, PLUM, None, align='c')
t3 = tbox(s, 3.4, 3.45, 6.5, .8, 'بَرِيدُ السَّعَادَةِ · مِنَ الْقَلْبِ إِلَى الْقَلْبِ', 26, '#FFFFFF', PINK, '#FFFFFF', align='c', radius=.5, lw=3)
hs = [heart(s, x, y, w, c) for x, y, w, c in [(2.2, 4.6, .9, PINK), (3.6, 5.1, .6, '#B48BE0'), (9.0, 4.7, .9, '#B48BE0'), (10.4, 5.2, .6, PINK), (6.25, 4.55, 1.1, '#F49AC1')]]
bal = balloons(s, [.6, 1.7, 2.9, 4.1, 8.4, 9.6, 10.8, 12.0])
cl = pic(s, A('curt_l.jpg'), 0, 0, w=6.67, h=7.5); cr = pic(s, A('curt_r.jpg'), 6.66, 0, w=6.67, h=7.5)
ct = tbox(s, 2.5, 2.8, 8.3, 1.8, [[('مُفَاجَأَةٌ مِنَ الْقَلْبِ…', '#FFFFFF', 46)], [('اضْغَطِي لِرَفْعِ السِّتَارَةِ', '#FFE3EE', 24)]], 40, align='c')
click(s, ([ct, 'out'], [cl, ('move', -.5, 0), S(s, 'applause')], [cr, ('move', .5, 0)]),
      ([t1, 'zoom'], [t2, 'rise'], [t3, 'zoom']) + tuple([h, 'zoom'] for h in hs) + tuple(bal))
sig(s)
notes(s, 'نقرة: تنفتح الستارة الوردية مع تصفيق، ويظهر «شكرًا من القلب» وترتفع البالونات. الأصوات تصفيق فقط، بدون موسيقى.')

# ================================================================ 2. the letter
s = D.slide(A('stage.jpg'), 'push')
card = tbox(s, 2.2, .55, 8.9, 6.25, '', 10, fill='#FFFBF7', line='#F3C2D7', lw=4, radius=.06)
tbox(s, 3.0, .75, 7.3, .95, 'بَرِيدُ السَّعَادَةِ', 46, PLUM, None, align='c')
tbox(s, 4.2, 1.7, 4.9, .55, 'مِنَ الْقَلْبِ إِلَى الْقَلْبِ', 22, PLUM, '#FBE0EA', None, align='c', radius=.2)
lines = [tbox(s, 2.6, 2.4, 8.1, .55, TO, 24, ROSE, None, align='c'),
         tbox(s, 2.6, 3.0, 8.1, .55, P1, 20, PLUM, None, align='c'),
         tbox(s, 2.7, 3.6, 7.9, 1.45, P2, 19, '#5A3A57', None, align='c', spacing=1.1),
         tbox(s, 3.3, 5.2, 6.7, .55, P3, 20, PLUM, '#F8D3E2', None, align='c', radius=.4),
         tbox(s, 3.1, 5.95, 7.1, .5, 'معلمة العلوم | أ/ شامه البقمي', 19, PLUM, None, align='c')]
bal = balloons(s, [.4, 1.3, 11.4, 12.3])
rise(s, bal)
click(s, *[[l, 'rise', S(s, 'claps')] if i in (0, 3) else [l, 'rise'] for i, l in enumerate(lines)])
sig(s)
notes(s, 'رسالة «بريد السعادة» بنصها: كل نقرة تُظهر سطرًا، والبالونات ترتفع على جانبي المسرح.')

# ================================================================ the girls' names
s = D.slide(A('stage.jpg'), 'zoom')
tbox(s, 1.5, .45, 10.3, .9, f'شُكْرًا لِأُمَّهَاتِ بَطَلَاتِنَا · {CLS}', 36, ROSE, None, align='c')
cells = []
n = len(NAMES_LIST); cols = 6 if n > 20 else (5 if n > 16 else (4 if n > 9 else 3))
for k, nm in enumerate(NAMES_LIST):
    r, c = divmod(k, cols)
    w = {6: 2.0, 5: 2.42}.get(cols, 3.0); x = 12.75 - (c + 1) * w - c * .1 - max(0, 4 - cols) * 1.6; y = 1.5 + r * {6: .88, 5: 1.05}.get(cols, 1.22)
    cells.append(tbox(s, x, y, w, {6: .78, 5: .9}.get(cols, 1.0), [[('♥ ', '#F49AC1', 11), (nm, PLUM, {6: 14, 5: 15}.get(cols, 19))]], 15, fill='#FFFBF7', line='#F3C2D7', lw=2.5, align='c', radius=.4, margin=.03))
bal = balloons(s, [.2, 12.3])
rise(s, bal)
click(s, tuple([cl_, 'zoom', S(s, 'applause')] if k == 0 else [cl_, 'zoom'] for k, cl_ in enumerate(cells)))
sig(s)
notes(s, 'أسماء البنات: نقرة تُظهر الأسماء كلها مع تصفيق.')

# ================================================================ one certificate per girl
for k, nm in enumerate(NAMES_LIST):
    s = D.slide(A('stage.jpg'), 'zoom')
    h = 6.35; w = h * 297 / 210; x0 = (13.333 - w) / 2; y0 = .55
    pic(s, f'{ND}/cert{k + 1}.png', x0, y0, w=w, h=h)
    tbox(s, x0 + w / 2 - 3.0, .08, 6.0, .45, f'شَهَادَةُ وَالِدَةِ الطَّالِبَةِ: {nm}', 15, '#FFFFFF', PINK, '#FFFFFF', align='c', radius=.5, lw=2, margin=.02)
    bal = balloons(s, [.15, .9, 11.6, 12.4] if k % 2 else [.3, 11.9])
    rise(s, bal)
    sig(s)
    notes(s, f'شهادة شكر والدة الطالبة {nm}.')

# ================================================================ 8. closing
s = D.slide(A('stage.jpg'), 'zoom')
t1 = tbox(s, 1.5, 1.4, 10.3, 1.4, 'دُمْتُنَّ عَطَاءً لَا يَنْضَبُ', 56, ROSE, None, align='c')
t2 = tbox(s, 1.5, 2.9, 10.3, .9, 'وَقُلُوبًا تَصْنَعُ التَّمَيُّزَ… شُكْرًا مِنَ الْقَلْبِ', 32, PLUM, None, align='c')
hs = [heart(s, x, 4.3, .9, c) for x, c in [(4.5, PINK), (6.2, '#B48BE0'), (7.9, PINK)]]
t3 = tbox(s, 3.6, 5.5, 6.1, .6, 'معلمة العلوم | أ/ شامه البقمي', 22, '#FFFFFF', PINK, '#FFFFFF', align='c', radius=.5, lw=2)
bal = balloons(s, [.5, 1.6, 2.7, 9.9, 11.0, 12.1])
click(s, ([t1, 'zoom', S(s, 'applause')], [t2, 'rise']) + tuple([h, 'zoom'] for h in hs) + ([t3, 'zoom'],) + tuple(bal))
sig(s)
notes(s, 'الختام: نقرة تُظهر العبارة مع تصفيق وترتفع البالونات.')
D.save(OUT)
print('slides', len(D.slides))
