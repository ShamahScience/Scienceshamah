"""Grade 2 coloring prizes: one A4 page per lesson topic (line art to print or color on the iPad), a badge sheet and a certificate."""
import sys
OUT = sys.argv[1]
K = 'stroke="#222" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
W = f'fill="#fff" {K}'
N = f'fill="none" {K}'


def sun(x, y, r=40):
    rays = ''.join(f'<line x1="{x}" y1="{y - r - 12}" x2="{x}" y2="{y - r - 34}" {K} transform="rotate({a} {x} {y})"/>' for a in range(0, 360, 45))
    return f'{rays}<circle cx="{x}" cy="{y}" r="{r}" {W}/>'


def cloud(x, y, s=1):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 40a30 30 0 0 1 30-34a40 40 0 0 1 74 6a28 28 0 0 1 26 28z" {W}/>'


def palm(x, y, h=230):
    t = f'<path d="M{x - 12} {y}q10 {-h / 2} 4 {-h}h16q-2 {h / 2} 8 {h}z" {W}/>'
    for i in range(1, 6):
        t += f'<line x1="{x - 8}" y1="{y - i * h / 6}" x2="{x + 14}" y2="{y - i * h / 6 + 6}" {K} stroke-width="3"/>'
    top = y - h
    for a, l in [(-150, 110), (-120, 95), (-60, 95), (-30, 110), (-90, 80)]:
        t += f'<path d="M{x} {top}q40 -40 {l} 0q-50 -10 -{l} 0z" {W} transform="rotate({a + 90} {x} {top})"/>'
    return t


