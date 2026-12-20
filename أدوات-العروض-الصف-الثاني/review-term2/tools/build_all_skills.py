"""Grade 2 science: «مسابقة كل مهاراتي» for the girls — every skill of the first and second periods.

Built from the girls' page «صناديق مهاراتي للطالبة» (same look, boxes, balloons, prizes, stage and certificate):
the nine period-two boxes are kept as they are, and boxes are added for period one (plants, animals, life cycles)
and for the end of period two (predator and prey, water, rocks and minerals, soil, natural resources).
No student names are stored in the page; each girl types her own name on her device.

Usage: python3 build_all_skills.py SRC.html OUT.html
"""
import re
import sys
from urllib.parse import quote

src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()


def emoji(e):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="18" fill="#FFF7FB"/>'
           f'<text x="50" y="72" font-size="64" text-anchor="middle">{e}</text></svg>')
    return 'data:image/svg+xml,' + quote(svg)


CHRYSALIS = ('data:image/svg+xml,' + quote(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="18" fill="#FFF7FB"/>'
    '<path d="M20 14h60" stroke="#8A5A2B" stroke-width="6" stroke-linecap="round"/><path d="M50 14v10" stroke="#8A5A2B" stroke-width="3"/>'
    '<path d="M50 24c16 6 18 30 12 46c-4 10-8 16-12 18c-4-2-8-8-12-18c-6-16-4-40 12-46z" fill="#7CC36A" stroke="#3F8A3A" stroke-width="3"/>'
    '<path d="M40 44q10 4 20 0M39 56q11 4 22 0M42 68q8 3 16 0" stroke="#3F8A3A" stroke-width="2.5" fill="none"/></svg>'))

EMO = {'eyes': '👀', 'lens': '🔍', 'ruler': '📏', 'scale': '⚖️', 'sunflower': '🌻', 'rock': '🪨', 'sprout': '🌱', 'bean': '🫘',
       'drop': '💧', 'apple': '🍎', 'cloud': '☁️', 'potted': '🪴', 'blossom': '🌸', 'bird': '🐦', 'fish': '🐟', 'cow': '🐄',
       'chick': '🐥', 'egg': '🥚', 'hen': '🐔', 'caterpillar': '🐛', 'butterfly': '🦋', 'lion': '🦁', 'wave': '🌊',
       'mount': '⛰️', 'sand': '🏜️', 'gem': '💎', 'soil': '🟤', 'earth': '🌍', 'sun': '☀️'}
extra = ', '.join(f'{k}: "{emoji(v)}"' for k, v in EMO.items()) + f', chrysalis: "{CHRYSALIS}"'
t, n = re.subn(r'(const I=\{)', lambda m: m.group(1) + extra + ', ', t, count=1)
assert n == 1