def tree(x, y, s=1, leaves=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0q4 -60 0 -110h28q-4 50 0 110z" {W}/>'
    g += f'<path d="M0 -100c-90 10 -100 -90 -40 -110c-10 -60 80 -70 90 -20c60 -10 70 80 20 100c10 40 -50 50 -70 30z" {W}/>'
    if leaves:
        g += ''.join(f'<path d="M{dx} {dy}q12 -14 24 0q-12 14 -24 0z" {W} stroke-width="3"/>' for dx, dy in [(-50, -150), (10, -180), (40, -130), (-20, -125)])
    return g + '</g>'


def leaf(x, y, r=0, s=1):
    return f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M0 0q20 -24 44 0q-20 24 -44 0zM0 0h44" {W} stroke-width="4"/>'


# ---------------------------------------------------------------- the drawings (viewBox 600 x 600)
ART = {}
ART['camel'] = (sun(500, 90) + cloud(60, 60, .9) + palm(110, 470)
  + f'<path d="M0 470q150 -60 300 -10t300 -20v160H0z" {W}/><path d="M0 540q200 -40 380 0t220 -10" {N}/>'
  # camel: body with one hump, long neck, head, legs with wide feet
  + f'<path d="M250 380q-10 -80 60 -90q30 -60 90 -10q60 0 70 60q10 40 -20 50l-180 6q-20 0 -20 -16z" {W}/>'
  + f'<path d="M455 345q40 -40 40 -110q0 -20 20 -24q40 -6 50 16q4 14 -14 18l-22 2q-6 60 -40 110z" {W}/>'
  + '<circle cx="530" cy="224" r="5" fill="#222"/><path d="M552 212q8 -4 12 2" ' + N + ' stroke-width="3"/>'
  + ''.join(f'<path d="M{x} 380v{82}" {N} stroke-width="16"/><path d="M{x} 380v82" stroke="#fff" stroke-width="7" stroke-linecap="round"/><ellipse cx="{x}" cy="468" rx="22" ry="9" {W}/>' for x in (285, 320, 420, 455))
  + f'<path d="M250 360q-24 10 -22 46" {N}/>')
ART['polar'] = (''.join(f'<g transform="translate({x} {y})" {K} stroke-width="3"><line x1="-14" y1="0" x2="14" y2="0"/><line x1="0" y1="-14" x2="0" y2="14"/><line x1="-10" y1="-10" x2="10" y2="10"/><line x1="10" y1="-10" x2="-10" y2="10"/></g>'
  for x, y in [(70, 70), (180, 130), (300, 60), (430, 120), (540, 60), (520, 200), (90, 220)])
  + f'<path d="M0 470h600v130H0z" {W}/><path d="M20 510q30 -14 60 0t60 0M200 540q30 -14 60 0t60 0M400 505q30 -14 60 0t60 0" {N}/>'
  + f'<path d="M40 470l60 -150l60 40l50 -90l80 110l40 -30l60 120z" {W}/><path d="M100 320l20 40l40 -0M210 280l14 50" {N} stroke-width="3"/>'
  # polar bear walking on the ice
  + f'<path d="M210 420q0 -70 80 -80q90 -10 150 10q60 20 70 0q30 -10 50 20q14 24 -10 40q-30 10 -60 0q-10 40 -50 50z" {W}/>'
  + '<circle cx="530" cy="358" r="4" fill="#222"/><circle cx="556" cy="372" r="6" fill="#222"/><path d="M508 344q-4 -14 8 -16q10 0 8 12" ' + W + ' stroke-width="4"/>'
  + ''.join(f'<path d="M{x} 400q-4 40 0 68h36q4 -30 -2 -66" {W}/>' for x in (230, 290, 400, 450)))
ART['duck'] = (sun(520, 80, 34) + cloud(80, 50, .8)
  + f'<ellipse cx="300" cy="430" rx="290" ry="130" {W}/><path d="M80 420q30 -12 60 0t60 0M330 480q30 -12 60 0t60 0M150 510q30 -12 60 0" {N} stroke-width="4"/>'
  + ''.join(f'<path d="M{x} 380q-6 -90 {d} -160" {N}/><ellipse cx="{x + d}" cy="230" rx="10" ry="26" {W}/>' for x, d in [(40, 6), (64, -6), (560, -4), (536, 8)])
  # duck: body, neck and head, beak, wing, tail
  + f'<path d="M200 380l-50 -40q0 50 40 70z" {W}/>'
  + f'<path d="M370 350q10 -40 4 -60" {N} stroke-width="5"/>'
  + f'<ellipse cx="300" cy="390" rx="120" ry="62" {W}/>'
  + f'<path d="M350 350q-10 -40 10 -70l40 10q10 40 -10 70z" {W}/>'
  + f'<circle cx="390" cy="270" r="46" {W}/>'
  + f'<path d="M430 272q36 -6 60 6q-22 18 -58 10z" {W}/><path d="M434 282h50" {N} stroke-width="3"/>'
  + '<circle cx="404" cy="258" r="7" fill="#222"/>'
  + f'<path d="M230 380q70 -36 130 0q-30 40 -76 36q-40 -4 -54 -36z" {W}/><path d="M256 386q40 -12 80 0" {N} stroke-width="3"/>'
  # fish
  + f'<path d="M110 470q30 -26 66 0q-36 26 -66 0zM110 470l-20 -14v28z" {W} stroke-width="4"/><circle cx="160" cy="466" r="3" fill="#222"/>')
ART['forest'] = (tree(130, 470, 1.15) + tree(330, 450, 1.3) + tree(500, 480, 1.05)
  + f'<path d="M0 470q300 -30 600 0v130H0z" {W}/>'
  + ''.join(leaf(x, y, r) for x, y, r in [(60, 320, 20), (250, 330, -30), (420, 300, 40), (560, 350, 10), (190, 520, 0), (380, 530, 30), (480, 520, -20)])
  # nest with birds in the middle tree
  + f'<path d="M290 260q40 40 90 0z" {W}/><path d="M296 262q40 18 78 0" {N} stroke-width="3"/>'
  + f'<circle cx="320" cy="246" r="16" {W}/><circle cx="352" cy="244" r="16" {W}/><path d="M306 244l-12 4l12 4M366 242l12 4l-12 4" {W} stroke-width="3"/>'
  + '<circle cx="316" cy="242" r="3" fill="#222"/><circle cx="356" cy="240" r="3" fill="#222"/>')
CH = [('grass', 'عُشْبٌ'), ('hopper', 'جَرَادَةٌ'), ('frog', 'ضِفْدَعٌ'), ('snake', 'ثُعْبَانٌ')]
def critter(k):
    if k == 'grass':
        return ''.join(f'<path d="M{x} 60q{d} -40 {d * 1.4} -80" {N}/>' for x, d in [(-30, -10), (-15, 6), (0, -4), (15, 10), (30, 2)]) + f'<path d="M-46 60h92" {N}/>'
    if k == 'hopper':
        return f'<path d="M-62 14q-6 -26 40 -30l60 -4q30 0 34 20q-4 18 -34 20l-64 6q-30 2 -36 -12z" {W}/><circle cx="58" cy="-2" r="16" {W}/><circle cx="62" cy="-4" r="4" fill="#222"/><path d="M-30 -14l40 -40l30 40M-20 20l-10 34M10 22l4 32M40 18l14 30M64 -16q6 -30 30 -40M56 -16q-4 -30 14 -46" {N} stroke-width="4"/><path d="M-50 -6q20 -10 60 -10" {N} stroke-width="3"/>'
    if k == 'frog':
        return f'<ellipse cx="0" cy="14" rx="56" ry="38" {W}/><circle cx="-24" cy="-26" r="16" {W}/><circle cx="24" cy="-26" r="16" {W}/><circle cx="-24" cy="-26" r="5" fill="#222"/><circle cx="24" cy="-26" r="5" fill="#222"/><path d="M-24 18q24 16 48 0M-56 30q-14 20 4 24M56 30q14 20 -4 24" {N} stroke-width="4"/>'
    return f'<path d="M-60 40q-10 -40 30 -40t40 30t40 0q20 -40 -10 -60q20 -10 30 6" {N} stroke-width="22"/><path d="M-60 40q-10 -40 30 -40t40 30t40 0q20 -40 -10 -60q20 -10 30 6" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="62" cy="-26" r="3" fill="#222"/>'
ART['chain'] = (''.join(f'<g transform="translate({480 - i * 0} {0})"></g>' for i in range(1))
  + ''.join(f'<circle cx="{x}" cy="{y}" r="92" {W}/><g transform="translate({x} {y - 10})">{critter(k)}</g><rect x="{x - 64}" y="{y + 100}" width="128" height="44" rx="22" {W} stroke-width="4"/><text x="{x}" y="{y + 131}" text-anchor="middle" font-size="26" font-weight="800" fill="#222">{n}</text>'
            for (k, n), (x, y) in zip(CH, [(470, 140), (150, 140), (150, 410), (470, 410)]))
  + f'<path d="M360 140h-90M262 140l14 -12v24z" {W}/><path d="M150 268v34M150 310l-12 -14h24z" {W}/><path d="M262 410h90M360 410l-14 -12v24z" {W}/>')
ART['land'] = (sun(520, 80, 30) + cloud(90, 50, .8)
  + f'<path d="M0 420l130 -280l70 110l60 -60l60 230z" {W}/><path d="M100 205l30 -65l30 50l-20 -6l-10 14l-14 -12z" {W} stroke-width="4"/>'
  + f'<path d="M320 420l90 -200l70 90l40 -40l80 150z" {W}/>'
  + f'<path d="M0 420h600v180H0z" {W}/><path d="M260 420q30 40 70 0" {W}/><path d="M276 428q14 14 34 0" {N} stroke-width="3"/>'
  + ''.join(f'<path d="M{x} 520q6 -16 12 0M{x + 20} 540q6 -16 12 0" {N} stroke-width="3"/>' for x in (60, 180, 400, 500))
  + ''.join(f'<rect x="{x - 70}" y="{y}" width="140" height="44" rx="22" {W} stroke-width="4"/><text x="{x}" y="{y + 31}" text-anchor="middle" font-size="26" font-weight="800" fill="#222">{t}</text>'
            for x, y, t in [(130, 300, 'الْجَبَلُ'), (295, 470, 'الْوَادِي'), (480, 540, 'السَّهْلُ')]))
ART['soil'] = (sun(520, 70, 30)
  + f'<path d="M30 200h540v370H30z" {W}/><path d="M30 330q140 14 270 0t270 0" {N}/>'
  + ''.join(f'<path d="M{x} 200q-6 -26 4 -40" {N} stroke-width="4"/>' for x in range(50, 560, 26))
  + f'<path d="M300 200q-4 -60 4 -120" {N}/><path d="M304 130q-60 -40 -90 -6q40 30 90 6zM306 110q60 -50 96 -14q-40 34 -96 14z" {W}/>'
  + f'<path d="M300 200q-10 50 6 110M300 220q-40 20 -56 70M302 230q40 20 50 66" {N} stroke-width="4"/>'
  + f'<path d="M80 280q30 -20 60 0t60 0" {N} stroke-width="14"/><path d="M80 280q30 -20 60 0t60 0" stroke="#fff" stroke-width="5" fill="none"/>'
  + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .6}" {W} stroke-width="4"/>' for x, y, rx in [(90, 420, 26), (200, 480, 20), (330, 430, 30), (450, 500, 24), (520, 410, 18), (140, 530, 18)])
  + ''.join(f'<rect x="{x}" y="{y}" width="200" height="40" rx="20" {W} stroke-width="4"/><text x="{x + 100}" y="{y + 28}" text-anchor="middle" font-size="22" font-weight="800" fill="#222">{t}</text>'
            for x, y, t in [(360, 250, 'التُّرْبَةُ السَّطْحِيَّةُ'), (360, 360, 'التُّرْبَةُ تَحْتَ السَّطْحِيَّةِ')]))
ART['rocks'] = (f'<path d="M0 470h600v130H0z" {W}/>'
  + f'<path d="M40 470q-10 -80 60 -100q70 -20 110 30q30 40 0 70z" {W}/><path d="M70 420l20 -10M120 400l16 10M150 440l-10 -10" {N} stroke-width="3"/>'
  + f'<path d="M230 470l-10 -60l40 -40l60 10l20 60l-20 30z" {W}/>'
  + f'<path d="M380 470l20 -130l30 -20l20 30l-10 120zM430 470l30 -170l30 -16l14 30l-30 156zM480 470l40 -110l30 0l0 110z" {W}/>'
  + f'<path d="M400 340l30 -20l20 30M460 300l30 -16l14 30" {N} stroke-width="3"/>'
  + f'<circle cx="190" cy="190" r="90" {W}/><circle cx="190" cy="190" r="70" {N} stroke-width="3"/><path d="M254 254l90 90" {N} stroke-width="26"/><path d="M254 254l90 90" stroke="#fff" stroke-width="15" stroke-linecap="round"/>'
  + f'<path d="M160 190l20 -30l30 30l-20 30z" {W} stroke-width="4"/>'
  + f'<path d="M420 120l120 -60l14 28l-120 60z" {W}/><path d="M420 120l-14 34l28 -6z" {W} stroke-width="4"/><path d="M540 60l14 28" {N} stroke-width="4"/>')