P1 = """
 {n: 'الطَّرِيقَةُ الْعِلْمِيَّةُ', kind: 'mc', qs: [
   {q: 'أَوَّلُ خُطْوَةٍ فِي الطَّرِيقَةِ الْعِلْمِيَّةِ أَنْ:', img: 'eyes', o: ['أُلَاحِظَ', 'أَنَامَ', 'أَلْعَبَ'], a: [0]},
   {q: 'أَسْتَخْدِمُ هَذِهِ الْأَدَاةَ لِأَرَى الْأَشْيَاءَ الصَّغِيرَةَ كَبِيرَةً:', o: [['الْعَدَسَةُ الْمُكَبِّرَةُ', 'lens'], ['الْمِسْطَرَةُ', 'ruler'], ['الْمِيزَانُ', 'scale']], a: [0]}]},
 {n: 'النَّبَاتَاتُ مَخْلُوقَاتٌ حَيَّةٌ', kind: 'tf', qs: [
   {q: 'النَّبَاتُ مَخْلُوقٌ حَيٌّ يَنْمُو وَيَتَغَيَّرُ.', img: 'sunflower', a: [0]},
   {q: 'الصَّخْرَةُ مَخْلُوقٌ حَيٌّ.', img: 'rock', a: [1]}]},
 {n: 'حَاجَاتُ النَّبَاتِ', kind: 'balloon', qs: [
   {q: 'فَرْقِعِي بَالُونَ: يَحْتَاجُهُ النَّبَاتُ لِيَصْنَعَ غِذَاءَهُ', img: 'sun', o: ['ضَوْءُ الشَّمْسِ', 'الْحَلْوَى', 'الظَّلَامُ'], a: [0]},
   {q: 'فَرْقِعِي بَالُونَ: تَمْتَصُّهُ الْجُذُورُ مِنَ التُّرْبَةِ', img: 'drop', o: ['الضَّوْءُ', 'الْمَاءُ', 'الْحَلِيبُ'], a: [1]}]},
 {n: 'الْبَذْرَةُ', kind: 'mc', qs: [
   {q: 'تَنْمُو النَّبْتَةُ الْجَدِيدَةُ مِنَ:', img: 'sprout', o: [['الْبَذْرَةِ', 'bean'], ['الصَّخْرَةِ', 'rock'], ['الْغَيْمَةِ', 'cloud']], a: [0]},
   {q: 'أَيْنَ تُوجَدُ الْبُذُورُ؟', o: [['دَاخِلَ الثَّمَرَةِ', 'apple'], ['فِي الْغُيُومِ', 'cloud'], ['دَاخِلَ الصَّخْرَةِ', 'rock']], a: [0]}]},
 {n: 'دَوْرَةُ حَيَاةِ النَّبَاتِ', kind: 'order', qs: [
   {q: 'رَتِّبِي دَوْرَةَ حَيَاةِ النَّبَاتِ: اضْغَطِي الْبِدَايَةَ أَوَّلًا', o: [['نَبَاتٌ بَالِغٌ', 'potted'], ['بَذْرَةٌ', 'bean'], ['أَزْهَارٌ', 'blossom'], ['نَبْتَةٌ صَغِيرَةٌ', 'sprout']], a: [1, 3, 0, 2]}]},
 {n: 'تَصْنِيفُ الْحَيَوَانَاتِ', kind: 'mc', qs: [
   {q: 'حَيَوَانٌ يُغَطِّي جِسْمَهُ الرِّيشُ وَلَهُ جَنَاحَانِ، هُوَ مِنَ:', o: [['الطُّيُورِ', 'bird'], ['الْأَسْمَاكِ', 'fish'], ['الثَّدْيِيَّاتِ', 'cow']], a: [0]},
   {q: 'حَيَوَانٌ يُغَطِّي جِسْمَهُ الشَّعْرُ أَوِ الْفَرْوُ، وَيُرْضِعُ صِغَارَهُ، هُوَ مِنَ:', o: [['الطُّيُورِ', 'bird'], ['الْأَسْمَاكِ', 'fish'], ['الثَّدْيِيَّاتِ', 'cow']], a: [2]},
   {q: 'حَيَوَانٌ يَعِيشُ فِي الْمَاءِ وَيَتَنَفَّسُ بِالْخَيَاشِيمِ، هُوَ مِنَ:', o: [['الطُّيُورِ', 'bird'], ['الْأَسْمَاكِ', 'fish'], ['الثَّدْيِيَّاتِ', 'cow']], a: [1]}]},
 {n: 'دَوْرَةُ حَيَاةِ الدَّجَاجَةِ', kind: 'order', qs: [
   {q: 'رَتِّبِي دَوْرَةَ حَيَاةِ الدَّجَاجَةِ: اضْغَطِي الْبِدَايَةَ أَوَّلًا', o: [['كَتْكُوتٌ', 'chick'], ['بَيْضَةٌ', 'egg'], ['دَجَاجَةٌ', 'hen']], a: [1, 0, 2]}]},
 {n: 'دَوْرَةُ حَيَاةِ الْفَرَاشَةِ', kind: 'order', qs: [
   {q: 'رَتِّبِي دَوْرَةَ حَيَاةِ الْفَرَاشَةِ: اضْغَطِي الْبِدَايَةَ أَوَّلًا', o: [['يَرَقَةٌ', 'caterpillar'], ['فَرَاشَةٌ', 'butterfly'], ['بَيْضَةٌ', 'egg'], ['عَذْرَاءُ', 'chrysalis']], a: [2, 0, 3, 1]}]},
 {n: 'أُقَارِنُ دَوْرَتَيِ الْحَيَاةِ', kind: 'tf', qs: [
   {q: 'تَبْدَأُ دَوْرَةُ حَيَاةِ الدَّجَاجَةِ وَدَوْرَةُ حَيَاةِ الْفَرَاشَةِ بِالْبَيْضَةِ.', img: 'egg', a: [0]},
   {q: 'الْيَرَقَةُ تُشْبِهُ الْفَرَاشَةَ الْبَالِغَةَ تَمَامًا.', img: 'caterpillar', a: [1]}]},"""

P2_EXTRA = """
 {n: 'الْمُفْتَرِسُ وَالْفَرِيسَةُ', kind: 'balloon', qs: [
   {q: 'فَرْقِعِي بَالُونَ: حَيَوَانٌ يَصْطَادُ حَيَوَانَاتٍ أُخْرَى وَيَأْكُلُهَا', img: 'lion', o: ['الْفَرِيسَةُ', 'الْمُفْتَرِسُ', 'الْمُنْتِجُ'], a: [1]},
   {q: 'فَرْقِعِي بَالُونَ: حَيَوَانٌ يُصْطَادُ وَيُؤْكَلُ', o: ['الْمُفْتَرِسُ', 'الْمُنْتِجُ', 'الْفَرِيسَةُ'], a: [2]}]},
 {n: 'الْمَاءُ عَلَى الْأَرْضِ', kind: 'mc', qs: [
   {q: 'يُغَطِّي مُعْظَمَ سَطْحِ الْأَرْضِ:', img: 'earth', o: [['الْمَاءُ', 'wave'], ['الْجِبَالُ', 'mount'], ['الرِّمَالُ', 'sand']], a: [0]},
   {q: 'مَاءُ الْمُحِيطِ:', img: 'wave', o: ['مَالِحٌ لَا يَصْلُحُ لِلشُّرْبِ', 'عَذْبٌ نَشْرَبُهُ'], a: [0]},
   {q: 'الْمَاءُ فِي الْأَنْهَارِ وَالْبُحَيْرَاتِ مَاءٌ:', img: 'lake', o: ['مَالِحٌ', 'عَذْبٌ'], a: [1]}]},
 {n: 'الصُّخُورُ وَالْمَعَادِنُ', kind: 'balloon', qs: [
   {q: 'فَرْقِعِي بَالُونَ: أَجْزَاءٌ صُلْبَةٌ غَيْرُ حَيَّةٍ تَتَكَوَّنُ مِنْهَا الصُّخُورُ', img: 'gem', o: ['الدُّبَالُ', 'الْمَعَادِنُ', 'التُّرْبَةُ'], a: [1]},
   {q: 'فَرْقِعِي بَالُونَ: تُغَطِّي الْأَرْضَ، وَنَجِدُهَا تَحْتَ الشَّوَارِعِ وَفِي قَاعِ الْبَحْرِ', img: 'rock', o: ['الصُّخُورُ', 'الْمَعَادِنُ', 'الدُّبَالُ'], a: [0]}]},
 {n: 'التُّرْبَةُ', kind: 'mc', qs: [
   {q: 'الدُّبَالُ تُرْبَةٌ تَحْوِي الْكَثِيرَ مِنْ:', img: 'soil', o: ['بَقَايَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ الْمُتَحَلِّلَةِ', 'الْحَصَى الْكَبِيرِ', 'الْمِلْحِ'], a: [0]},
   {q: 'تَخْتَلِفُ التُّرَبُ فِي:', img: 'soil', o: ['لَوْنِهَا وَمَلْمَسِهَا', 'طَعْمِهَا الْحُلْوِ', 'صَوْتِهَا'], a: [0]}]},
 {n: 'الْمَوَارِدُ الطَّبِيعِيَّةُ', kind: 'tf', qs: [
   {q: 'النَّبَاتَاتُ وَالْمَاءُ وَالصُّخُورُ وَالْمَعَادِنُ أَمْثِلَةٌ عَلَى الْمَوَارِدِ الطَّبِيعِيَّةِ.', img: 'earth', a: [0]},
   {q: 'رَمْيُ النُّفَايَاتِ فِي الْمَاءِ يُحَافِظُ عَلَى الْمَوَارِدِ الطَّبِيعِيَّةِ.', img: 'drop', a: [1]}]}"""


def sub(old, new, count=1):
    global t
    assert t.count(old) >= 1, old[:60]
    t = t.replace(old, new) if count == 0 else t.replace(old, new, count)


# boxes: period one first, then period two (the nine originals + the end of the term)
sub('const BOX = [', 'const SPLIT = 9;\nconst BOX = [' + P1)
sub("a: [1]}]}];\nconst SURPRISE", "a: [1]}]}," + P2_EXTRA + "];\nconst SURPRISE")
sub("const COL = ['#E85A8B', '#8E5BD8', '#3DA5E8', '#FFB020', '#2FBF97', '#F2709C', '#6C63FF', '#20A4B8', '#F28C28'];",
    "const COL = Array.from({length: 30}, (_, i) => ['#E85A8B', '#8E5BD8', '#3DA5E8', '#FFB020', '#2FBF97', '#F2709C', '#6C63FF', '#20A4B8', '#F28C28'][i % 9]);")