ART['drop'] = (cloud(60, 60, 1) + cloud(400, 40, .9) + ''.join(f'<path d="M{x} {y}q-8 14 0 20q8 -6 0 -20z" {W} stroke-width="3"/>' for x, y in [(110, 140), (150, 170), (450, 130), (490, 160)])
  + f'<path d="M300 150q-120 160 -110 240a110 110 0 0 0 220 0q10 -80 -110 -240z" {W}/>'
  + '<circle cx="262" cy="350" r="10" fill="#222"/><circle cx="338" cy="350" r="10" fill="#222"/>' + f'<path d="M260 400q40 36 80 0" {N}/><path d="M230 300q10 -40 30 -66" {N} stroke-width="4"/>'
  + f'<path d="M0 520q80 -30 160 0t160 0t160 0t120 -10v90H0z" {W}/><path d="M40 560q30 -12 60 0t60 0M300 570q30 -12 60 0t60 0" {N} stroke-width="4"/>')
GIRL = (f'<circle cx="300" cy="230" r="90" {W}/><path d="M200 220q100 -150 200 0" {W}/><ellipse cx="300" cy="190" rx="150" ry="26" {W}/>'
  + f'<path d="M210 220q-20 120 10 170M390 220q20 120 -10 170" {N}/>'
  + '<circle cx="270" cy="240" r="7" fill="#222"/><circle cx="330" cy="240" r="7" fill="#222"/>' + f'<path d="M276 276q24 20 48 0" {N} stroke-width="4"/>'
  + f'<path d="M220 330q80 -20 160 0l30 220H190z" {W}/><path d="M260 330l40 60l40 -60" {N}/><rect x="240" y="400" width="40" height="40" rx="6" {W} stroke-width="4"/><rect x="320" y="400" width="40" height="40" rx="6" {W} stroke-width="4"/>'
  + f'<circle cx="470" cy="380" r="46" {W}/><circle cx="470" cy="380" r="34" {N} stroke-width="3"/><path d="M436 414l-60 50" {N} stroke-width="20"/><path d="M436 414l-60 50" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
  + ''.join(f'<path transform="translate({x} {y}) scale(.5)" d="M50 8l12 26 28 3-21 19 6 28-25-14-25 14 6-28-21-19 28-3z" {W}/>' for x, y in [(40, 60), (500, 70), (60, 420), (90, 250), (490, 220)]))