sub('k = st.prize[i] ?? i;', 'k = st.prize[i] ?? i % 9;')
sub('${SURPRISE[i]}', '${SURPRISE[i % SURPRISE.length]}')
sub('${PRIZE_N[k]}', '${PRIZE_N[k % 9]}')

# wall with a heading for each period; more boxes per row
sub("$('wall').innerHTML = BOX.map((b, i) => {\n    const won = st.done.includes(i);\n    return `",
    "$('wall').innerHTML = BOX.map((b, i) => {\n    const won = st.done.includes(i);\n    const head = i === 0 ? '<h2 class=\"per\">مَهَارَاتُ الْفَتْرَةِ الْأُولَى 🌱</h2>' : i === SPLIT ? '<h2 class=\"per\">مَهَارَاتُ الْفَتْرَةِ الثَّانِيَةِ 🌍</h2>' : '';\n    return head + `")
sub('.wall{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,2vw,22px);max-width:1100px;margin:0 auto}',
    '.wall{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(170px,30%),1fr));gap:clamp(10px,1.6vw,18px);max-width:1200px;margin:0 auto}\n'
    '.per{grid-column:1/-1;margin:14px 0 0;text-align:center;color:#fff;font:800 clamp(24px,3vw,34px)/1.2 \'Baloo Bhaijaan 2\',sans-serif;'
    'background:#ffffff1f;border:3px dashed #FFC93C;border-radius:18px;padding:6px 12px}\n'
    '.box .nm{font-size:clamp(14px,1.6vw,19px)!important}\n'
    '.shelf .slot{width:26px!important;height:26px!important}.shelf svg{width:22px!important;height:22px!important}')

# texts
sub('<title>صناديق مهاراتي للطالبة</title>', '<title>مسابقة كل مهاراتي</title>')
sub('<h1>صَنَادِيقُ مَهَارَاتِي</h1><p class="sub">مراجعتي · العلوم · الصف الثاني · مهارات الفترة الثانية</p>',
    '<h1>مُسَابَقَةُ كُلِّ مَهَارَاتِي</h1><p class="sub">العلوم · الصف الثاني · مهارات الفترة الأولى والفترة الثانية</p>')
HELLO = 'صَنَادِيقُ مُفَاجَآتٍ لِكُلِّ مَهَارَاتِ الْعُلُومِ… مِنَ الْفَتْرَةِ الْأُولَى إِلَى الْفَتْرَةِ الثَّانِيَةِ. فِي كُلِّ صُنْدُوقٍ لُعْبَةٌ وَهَدِيَّةٌ! افْتَحِيهَا كُلَّهَا لِتَحْصُلِي عَلَى شَهَادَتِكِ.'
t = re.sub(r'(<p class="hello" id="hello">)[^<]*(</p>)', lambda m: m.group(1) + HELLO + m.group(2), t, count=1)
t = t.replace('افْتَحِي الصَّنَادِيقَ التِّسْعَةَ لِتَحْصُلِي عَلَى شَهَادَتِكِ!', 'افْتَحِي كُلَّ الصَّنَادِيقِ لِتَحْصُلِي عَلَى شَهَادَتِكِ!')
sub('فَتَحَتْ صَنَادِيقَ الْمَهَارَاتِ التِّسْعَةَ، وَأَتْقَنَتْ مَهَارَاتِ الْعُلُومِ لِلْفَتْرَةِ الثَّانِيَةِ.',
    'فَتَحَتْ كُلَّ صَنَادِيقِ الْمَهَارَاتِ، وَأَتْقَنَتْ مَهَارَاتِ الْعُلُومِ لِلْفَتْرَتَيْنِ الْأُولَى وَالثَّانِيَةِ.')
sub('تَعَلَّمْنَا الْمَوَاطِنَ وَالسَّلَاسِلَ الْغِذَائِيَّةَ',
    'تَعَلَّمْنَا النَّبَاتَاتِ وَالْحَيَوَانَاتِ وَدَوْرَاتِ الْحَيَاةِ وَالْمَوَاطِنَ وَالسَّلَاسِلَ الْغِذَائِيَّةَ')
sub('مُفَاجَأَةُ الصُّنْدُوقِ:', 'هَدِيَّةُ الصُّنْدُوقِ:')

# own saved progress, separate from the other page
t = t.replace("'girl-boxes-v1'", "'all-skills-boxes-v1'").replace("'skills-practice-v1'", "'all-skills-practice-v1'")
assert 'التِّسْعَةَ' not in t, 'leftover nine'
open(out, 'w', encoding='utf-8').write(t)
print('ok', len(t))