PAGES = [
 ('camel', 'الْجَمَلُ فِي الصَّحْرَاءِ', 'الْأَقْدَامُ الْعَرِيضَةُ تُسَاعِدُ الْجَمَلَ عَلَى السَّيْرِ فَوْقَ الرِّمَالِ.'),
 ('polar', 'الدُّبُّ الْقُطْبِيُّ', 'يَعِيشُ الدُّبُّ الْقُطْبِيُّ فِي الْمِنْطَقَةِ الْقُطْبِيَّةِ شَدِيدَةِ الْبُرُودَةِ.'),
 ('duck', 'الْبَطَّةُ فِي الْبُحَيْرَةِ', 'الْبُحَيْرَةُ مَوْطِنٌ مَائِيٌّ.'),
 ('forest', 'الْغَابَةُ فِي الْخَرِيفِ', 'فِي الْخَرِيفِ يَتَغَيَّرُ لَوْنُ أَوْرَاقِ مُعْظَمِ الْأَشْجَارِ وَتَتَسَاقَطُ.'),
 ('chain', 'السِّلْسِلَةُ الْغِذَائِيَّةُ', 'السِّلْسِلَةُ الْغِذَائِيَّةُ: انْتِقَالُ الْغِذَاءِ مِنْ مَخْلُوقٍ حَيٍّ إِلَى آخَرَ.'),
 ('land', 'أَشْكَالُ سَطْحِ الْأَرْضِ', 'الْجَبَلُ أَرْضٌ مُرْتَفِعَةٌ وَلَهَا قِمَّةٌ، وَالْوَادِي أَرْضٌ مُنْخَفِضَةٌ، وَالسَّهْلُ أَرْضٌ وَاسِعَةٌ مُنْبَسِطَةٌ.'),
 ('drop', 'قَطْرَةُ الْمَاءِ', 'الْمَاءُ مَوْرِدٌ مُهِمٌّ لِلْحَيَاةِ… أُحَافِظُ عَلَيْهِ.'),
 ('rocks', 'الصُّخُورُ وَالْمَعَادِنُ', 'الْمَعَادِنُ أَجْزَاءٌ صُلْبَةٌ غَيْرُ حَيَّةٍ تَتَكَوَّنُ مِنْهَا الصُّخُورُ.'),
 ('soil', 'طَبَقَاتُ التُّرْبَةِ', 'التُّرْبَةُ السَّطْحِيَّةُ هِيَ الْأَفْضَلُ لِنُمُوِّ النَّبَاتَاتِ.')]
BADGES = [('الْمَوْطِنُ', 'duck'), ('مَخْلُوقٌ وَمَوْطِنُهُ', 'camel'), ('حَاجَاتُ الْمَخْلُوقَاتِ', 'forest'), ('الْمُنْتِجُ', 'soil'), ('السِّلْسِلَةُ الْغِذَائِيَّةُ', 'chain'),
          ('الْمَنَاطِقُ الْقُطْبِيَّةُ', 'polar'), ('أَشْكَالُ الْأَرْضِ', 'land'), ('الصُّخُورُ', 'rocks'), ('الْمَاءُ', 'drop')]


def frame(i):
    """A wavy hand-drawn border with stars to color."""
    stars = ''.join(f'<path transform="translate({x} {y}) scale(.32)" d="M50 8l12 26 28 3-21 19 6 28-25-14-25 14 6-28-21-19 28-3z" {W}/>'
                    for x, y in [(8, 8), (762, 8), (8, 1088), (762, 1088)])
    return f'<rect x="14" y="14" width="766" height="1095" rx="34" {N} stroke-width="6" stroke-dasharray="2 14"/>{stars}'


def page(kind, title, fact, n):
    return f'''<section class="pg"><svg class="bd" viewBox="0 0 794 1123">{frame(n)}</svg>
  <div class="ban"><svg viewBox="0 0 520 110"><path d="M20 20h480l-24 40l24 40H20l24 -40z" {W}/><text x="260" y="74" text-anchor="middle" font-size="44" font-weight="800" fill="#222">جَائِزَةُ تَلْوِينٍ</text></svg></div>
  <h1>{title}</h1>
  <div class="art"><svg viewBox="0 0 600 600">{ART[kind]}</svg></div>
  <p class="fact">{fact}</p>
  <div class="foot"><span>الْعَالِمَةُ الصَّغِيرَةُ: ……………………………</span><span class="sig">أ/ شامه البقمي</span></div></section>'''


cert = f'''<section class="pg"><svg class="bd" viewBox="0 0 794 1123">{frame(0)}</svg>
  <div class="ban"><svg viewBox="0 0 520 110"><path d="M20 20h480l-24 40l24 40H20l24 -40z" {W}/><text x="260" y="74" text-anchor="middle" font-size="44" font-weight="800" fill="#222">شَهَادَةُ تَلْوِينٍ</text></svg></div>
  <h1 class="big">أَنَا عَالِمَةٌ صَغِيرَةٌ</h1>
  <div class="art"><svg viewBox="0 0 600 600">{GIRL}</svg></div>
  <p class="fact">أَتْقَنْتُ مَهَارَاتِ الْعُلُومِ لِلْفَتْرَةِ الثَّانِيَةِ… وَلَوَّنْتُ جَائِزَتِي بِنَفْسِي!</p>
  <div class="foot"><span>اسْمِي: ……………………………</span><span class="sig">أ/ شامه البقمي</span></div></section>'''


def badge(name, kind):
    return f'''<div class="bg"><svg viewBox="0 0 220 220"><circle cx="110" cy="110" r="100" {W}/><circle cx="110" cy="110" r="84" {N} stroke-width="3" stroke-dasharray="6 8"/>
      <g transform="translate(48 38) scale(.21)">{ART[kind]}</g></svg><span>{name}</span></div>'''


badges = f'''<section class="pg"><svg class="bd" viewBox="0 0 794 1123">{frame(0)}</svg>
  <div class="ban"><svg viewBox="0 0 520 110"><path d="M20 20h480l-24 40l24 40H20l24 -40z" {W}/><text x="260" y="74" text-anchor="middle" font-size="44" font-weight="800" fill="#222">أَوْسِمَةُ مَهَارَاتِي</text></svg></div>
  <p class="fact" style="margin-top:4mm">لَوِّنِي الْوِسَامَ بَعْدَ أَنْ تُتْقِنِي مَهَارَتَهُ، ثُمَّ قُصِّيهِ وَاحْتَفِظِي بِهِ!</p>
  <div class="grid">{''.join(badge(n, k) for n, k in BADGES)}</div>
  <div class="foot"><span>الْعَالِمَةُ الصَّغِيرَةُ: ……………………………</span><span class="sig">أ/ شامه البقمي</span></div></section>'''

html = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>جوائز التلوين</title>
<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@700;800&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:'Baloo Bhaijaan 2',Tajawal,sans-serif;color:#222}}
.pg{{width:210mm;height:297mm;position:relative;page-break-after:always;display:flex;flex-direction:column;align-items:center;padding:16mm 16mm 14mm;overflow:hidden}}
.bd{{position:absolute;inset:0;width:100%;height:100%}}
.ban svg{{width:120mm;height:auto;display:block}}
h1{{margin:3mm 0 2mm;font-size:38pt;line-height:1.1;font-weight:800;color:#fff;-webkit-text-stroke:3px #222;paint-order:stroke fill}}
h1.big{{font-size:42pt}}
.art{{width:170mm;height:170mm}}.art svg{{width:100%;height:100%}}
svg text{{font-family:'Baloo Bhaijaan 2',sans-serif}}
.fact{{position:relative;margin:4mm 0 0;font-size:17pt;line-height:1.4;text-align:center;border:2.5px dashed #222;border-radius:14px;padding:3mm 6mm;max-width:170mm}}
.foot{{position:relative;margin-top:auto;width:100%;display:flex;justify-content:space-between;align-items:center;font-size:15pt}}
.sig{{border:2px solid #222;border-radius:99px;padding:1mm 5mm}}
.grid{{position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:5mm 6mm;margin-top:6mm;width:100%}}
.bg{{display:grid;justify-items:center}}.bg svg{{width:52mm;height:52mm}}.bg span{{font-size:14pt;font-weight:800;margin-top:-1mm}}
</style></head><body>
{cert}{''.join(page(k, t, f, i + 1) for i, (k, t, f) in enumerate(PAGES))}{badges}
</body></html>'''
import re
def fix(m):
    tag = m.group(0); ws = re.findall(r' stroke-width="[^"]*"', tag)
    if len(ws) > 1: tag = tag.replace(ws[0], '', 1)
    return tag
html = re.sub(r'<[a-zA-Z][^<>]*>', fix, html)
open(OUT, 'w').write(html)
print('pages', len(PAGES) + 2)
