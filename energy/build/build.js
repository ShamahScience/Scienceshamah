/* مصادر الطاقة — الصف الخامس — أ/ شامه البقمي */
const pptxgen = require('pptxgenjs');
const fs = require('fs');
const SIZES = JSON.parse(fs.readFileSync(__dirname + '/sizes.json', 'utf8'));
const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE';
pres.title = 'مصادر الطاقة';
pres.author = 'أ/ شامه البقمي';
pres.rtlMode = true;
const W = 13.333, H = 7.5, FONT = 'Arial';
const K = {
  ink: '2A2440', muted: '6B6680', paper: 'FFFFFF', cream: 'FFF8EE',
  purple: '5B2E83', purpleSoft: 'EFE7F7', gold: 'D99A00', goldSoft: 'FFF3CF',
  teal: '13807F', tealSoft: 'E0F3F2', green: '2E8B4F', greenSoft: 'E3F4E8',
  orange: 'D9661F', orangeSoft: 'FDEBDD', blue: '2370B5', blueSoft: 'E3EEF9',
  red: 'C23B4E', redSoft: 'FBE4E8', hl: 'FFE97A', gray: 'B9B4C4', dark: '3E4152'
};
const AR = n => String(n).replace(/\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d]);
const T = o => Object.assign({ fontFace: FONT, rtlMode: true, lang: 'ar-SA', align: 'right', color: K.ink, margin: 6 }, o);
const IMG = n => __dirname + '/clip/' + n;

pres.defineSlideMaster({
  title: 'MAIN', background: { color: K.cream },
  objects: [
    { rect: { x: 0, y: 0, w: W, h: 0.95, fill: { color: K.paper }, line: { color: K.paper, width: 0.5 } } },
    { image: { x: 0.12, y: 0.03, w: 0.73, h: 0.9, path: IMG('researcher.png'), altText: 'الباحثة' } },
    { text: { text: 'إعداد: أ/ شامه البقمي', options: { x: 4.4, y: 6.93, w: 4.5, h: 0.46, fontFace: FONT, fontSize: 16, bold: true, color: K.purple, align: 'center', valign: 'middle', rtlMode: true, lang: 'ar-SA' } } }
  ]
});
const SL = [];
const add = (id, fn, opt = {}) => SL.push({ id, fn, opt });
const IDX = {};
const go = id => ({ slide: IDX[id] });

/* ---------- helpers ---------- */
function frame(s, ctx, title, color, o = {}) {
  s.addShape('rect', { x: 0, y: 0.95, w: W, h: 0.07, fill: { color }, line: { color, width: 0.5 } });
  s.addText(title, T({ x: 3.75, y: 0.1, w: 9.23, h: 0.76, fontSize: o.titleSize || 28, bold: true, valign: 'middle', color: K.ink }));
  if (ctx.page) s.addText('الكتاب المدرسي ص ' + ctx.page, T({ shape: 'roundRect', rectRadius: 0.2, x: 1.0, y: 0.24, w: 2.6, h: 0.48, fill: { color: K.goldSoft }, line: { color: K.gold, width: 1 }, fontSize: 14, bold: true, align: 'center', valign: 'middle', color: '7A5600' }));
  // footer
  s.addText([{ text: 'القائمة', options: { hyperlink: go('menu') } }], T({ shape: 'roundRect', rectRadius: 0.2, x: 0.35, y: 6.95, w: 1.35, h: 0.42, fill: { color: K.purple }, line: { color: K.purple, width: 1 }, color: K.paper, fontSize: 13, bold: true, align: 'center', valign: 'middle', objectName: 'lnk' }));
  s.addText(AR(ctx.n), T({ x: 12.3, y: 6.95, w: 0.7, h: 0.42, fontSize: 12, color: K.muted, align: 'center', valign: 'middle' }));
}
function strat(s, name) {
  s.addText([{ text: 'الاستراتيجية: ', options: { bold: true, color: K.purple } }, { text: name }], T({ shape: 'roundRect', rectRadius: 0.2, x: 7.9, y: 1.14, w: 5.08, h: 0.4, fill: { color: K.purpleSoft }, line: { color: K.purpleSoft, width: 0.5 }, fontSize: 13, valign: 'middle' }));
}
function fit(name, x, y, w, h) {
  const [iw, ih] = SIZES[name]; const r = Math.min(w / iw, h / ih);
  const ww = iw * r, hh = ih * r; return { x: x + (w - ww) / 2, y: y + (h - hh) / 2, w: ww, h: hh };
}
function clip(s, name, page, x, y, w, h, o = {}) {
  const c = o.frame || K.gold;
  s.addShape('roundRect', { rectRadius: 0.08, x, y, w, h, fill: { color: K.paper }, line: { color: c, width: 2 } });
  const g = fit(name, x + 0.08, y + 0.08, w - 0.16, h - 0.16 - (page ? 0.3 : 0));
  s.addImage(Object.assign({ path: IMG(name), altText: o.alt || 'صورة من الكتاب المدرسي', objectName: o.name || 'img' }, g));
  if (page) s.addText('الكتاب المدرسي ص ' + page, T({ x: x + 0.08, y: y + h - 0.38, w: w - 0.16, h: 0.3, fontSize: 11, bold: true, color: '7A5600', align: 'center', valign: 'middle' }));
}
function tbtn(s, label, x, y, w, h, key, o = {}) {
  s.addText(label, T({ shape: 'roundRect', rectRadius: 0.12, x, y, w, h, fill: { color: o.fill || K.paper }, line: { color: o.line || K.purple, width: o.lw || 1.5, dashType: o.dash || 'dash' }, color: o.color || K.purple, fontSize: o.size || 14, bold: true, align: 'center', valign: 'middle', objectName: 'trg:' + key }));
}
function rbox(s, text, x, y, w, h, key, o = {}) {
  s.addText(text, T({ shape: 'roundRect', rectRadius: 0.12, x, y, w, h, fill: { color: o.fill || K.greenSoft }, line: { color: o.line || K.green, width: 1.5 }, color: o.color || K.ink, fontSize: o.size || 14, bold: !!o.bold, align: o.align || 'right', valign: 'middle', objectName: (o.wipe ? 'wipe:' : 'tgt:') + key }));
}
function reveal(s, label, ans, key, x, y, w, h, o = {}) {
  const bw = o.bw || 2.0;
  s.addText(label, T({ shape: 'roundRect', rectRadius: 0.12, x: x + w - bw, y, w: bw, h, fill: { color: o.tag || K.gold }, line: { color: o.tag || K.gold, width: 1 }, color: K.paper, fontSize: o.tsize || 14, bold: true, align: 'center', valign: 'middle' }));
  tbtn(s, o.btn || 'اضغطي لإظهار الإجابة', x, y, w - bw - 0.1, h, key, { size: 13 });
  rbox(s, ans, x, y, w - bw - 0.1, h, key, { size: o.size || 14, bold: o.bold });
}
function box(s, text, x, y, w, h, o = {}) {
  s.addText(text, T(Object.assign({ shape: 'roundRect', rectRadius: o.r == null ? 0.12 : o.r, x, y, w, h, fill: { color: o.fill || K.paper }, line: { color: o.line || o.fill || K.paper, width: o.lw || 1.5 }, fontSize: o.size || 15, bold: !!o.bold, color: o.color || K.ink, align: o.align || 'right', valign: o.valign || 'middle' }, o.name ? { objectName: o.name } : {})));
}
function bulb(s, x, y, key) {
  // off bulb, glow appears on trigger
  s.addShape('rect', { x: x + 0.16, y: y + 0.55, w: 0.28, h: 0.22, fill: { color: '8C8C8C' }, line: { color: '6E6E6E', width: 1 } });
  s.addShape('ellipse', { x, y, w: 0.6, h: 0.62, fill: { color: 'E7E7E7' }, line: { color: '9A9A9A', width: 1.5 } });
  s.addShape('ellipse', { x: x - 0.22, y: y - 0.22, w: 1.04, h: 1.06, fill: { color: 'FFF3B0' }, line: { color: 'FFD84D', width: 3 }, objectName: 'tgt:' + key });
  s.addShape('ellipse', { x, y, w: 0.6, h: 0.62, fill: { color: 'FFD21F' }, line: { color: 'E0A800', width: 1.5 }, objectName: 'tgt:' + key });
}
const notes = (s, t) => s.addNotes(t);

/* ======================= slides ======================= */

/* 1 cover */
add('cover', (s, ctx) => {
  s.background = { color: '1E2A4A' };
  s.addImage({ path: IMG('pcover.jpg'), x: 0, y: 0, w: W, h: H, altText: 'مدينة الطاقة الذكية', objectName: 'img' });
  s.addText('إعداد: أ/ شامه البقمي', T({ shape: 'roundRect', rectRadius: 0.3, x: 0.35, y: 6.92, w: 3.2, h: 0.45, fill: { color: K.purple }, line: { color: 'FFFFFF', width: 1.5 }, color: K.paper, fontSize: 15, bold: true, align: 'center', valign: 'middle' }));
  s.addText([{ text: 'ابدئي الرحلة', options: { hyperlink: go('journey') } }], T({ shape: 'roundRect', rectRadius: 0.3, x: 5.37, y: 6.62, w: 2.6, h: 0.6, fill: { color: 'F2B705' }, line: { color: 'FFFFFF', width: 2 }, color: '2A2440', fontSize: 20, bold: true, align: 'center', valign: 'middle', objectName: 'lnk' }));
}, { notes: 'الغلاف: مدينة الطاقة الذكية – مصادر الطاقة. الزمن: دقيقة.\nراجعي القوانين الصفية مع الطالبات، ثم اسألي: «كيف ننقذ مدينتنا من التلوث؟»' });

/* 2 journey */
add('journey', (s, ctx) => {
  s.background = { color: '2A2440' };
  s.addImage({ path: IMG('pjourney.jpg'), x: 0, y: 0, w: W, h: H, altText: 'رحلة إلى مدينة الطاقة: خطوات الدرس', objectName: 'img' });
  s.addText([{ text: 'القائمة', options: { hyperlink: go('menu') } }], T({ shape: 'roundRect', rectRadius: 0.2, x: 11.75, y: 7.08, w: 1.4, h: 0.36, fill: { color: K.purple }, line: { color: 'FFFFFF', width: 1.5 }, color: K.paper, fontSize: 13, bold: true, align: 'center', valign: 'middle', objectName: 'lnk' }));
}, { notes: 'خريطة الرحلة: مهمة الرحلة، ونواتج التعلم، وخطوات الدرس من التمهيد إلى التقويم الختامي، ثم الخريطة المفاهيمية وتذكرة الخروج والواجب المنزلي. الزمن: دقيقة.' });

/* 3 outcomes */
add('goals', (s, ctx) => {
  frame(s, ctx, 'نواتج التعلم', K.purple);
  box(s, [{ text: 'السؤال الأساسي: ', options: { bold: true, color: K.purple } }, { text: 'ما المصادر التي يحصل منها الإنسان على الطاقة؟' }], 0.35, 1.25, 12.63, 0.7, { fill: K.purpleSoft, size: 20 });
  const G = [
    ['أتعرّف مصادر الطاقة التي يحصل منها الإنسان على الطاقة.', 'look'],
    ['أوضّح كيف يتكوّن الوقود الأحفوري.', 'stages'],
    ['أميّز بين موارد الطاقة المتجددة وغير المتجددة.', 'compare'],
    ['أوضّح أهمية ترشيد الطاقة، وأذكر طرائق الحدّ من هدرها.', 'waste'],
    ['أميّز بين الحقيقة والرأي فيما أقرأ (مهارة القراءة).', 'skill']
  ];
  G.forEach(([t, id], i) => {
    const y = 2.15 + i * 0.9;
    s.addText(AR(i + 1), T({ shape: 'ellipse', x: 12.28, y: y + 0.08, w: 0.6, h: 0.6, fill: { color: K.gold }, line: { color: K.gold, width: 1 }, color: K.paper, fontSize: 20, bold: true, align: 'center', valign: 'middle', margin: 0 }));
    box(s, t, 2.2, y, 9.95, 0.76, { fill: K.paper, line: K.purpleSoft, size: 19, bold: true, name: 'seq:' + (i + 1) });
    s.addText([{ text: 'انتقلي', options: { hyperlink: go(id) } }], T({ shape: 'roundRect', rectRadius: 0.2, x: 0.35, y: y + 0.13, w: 1.6, h: 0.5, fill: { color: K.teal }, line: { color: K.teal, width: 1 }, color: K.paper, fontSize: 14, bold: true, align: 'center', valign: 'middle', objectName: 'lnk' }));
  });
}, { notes: 'نواتج التعلم. الزمن: دقيقة. اضغطي لإظهار الناتج تلو الآخر، واقرئي مع الطالبات السؤال الأساسي (ص ١٧٦).\nزر «انتقلي» ينقلك إلى الجزء الخاص بكل ناتج.' });

/* 4 menu */
const MENU = [['opener', 'الفكرة العامة'], ['vocab', 'المفردات'], ['warm', 'التمهيد'], ['look', 'أنظر وأتساءل'], ['sim1', 'أستكشف: محاكاة الرياح'], ['sim2', 'أستكشف: مدينة الطاقة'],
  ['skill', 'حقيقة أم رأي'], ['read', 'الفهم القرائي'], ['stages', 'تكوّن الوقود الأحفوري'], ['uses', 'استعمالات الوقود'], ['nonren', 'غير المتجددة'], ['ren', 'المتجددة'],
  ['compare', 'أقارن'], ['apply', 'أطبّق وأحل'], ['conclude', 'أستنتج'], ['quiz1', 'التقويم الختامي'], ['map', 'خريطة المفاهيم'], ['exit', 'تذكرة الخروج']];
add('menu', (s, ctx) => {
  frame(s, ctx, 'قائمة الدرس', K.teal);
  const cols = 3, bw = 3.95, bh = 0.72, gx = 0.39, gy = 0.2;
  MENU.forEach(([id, t], i) => {
    const r = Math.floor(i / cols), c = i % cols;
    const x = W - 0.35 - (c + 1) * bw - c * gx, y = 1.3 + r * (bh + gy);
    const col = [K.teal, K.purple, K.orange][c];
    s.addText([{ text: AR(i + 1) + '. ' + t, options: { hyperlink: go(id) } }], T({ shape: 'roundRect', rectRadius: 0.2, x, y, w: bw, h: bh, fill: { color: K.paper }, line: { color: col, width: 2 }, color: col, fontSize: 18, bold: true, align: 'center', valign: 'middle', objectName: 'lnk' }));
  });
}, { notes: 'قائمة الدرس: اضغطي على أي جزء للانتقال إليه. زر «القائمة» أسفل كل شريحة يعيدك إلى هنا.' });

/* 5 opener p172 */
add('opener', (s, ctx) => {
  frame(s, ctx, 'الفصل السادس: حماية موارد الأرض', K.orange);
  strat(s, 'التساؤل وإثارة التفكير');
  clip(s, 'unit.jpg', '', 0.35, 1.25, 2.55, 3.15, { frame: K.orange, alt: 'الوحدة الثالثة: الأرض ومواردها' });
  clip(s, 'p172.jpg', '١٧٢', 3.05, 1.25, 4.3, 5.5, { frame: K.orange });
  box(s, [{ text: 'قال تعالى: ', options: { bold: true, color: K.green } }, { text: '﴿وَسَخَّرَ لَكُم مَّا فِي السَّمَاوَاتِ وَمَا فِي الْأَرْضِ جَمِيعًا مِّنْهُ ۚ إِنَّ فِي ذَٰلِكَ لَآيَاتٍ لِّقَوْمٍ يَتَفَكَّرُونَ﴾ ', options: { bold: true } }, { text: '[الجاثية: ١٣]', options: { color: K.muted, fontSize: 13 } }], 7.55, 1.7, 5.43, 1.25, { fill: K.greenSoft, line: K.green, size: 17 });
  box(s, [{ text: 'الفكرة العامة: ', options: { bold: true, color: K.orange } }, { text: 'ما موارد الأرض؟ وكيف يمكننا المحافظة عليها؟', options: { bold: true } }], 7.55, 3.1, 5.43, 0.85, { fill: K.orangeSoft, line: K.orange, size: 17 });
  box(s, [{ text: 'الدرس الأول: ', options: { bold: true, color: K.purple } }, { text: 'ما المصادر التي يحصل منها الإنسان على الطاقة؟', options: { breakLine: true } }, { text: 'الدرس الثاني: ', options: { bold: true, color: K.purple } }, { text: 'ما أهمية المحافظة على الماء والهواء خاليين من التلوث؟' }], 7.55, 4.1, 5.43, 1.25, { fill: K.paper, line: K.purpleSoft, size: 15 });
  reveal(s, 'من الصورة', 'النفط؛ فهو مورد رئيس للطاقة (ص ١٧٢).', 'op', 7.55, 5.55, 5.43, 0.95, { bw: 1.5, size: 15, bold: true });
  box(s, 'أذكر موردًا من موارد الأرض تظهره الصورة.', 0.35, 4.6, 2.55, 1.9, { fill: K.goldSoft, line: K.gold, size: 15, bold: true, align: 'center' });
}, { page: '١٧٢', notes: 'افتتاحية الفصل (ص ١٧٢). الزمن: دقيقتان. استراتيجية: التساؤل.\nاقرئي الآية الكريمة، ثم الفكرة العامة والأسئلة الأساسية للدرسين. اسألي: ما المورد الذي تظهره الصورة؟ ثم أظهري الإجابة.' });

/* 6 vocabulary: one slide per term */
const VOC = [
  ['الأحفورة', 'بقايا مخلوق كان يعيش في الماضي السحيق.', 'هذه القوقعة الموجودة على اليابسة أحفورة لمخلوق حيّ كان يعيش في الماء. (ص ١٧٦)', 'v0.jpg', K.orange, K.orangeSoft],
  ['الوقود الأحفوري', 'مورد من موارد الطاقة تشكّل قبل ملايين السنين من بقايا النباتات والحيوانات التي دُفنت في باطن الأرض.', 'يُعدّ الوقود الأحفوري مورد الطاقة الرئيس في الحياة المعاصرة. (ص ١٧٧)', 'v1.jpg', K.dark, 'E9E9F0'],
  ['موارد الطاقة غير المتجددة', 'موارد الطاقة التي يمكن استغلالها، ويكون معدل استهلاكها أكبر من معدل تكوّنها، وتحتاج إلى ملايين السنين لإعادة إنتاجها؛ مما يجعلها قابلة للنفاد، ومنها النفط.', 'تشمل موارد الطاقة غير المتجددة الوقود الأحفوري بجميع أشكاله. (ص ١٧٧)', 'v2.jpg', K.red, K.redSoft],
  ['موارد الطاقة المتجددة', 'موارد يمكن أن تتجدد باستمرار.', 'من موارد الطاقة المتجددة: الطاقة الشمسية، وطاقة المياه الجارية، وطاقة الرياح. (ص ١٧٨)', 'v3.jpg', K.green, K.greenSoft]
];
VOC.forEach(([t, d, ex, img, c, soft], i) => add(i ? 'vocab' + (i + 1) : 'vocab', (s, ctx) => {
  frame(s, ctx, 'مفردات الدرس (' + AR(i + 1) + ' من ٤)', c);
  strat(s, 'أتوقّع المعنى ثم أتحقّق');
  // picture from the book
  s.addShape('roundRect', { rectRadius: 0.08, x: 0.35, y: 1.7, w: 4.3, h: 3.55, fill: { color: K.paper }, line: { color: c, width: 2 } });
  s.addImage(Object.assign({ path: IMG(img), altText: t, objectName: 'img' }, fit(img, 0.45, 1.8, 4.1, 3.05)));
  s.addText('الكتاب المدرسي ص ١٧٣', T({ x: 0.45, y: 4.88, w: 4.1, h: 0.3, fontSize: 11, bold: true, color: '7A5600', align: 'center' }));
  // the term
  s.addText(t, T({ shape: 'roundRect', rectRadius: 0.15, x: 4.9, y: 1.7, w: 8.08, h: 0.95, fill: { color: c }, line: { color: c, width: 1 }, color: K.paper, fontSize: 32, bold: true, align: 'center', valign: 'middle' }));
  // step 1: my prediction
  s.addText([{ text: '١ أتوقّع: ', options: { bold: true, color: c } }, { text: 'ما معنى هذه المفردة بكلماتي؟' }], T({ x: 4.9, y: 2.8, w: 8.08, h: 0.45, fontSize: 17 }));
  s.addShape('roundRect', { rectRadius: 0.1, x: 4.9, y: 3.28, w: 8.08, h: 0.95, fill: { color: K.paper }, line: { color: c, width: 1.5, dashType: 'dash' } });
  s.addText('تكتب الطالبة توقّعها هنا أو تقوله لزميلتها…', T({ x: 5.0, y: 3.3, w: 7.88, h: 0.9, fontSize: 14, color: K.muted, valign: 'middle' }));
  // step 2: the book definition
  s.addText([{ text: '٢ أتحقّق: ', options: { bold: true, color: c } }, { text: 'تعريف الكتاب المدرسي' }], T({ x: 4.9, y: 4.38, w: 8.08, h: 0.45, fontSize: 17 }));
  tbtn(s, 'اضغطي لإظهار التعريف', 4.9, 4.86, 8.08, 1.0, 'vd', { line: c, color: c, size: 17 });
  rbox(s, d, 4.9, 4.86, 8.08, 1.0, 'vd', { fill: soft, line: c, size: d.length > 90 ? 15.5 : 19, bold: true });
  // step 3: in a sentence from the book
  s.addText([{ text: '٣ أستعمل: ', options: { bold: true, color: c } }, { text: 'المفردة في جملة' }], T({ x: 0.35, y: 5.45, w: 4.3, h: 0.45, fontSize: 17 }));
  tbtn(s, 'جملة من الكتاب', 0.35, 5.95, 12.63, 0.75, 'vs', { line: c, color: c, size: 16 });
  rbox(s, ex, 0.35, 5.95, 12.63, 0.75, 'vs', { fill: K.paper, line: c, size: 16, bold: true });
}, { page: '١٧٣', notes: 'المفردة ' + AR(i + 1) + ' من ٤: «' + t + '». الزمن: دقيقة.\n١ تتوقّع الطالبات المعنى بكلماتهن.\n٢ تضغط المعلمة لإظهار تعريف الكتاب (ص ١٧٣)، وتقارن الطالبات توقّعاتهن به.\n٣ تُظهر المعلمة جملة من الكتاب تستعمل المفردة.' }));

/* 7 warm-up */
add('warm', (s, ctx) => {
  frame(s, ctx, 'التمهيد: كيف تعمل مدينة الطاقة؟', K.teal);
  strat(s, 'العصف الذهني');
  box(s, 'في صباح يوم دراسي: أضاءت نورة مصباح غرفتها، ثم ركبت الحافلة إلى المدرسة، وكانت المدفأة تعمل في الصف. من أين جاءت الطاقة في كل موقف؟', 0.35, 1.7, 12.63, 1.0, { fill: K.tealSoft, line: K.teal, size: 18, bold: true });
  const A = [
    ['إضاءة المصباح', 'الكهرباء؛ ويُستعمل الوقود الأحفوري في توليد الطاقة الكهربائية (ص ١٧٧).'],
    ['ركوب الحافلة', 'الوقود الأحفوري؛ فهو يُستعمل في النقل (ص ١٧٧).'],
    ['تشغيل المدفأة', 'الوقود الأحفوري؛ فهو يُستعمل في التدفئة (ص ١٧٧).']
  ];
  A.forEach(([t, a], i) => {
    const x = W - 0.35 - (i + 1) * 4.05 - i * 0.24;
    box(s, t, x, 2.95, 4.05, 0.7, { fill: [K.gold, K.blue, K.orange][i], color: K.paper, size: 19, bold: true, align: 'center' });
    tbtn(s, 'من أين جاءت الطاقة؟', x, 3.75, 4.05, 1.45, 'w' + i, { size: 16 });
    rbox(s, a, x, 3.75, 4.05, 1.45, 'w' + i, { size: 16, bold: true });
  });
  box(s, 'سؤال الرحلة: هل يمكن أن تستمر مدينتنا في الحصول على الطاقة إذا نفد الوقود الأحفوري؟ سنكتشف الإجابة في رحلتنا.', 0.35, 5.45, 12.63, 0.95, { fill: K.goldSoft, line: K.gold, size: 17, bold: true });
}, { notes: 'التمهيد. الزمن: ٣ دقائق. استراتيجية العصف الذهني.\nتقترح الطالبات مصدر الطاقة في كل موقف، ثم تُظهر المعلمة الإجابة.\nسؤال الرحلة يُترك مفتوحًا، ونعود إليه في «أستنتج».' });

/* 8 look & wonder p174 */
add('look', (s, ctx) => {
  frame(s, ctx, 'أنظر وأتساءل', K.blue);
  strat(s, 'أنظر وأتساءل (التفكير البصري)');
  clip(s, 'p174_photo.jpg', '١٧٤', 0.35, 1.25, 5.6, 5.55, { frame: K.blue, alt: 'مراوح الرياح' });
  box(s, 'تحوّل هذه المراوح طاقة حركة الهواء إلى طاقة يمكن استعمالها في تحريك الأجسام وتوليد الكهرباء. كيف يتم ذلك؟', 6.2, 1.7, 6.78, 1.3, { fill: K.blueSoft, line: K.blue, size: 19, bold: true });
  const Q = [['ماذا ألاحظ في الصورة؟', 'مراوح كبيرة مثبّتة على أعمدة طويلة، تدير الرياحُ ريشاتها.'], ['ما الأسئلة التي تخطر ببالي؟', 'كيف تتحوّل حركة الريشات إلى كهرباء؟ وكيف تصل الكهرباء إلى المنازل؟']];
  Q.forEach(([q, a], i) => reveal(s, q, a, 'lq' + i, 6.2, 3.2 + i * 1.08, 6.78, 0.92, { bw: 2.6, tag: K.blue, size: 14 }));
  reveal(s, 'الإجابة', 'تدير الرياح ريشات المروحة، فتنتقل حركتها بنواقل إلى مولّد كهربائي يولّد الكهرباء، ثم تُنقل الكهرباء عبر الأسلاك إلى المنازل والمنشآت (ص ١٧٨).', 'la', 6.2, 5.4, 6.78, 1.3, { bw: 1.4, size: 15, bold: true });
}, { page: '١٧٤', notes: 'أنظر وأتساءل (ص ١٧٤). الزمن: دقيقتان. استراتيجية التفكير البصري.\nتلاحظ الطالبات الصورة وتطرح أسئلتها، ثم تُظهر المعلمة الإجابة المأخوذة من الكتاب (ص ١٧٨).' });

/* 9 simulation 1: wind */
add('sim1', (s, ctx) => {
  frame(s, ctx, 'أستكشف بالمحاكاة: مختبر طاقة الرياح', K.green);
  strat(s, 'المحاكاة والاستقصاء');
  // scene
  s.addShape('rect', { x: 0.35, y: 1.25, w: 6.9, h: 5.55, fill: { color: 'DDF0FB' }, line: { color: K.blue, width: 2 } });
  s.addShape('rect', { x: 0.35, y: 5.75, w: 6.9, h: 1.05, fill: { color: 'A9D98E' }, line: { color: '86B96A', width: 1 } });
  // wind arrows
  [2.0, 2.8, 3.6].forEach((y, i) => s.addShape('line', { x: 5.3, y, w: 1.6, h: 0, line: { color: '5AA0D8', width: 4, beginArrowType: 'triangle' }, objectName: 'tgt:wind' }));
  s.addText('الرياح', T({ x: 5.4, y: 1.45, w: 1.5, h: 0.4, fontSize: 15, bold: true, color: K.blue, align: 'center', objectName: 'tgt:wind' }));
  // tower
  s.addShape('trapezoid', { x: 2.55, y: 2.85, w: 0.5, h: 3.1, fill: { color: 'F4F6F8' }, line: { color: '8F9AA6', width: 1.5 } });
  s.addShape('roundRect', { rectRadius: 0.08, x: 2.62, y: 2.62, w: 0.9, h: 0.38, fill: { color: 'E1E6EC' }, line: { color: '8F9AA6', width: 1.5 } });
  s.addImage({ path: IMG('rotor.png'), x: 1.3, y: 1.51, w: 2.6, h: 2.6, altText: 'ريشات المروحة', objectName: 'spin:wind:900' });
  // generator label
  s.addText('مولّد', T({ x: 3.45, y: 2.55, w: 0.9, h: 0.4, fontSize: 12, bold: true, color: K.dark, align: 'center' }));
  // wire to house
  s.addShape('line', { x: 2.8, y: 5.9, w: 2.3, h: 0, line: { color: '555555', width: 2.5 } });
  s.addShape('line', { x: 2.8, y: 5.9, w: 2.3, h: 0, line: { color: 'FFB800', width: 4, dashType: 'dash' }, objectName: 'tgt:wind' });
  // house
  s.addShape('triangle', { x: 4.85, y: 4.15, w: 1.9, h: 0.85, fill: { color: 'C9573B' }, line: { color: 'A8432C', width: 1 } });
  s.addShape('rect', { x: 5.0, y: 5.0, w: 1.6, h: 1.0, fill: { color: 'F7E7C9' }, line: { color: 'B89B6A', width: 1 } });
  bulb(s, 5.5, 5.1, 'wind');
  tbtn(s, 'شغّلي الرياح', 0.55, 6.1, 2.0, 0.55, 'wind', { fill: K.green, line: K.green, color: K.paper, dash: 'solid', size: 16 });
  // steps
  box(s, 'خطوات المحاكاة', 7.45, 1.7, 5.53, 0.48, { fill: K.green, color: K.paper, size: 16, bold: true, align: 'center' });
  const ST = ['١ أضغط «شغّلي الرياح» وألاحظ المراوح والمصباح.', '٢ الرياح تدير المراوح المثبّتة على العمود.', '٣ تنتقل حركة المراوح بنواقل إلى مولّد كهربائي.', '٤ تُنقل الكهرباء عبر الأسلاك إلى المنازل.'];
  ST.forEach((t, i) => box(s, t, 7.45, 2.27 + i * 0.52, 5.53, 0.46, { fill: K.paper, line: K.greenSoft, size: 14, name: i ? 'tgt:wind' : undefined }));
  reveal(s, 'ماذا حدث للمصباح؟ لماذا؟', 'أضاء؛ لأن المولّد حوّل حركة المراوح إلى كهرباء وصلت إلى المنزل عبر الأسلاك (ص ١٧٨).', 's1a', 7.45, 4.45, 5.53, 1.0, { bw: 2.0, tag: K.green, size: 13.5, tsize: 13 });
  reveal(s, 'أين تكون جدواها أكبر؟', 'في المناطق التي تهبّ فيها الرياح باستمرار (ص ١٧٨).', 's1b', 7.45, 5.6, 5.53, 0.95, { bw: 2.0, tag: K.green, size: 14, tsize: 13 });
}, { notes: 'أستكشف بالمحاكاة: طاقة الرياح. الزمن: ٤ دقائق. استراتيجية المحاكاة والاستقصاء.\nاضغطي «شغّلي الرياح»: تهبّ الرياح، وتدور المراوح، ويصل التيار إلى المنزل، فيضيء المصباح، وتظهر خطوات العملية.\nالمعلومات العلمية من الكتاب ص ١٧٨ (طاقة الرياح).\nملاحظة: نشاط «أستكشف» في الكتاب ص ١٧٥ يمكن تنفيذه هنا أيضًا.' });

/* 10 simulation 2: energy city */
add('sim2', (s, ctx) => {
  frame(s, ctx, 'أستكشف بالمحاكاة: أشغّل محطات مدينة الطاقة', K.green, { titleSize: 26 });
  strat(s, 'المحاكاة والملاحظة');
  const cw = 4.05, gap = 0.24, y0 = 1.7, ch = 3.65;
  const X = i => W - 0.35 - (i + 1) * cw - i * gap;
  // panel bgs
  [['محطة الطاقة الشمسية', K.gold], ['محطة طاقة المياه (السد)', K.blue], ['محطة الوقود الأحفوري', K.dark]].forEach(([t, c], i) => {
    s.addShape('roundRect', { rectRadius: 0.1, x: X(i), y: y0, w: cw, h: ch, fill: { color: 'EAF5FC' }, line: { color: c, width: 2 } });
    box(s, t, X(i), y0, cw, 0.48, { fill: c, color: K.paper, size: 16, bold: true, align: 'center', r: 0.1 });
    s.addShape('rect', { x: X(i) + 0.05, y: y0 + 2.85, w: cw - 0.1, h: 0.75, fill: { color: 'B5DE9C' }, line: { color: 'B5DE9C', width: 0.5 } });
  });
  // solar
  let x = X(0);
  s.addShape('ellipse', { x: x + 0.25, y: y0 + 0.65, w: 0.95, h: 0.95, fill: { color: 'FFC928' }, line: { color: 'F29E00', width: 2 }, objectName: 'tgt:sun' });
  [0, 1, 2].forEach(k => s.addShape('line', { x: x + 1.1 + k * 0.25, y: y0 + 1.45 + k * 0.1, w: 0.55, h: 0.75, line: { color: 'F29E00', width: 3, dashType: 'dash', endArrowType: 'triangle' }, objectName: 'tgt:sun' }));
  s.addShape('parallelogram', { x: x + 1.4, y: y0 + 2.3, w: 1.6, h: 0.7, fill: { color: '2B4C8C' }, line: { color: 'C9D3E6', width: 2 } });
  bulb(s, x + 3.2, y0 + 2.0, 'sun');
  // water
  x = X(1);
  s.addShape('rect', { x: x + 0.3, y: y0 + 0.7, w: 0.9, h: 2.2, fill: { color: 'A8A8A8' }, line: { color: '7D7D7D', width: 1.5 } });
  s.addShape('rect', { x: x + 0.05, y: y0 + 0.9, w: 0.25, h: 2.0, fill: { color: '3E8BD6' }, line: { color: '3E8BD6', width: 0.5 } });
  s.addShape('rect', { x: x + 1.2, y: y0 + 2.2, w: 1.4, h: 0.55, fill: { color: '5CA8EA' }, line: { color: '5CA8EA', width: 0.5 }, objectName: 'wipe:dam' });
  s.addImage({ path: IMG('wheel.png'), x: x + 2.0, y: y0 + 1.75, w: 1.0, h: 1.0, altText: 'عجلة المولّد', objectName: 'spin:dam:1200' });
  bulb(s, x + 3.2, y0 + 1.95, 'dam');
  // fossil
  x = X(2);
  s.addShape('rect', { x: x + 0.4, y: y0 + 1.75, w: 1.8, h: 1.15, fill: { color: '8E7F74' }, line: { color: '6A5D54', width: 1.5 } });
  s.addShape('rect', { x: x + 1.65, y: y0 + 0.95, w: 0.35, h: 0.85, fill: { color: '6A5D54' }, line: { color: '574B44', width: 1 } });
  [[1.45, 0.75, 0.6], [1.0, 0.6, 0.7], [0.55, 0.85, 0.55]].forEach(([dx, dy, d]) => s.addShape('ellipse', { x: x + dx, y: y0 + dy, w: d, h: d * 0.75, fill: { color: '9C9C9C' }, line: { color: '7F7F7F', width: 1 }, objectName: 'tgt:fos' }));
  s.addShape('rect', { x: x + 0.65, y: y0 + 2.15, w: 0.5, h: 0.45, fill: { color: 'FF8A3D' }, line: { color: 'D9661F', width: 1 }, objectName: 'tgt:fos' });
  bulb(s, x + 3.2, y0 + 1.95, 'fos');
  // buttons + results
  const R = [['أشرقت الشمس', 'sun', 'تُنتج الطاقة الشمسية الكهرباء مباشرة أو تُسخّن المياه، وتستمر ما بقيت الشمس مشتعلة (ص ١٧٨).', K.gold],
    ['افتحي بوابة السد', 'dam', 'حركة الماء تحرّك المولّدات الكهربائية، فتولّد الطاقة ليلًا ونهارًا (ص ١٧٨).', K.blue],
    ['احرقي الوقود', 'fos', 'حرق الوقود الأحفوري يولّد الكهرباء، لكنه محدود وسوف ينفد يومًا ما (ص ١٧٧).', K.dark]];
  R.forEach(([b, k, t, c], i) => {
    tbtn(s, b, X(i) + 0.15, y0 + 3.0, 1.9, 0.5, k, { fill: c, line: c, color: K.paper, dash: 'solid', size: 14 });
    s.addText('', T({ shape: 'roundRect', rectRadius: 0.1, x: X(i), y: 5.45, w: cw, h: 1.3, fill: { color: K.paper }, line: { color: K.gray, width: 1, dashType: 'dash' } }));
    rbox(s, t, X(i), 5.45, cw, 1.3, k, { line: c, fill: K.paper, size: 14, bold: true });
  });
}, { notes: 'أستكشف بالمحاكاة: محطات مدينة الطاقة. الزمن: ٤ دقائق. استراتيجية المحاكاة والملاحظة.\nتضغط الطالبات زر كل محطة وتلاحظن ما يحدث، ثم تقرأ إحداهن النتيجة.\nسؤال للنقاش: أيّ المحطات تعتمد على مورد يمكن أن ينفد؟\nالمعلومات من الكتاب ص ١٧٧–١٧٨.' });

/* 11 reading skill: fact or opinion (skill only) */
add('skill', (s, ctx) => {
  frame(s, ctx, 'مهارة القراءة: حقيقة أم رأي', K.purple);
  strat(s, 'حقيقة أم رأي');
  s.addShape('roundRect', { rectRadius: 0.08, x: 0.35, y: 1.7, w: 3.3, h: 2.35, fill: { color: K.paper }, line: { color: K.purple, width: 2 } });
  s.addImage(Object.assign({ path: IMG('p176_fo.jpg'), altText: 'مهارة القراءة: حقيقة أم رأي', objectName: 'img' }, fit('p176_fo.jpg', 0.45, 1.8, 3.1, 1.85)));
  s.addText('الكتاب المدرسي ص ١٧٦', T({ x: 0.45, y: 3.7, w: 3.1, h: 0.3, fontSize: 11, bold: true, color: '7A5600', align: 'center' }));
  box(s, [{ text: 'أسأل نفسي:', options: { bold: true, color: K.purple, breakLine: true } }, { text: 'هل يمكن إثبات العبارة؟', options: { breakLine: true } }, { text: 'نعم ← حقيقة', options: { bold: true, color: K.green, breakLine: true } }, { text: 'لا ← رأي', options: { bold: true, color: K.orange } }], 0.35, 4.25, 3.3, 2.3, { fill: K.purpleSoft, line: K.purple, size: 17, align: 'center' });
  box(s, [{ text: 'الحقيقة: ', options: { bold: true, color: K.green } }, { text: 'معلومة يمكن إثباتها والتحقق منها.' }], 7.0, 1.7, 5.98, 0.75, { fill: K.greenSoft, line: K.green, size: 18 });
  box(s, [{ text: 'الرأي: ', options: { bold: true, color: K.orange } }, { text: 'ما يعتقده الشخص أو يشعر به، ولا يمكن إثباته.' }], 3.85, 1.7, 3.0, 0.75, { fill: K.orangeSoft, line: K.orange, size: 15 });
  const F = [['النفط مورد رئيس للطاقة.', 'حقيقة؛ لأنه يمكن إثباتها (ص ١٧٢).'], ['طاقة الرياح أجمل مصادر الطاقة.', 'رأي؛ لأنه يعبّر عن شعور ولا يمكن إثباته.'], ['تتكوّن الأحافير في الصخور الرسوبية.', 'حقيقة؛ لأنه يمكن إثباتها (ص ١٧٦).'], ['أفضّل الطاقة الشمسية على طاقة المياه.', 'رأي؛ لأنه يعبّر عن تفضيل شخصي.']];
  F.forEach(([q, a], i) => {
    const y = 2.7 + i * 1.0;
    box(s, q, 7.0, y, 5.98, 0.85, { fill: K.paper, line: K.purpleSoft, size: 17, bold: true });
    tbtn(s, 'حقيقة أم رأي؟', 3.85, y, 3.0, 0.85, 'f' + i, { size: 15 });
    rbox(s, a, 3.85, y, 3.0, 0.85, 'f' + i, { size: 13.5, bold: true, fill: a.startsWith('حقيقة') ? K.greenSoft : K.orangeSoft, line: a.startsWith('حقيقة') ? K.green : K.orange });
  });
}, { page: '١٧٦', notes: 'مهارة القراءة: حقيقة أم رأي (ص ١٧٦). الزمن: ٣ دقائق.\nتسأل الطالبة نفسها: هل يمكن إثبات العبارة؟ ثم تقرّر: حقيقة أم رأي؟ وتُظهر المعلمة الإجابة.\nتستعمل الطالبات المهارة في «أختبر نفسي» بعد كل جزء.' });

/* 12 reading comprehension: highlighting on the textbook page itself */
const HL = JSON.parse(fs.readFileSync(__dirname + '/hl.json', 'utf8'));
add('read', (s, ctx) => {
  frame(s, ctx, 'الفهم القرائي: ما الوقود الأحفوري؟', K.purple);
  strat(s, 'التظليل: أظلّل الدليل في صفحة الكتاب');
  s.addShape('rect', { x: 0.35, y: 1.6, w: 3.85, h: 5.25, fill: { color: K.paper }, line: { color: K.purple, width: 2 } });
  const g = fit('p176_page.jpg', 0.42, 1.65, 3.71, 5.15);
  s.addImage(Object.assign({ path: IMG('p176_page.jpg'), altText: 'نص الكتاب: ما الوقود الأحفوري؟ ص ١٧٦', objectName: 'img' }, g));
  const RQ = [
    ['استخراج معلومة', 'ممّ تحصل النباتات على الطاقة لنموها؟', 'من طاقة الشمس.'],
    ['تحديد المفهوم', 'ما الأحافير؟', 'بقايا المخلوقات الحية التي عاشت في الماضي أو آثارها المحفوظة في الصخور الرسوبية.'],
    ['التسلسل', 'ماذا يتكوّن أولًا من النباتات المدفونة؟ وإلامَ يتحوّل؟', 'يتكوّن الخُثّ أولًا، ثم يتحوّل إلى الفحم الحجري بتراكم الطبقات وازدياد الضغط والحرارة.'],
    ['السبب والنتيجة', 'ما الذي يحوّل بقايا المخلوقات البحرية إلى نفط وغاز طبيعي؟', 'الضغط والحرارة وتأثير البكتيريا.'],
    ['حقيقة أم رأي', '«الفحم الحجري والنفط والغاز الطبيعي وقود أحفوري».', 'حقيقة؛ لأنه يمكن إثباتها من النص.']
  ];
  RQ.forEach((q, i) => {
    const [fy, fh] = HL[i];
    s.addImage({ path: IMG('hl' + i + '.jpg'), x: g.x, y: g.y + fy * g.h, w: g.w, h: fh * g.h, altText: 'تظليل الدليل', objectName: 'tgt:rq' + i });
  });
  RQ.forEach(([k, q, a], i) => {
    const y = 1.62 + i * 1.05;
    s.addText(AR(i + 1), T({ shape: 'ellipse', x: 12.5, y: y + 0.04, w: 0.42, h: 0.42, fill: { color: K.purple }, line: { color: K.purple, width: 1 }, color: K.paper, fontSize: 14, bold: true, align: 'center', valign: 'middle', margin: 0 }));
    s.addText([{ text: k + ': ', options: { bold: true, color: K.purple } }, { text: q, options: { bold: true } }], T({ x: 4.4, y, w: 8.05, h: 0.5, fontSize: 15, valign: 'middle' }));
    tbtn(s, 'أظلّل الدليل في الصفحة وأُظهر الإجابة', 4.4, y + 0.5, 8.58, 0.47, 'rq' + i, { size: 13.5 });
    rbox(s, a, 4.4, y + 0.5, 8.58, 0.47, 'rq' + i, { size: 14, bold: true });
  });
}, { page: '١٧٦', notes: 'الفهم القرائي على صفحة الكتاب نفسها (ص ١٧٦). الزمن: ٦ دقائق. استراتيجية التظليل.\n١ تقرأ الطالبات النص في صفحة الكتاب قراءة صامتة.\n٢ لكل سؤال: تحدّد الطالبة السطر الذي فيه الدليل، ثم تضغط المعلمة الزر فيُظلَّل الدليل باللون الأصفر في صفحة الكتاب وتظهر الإجابة.\nأنواع الأسئلة: استخراج معلومة، تحديد المفهوم، التسلسل، السبب والنتيجة، حقيقة أم رأي.' });

/* 13 test yourself p176 */
add('t176', (s, ctx) => {
  frame(s, ctx, 'أختبر نفسي', K.red);
  strat(s, 'فكّر – زاوج – شارك');
  clip(s, 'p176_fossil.jpg', '١٧٦', 0.35, 1.25, 4.0, 4.4, { frame: K.red, alt: 'أحفورة لمخلوق حي كان يعيش في الماء' });
  box(s, 'هذه القوقعة الموجودة على اليابسة أحفورة لمخلوق حيّ كان يعيش في الماء.', 0.35, 5.8, 4.0, 0.95, { fill: K.redSoft, line: K.red, size: 14, bold: true });
  box(s, [{ text: 'حقيقة أم رأي؟ ', options: { bold: true, color: K.red } }, { text: 'الطاقة التي نحصل عليها من الوقود الأحفوري مستمدة من طاقة الشمس. هل هذه العبارة حقيقة أم رأي؟' }], 4.6, 1.7, 8.38, 1.05, { fill: K.paper, line: K.redSoft, size: 17 });
  reveal(s, 'الإجابة', 'حقيقة؛ لأنه يمكن إثباتها: فالنباتات تستعمل طاقة الشمس لنموها، وينتقل جزء منها إلى الحيوانات، ومن بقاياها المدفونة يتكوّن الوقود الأحفوري.', 'ta', 4.6, 2.85, 8.38, 1.25, { bw: 1.4, size: 15, bold: true });
  box(s, [{ text: 'التفكير الناقد: ', options: { bold: true, color: K.red } }, { text: 'لماذا لا يمكن العثور على الأحافير في الصخور النارية؟' }], 4.6, 4.35, 8.38, 0.8, { fill: K.paper, line: K.redSoft, size: 17 });
  reveal(s, 'الإجابة', 'لأن الصخور النارية تتكوّن من مواد منصهرة، فتنصهر بقايا المخلوقات وتتحطّم؛ أما الأحافير فتُحفظ في الصخور الرسوبية.', 'tb', 4.6, 5.25, 8.38, 1.25, { bw: 1.4, size: 15, bold: true });
}, { page: '١٧٦', notes: 'أختبر نفسي (ص ١٧٦). الزمن: ٣ دقائق.\nتنبيه للمعلمة: إجابة سؤال «حقيقة أم رأي» هنا: حقيقة (وليست رأيًا)؛ لأن النص يثبت أن النباتات تستعمل طاقة الشمس، وأن الوقود الأحفوري يتكوّن من بقايا النباتات والحيوانات.' });

/* 14 stages p177 */
add('stages', (s, ctx) => {
  frame(s, ctx, 'مراحل تكوّن الوقود الأحفوري', K.orange);
  strat(s, 'التسلسل (خريطة التدفق)');
  const ROWS = [
    ['مراحل تكوّن الفحم', K.purple, [['c1.jpg', '١ المخلوقات الميتة تكوّن الخُثّ.'], ['c2.jpg', '٢ تراكم الرسوبيات فوق الخُثّ.'], ['c3.jpg', '٣ تحوّل الخُثّ إلى فحم حجري بفعل الضغط.']]],
    ['مراحل تكوّن النفط والغاز', K.blue, [['o1.jpg', '١ سقوط المخلوقات البحرية الميتة إلى قاع البحر.'], ['o2.jpg', '٢ المخلوقات الميتة تُدفن في الرسوبيات.'], ['o3.jpg', '٣ الضغط والحرارة يشكّلان النفط والغاز.']]]
  ];
  let n = 1;
  ROWS.forEach(([t, c, st], r) => {
    const y = 1.68 + r * 2.62;
    box(s, t, 11.0, y, 1.98, 2.45, { fill: c, color: K.paper, size: 18, bold: true, align: 'center' });
    st.forEach(([img, cap], i) => {
      const x = 7.45 - i * 3.55;
      s.addShape('roundRect', { rectRadius: 0.08, x, y, w: 3.35, h: 2.45, fill: { color: K.paper }, line: { color: c, width: 1.5 }, objectName: 'seq:' + n });
      const g = fit(img, x + 1.75, y + 0.1, 1.5, 2.25);
      s.addImage(Object.assign({ path: IMG(img), altText: cap, objectName: 'seq:' + n }, g));
      s.addText(cap, T({ x: x + 0.08, y: y + 0.1, w: 1.65, h: 2.25, fontSize: 14, bold: true, valign: 'middle', objectName: 'seq:' + n }));
      if (i < 2) s.addShape('line', { x: x - 0.2, y: y + 1.22, w: 0.2, h: 0, line: { color: c, width: 3, endArrowType: 'triangle' }, objectName: 'seq:' + n });
      n++;
    });
  });
}, { page: '١٧٧', notes: 'مراحل تكوّن الوقود الأحفوري (ص ١٧٧). الزمن: ٣ دقائق. استراتيجية التسلسل.\nاضغطي لإظهار المراحل مرحلة بعد مرحلة: أولًا الفحم، ثم النفط والغاز.\nاسألي قبل كل مرحلة: ماذا تتوقّعن أن يحدث بعد ذلك؟' });

/* 15 uses p177 */
add('uses', (s, ctx) => {
  frame(s, ctx, 'كيف يُستعمل الوقود الأحفوري؟', K.dark);
  strat(s, 'التفكير البصري (خريطة العنكبوت)');
  clip(s, 'p177_text.jpg', '١٧٧', 0.35, 1.25, 4.1, 5.55, { frame: K.dark });
  box(s, 'يُعدّ الوقود الأحفوري مورد الطاقة الرئيس في الحياة المعاصرة.', 4.7, 1.7, 8.28, 0.7, { fill: K.goldSoft, line: K.gold, size: 18, bold: true, align: 'center' });
  s.addText('استعمالات الوقود الأحفوري', T({ shape: 'ellipse', x: 7.3, y: 3.2, w: 3.1, h: 1.3, fill: { color: K.dark }, line: { color: K.dark, width: 1 }, color: K.paper, fontSize: 17, bold: true, align: 'center', valign: 'middle' }));
  const U = [['التدفئة', 4.75, 2.6], ['النقل', 10.75, 2.6], ['الاحتياجات المنزلية', 4.75, 3.6], ['المصانع', 10.75, 3.6], ['توليد الطاقة الكهربائية', 4.75, 4.6]];
  U.forEach(([t, x, y], i) => box(s, t, x, y, 2.2, 0.75, { fill: K.paper, line: K.dark, size: 15, bold: true, align: 'center', name: 'seq:' + (i + 1) }));
  reveal(s, 'لماذا يُعدّ المورد الرئيس؟', 'لأن معظم الطاقة التي نحتاج إليها نحصل عليها من حرق الوقود الأحفوري (ص ١٧٧).', 'us', 4.7, 5.6, 8.28, 0.95, { bw: 2.6, tag: K.dark, size: 15, bold: true });
}, { page: '١٧٧', notes: 'استعمالات الوقود الأحفوري (ص ١٧٧). الزمن: دقيقتان.\nاضغطي لإظهار الاستعمالات واحدًا بعد الآخر، واطلبي من الطالبات مثالًا من حياتهن لكل استعمال.' });

/* 16 nonrenewable p177 */
add('nonren', (s, ctx) => {
  frame(s, ctx, 'موارد الطاقة غير المتجددة', K.red);
  strat(s, 'السبب والنتيجة');
  box(s, [{ text: 'تشمل موارد الطاقة غير المتجددة ', options: {} }, { text: 'الوقود الأحفوري بجميع أشكاله', options: { bold: true, color: K.red } }, { text: ': الفحم الحجري، والنفط، والغاز الطبيعي.' }], 0.35, 1.7, 12.63, 0.75, { fill: K.redSoft, line: K.red, size: 18 });
  box(s, 'الأسباب', 9.6, 2.7, 3.38, 0.5, { fill: K.red, color: K.paper, size: 17, bold: true, align: 'center' });
  ['الاستهلاك السريع للوقود الأحفوري.', 'محدوديّته.', 'يحتاج إلى ملايين السنين لكي يُعاد إنتاجه.'].forEach((t, i) => box(s, t, 9.6, 3.3 + i * 0.95, 3.38, 0.82, { fill: K.paper, line: K.red, size: 15, bold: true, name: 'seq:' + (i + 1) }));
  s.addShape('line', { x: 8.3, y: 4.45, w: 1.15, h: 0, line: { color: K.red, width: 4, endArrowType: 'triangle' }, objectName: 'seq:4' });
  box(s, 'النتيجة', 5.0, 2.7, 3.2, 0.5, { fill: K.orange, color: K.paper, size: 17, bold: true, align: 'center' });
  box(s, 'سوف ينفد في يوم من الأيام.', 5.0, 3.9, 3.2, 1.1, { fill: K.orangeSoft, line: K.orange, size: 18, bold: true, align: 'center', name: 'seq:4' });
  s.addShape('line', { x: 3.75, y: 4.45, w: 1.1, h: 0, line: { color: K.green, width: 4, endArrowType: 'triangle' }, objectName: 'seq:5' });
  box(s, 'لذا', 0.35, 2.7, 3.25, 0.5, { fill: K.green, color: K.paper, size: 17, bold: true, align: 'center' });
  box(s, 'تجب حمايته وإدارته بكل حكمة؛ لكي تمتدّ فائدته إلى الأجيال القادمة.', 0.35, 3.6, 3.25, 1.7, { fill: K.greenSoft, line: K.green, size: 16, bold: true, align: 'center', name: 'seq:5' });
  reveal(s, 'لماذا تُسمّى غير متجددة؟', 'لأن معدل استهلاكها أكبر من معدل تكوّنها، وتحتاج إلى ملايين السنين لإعادة إنتاجها؛ مما يجعلها قابلة للنفاد (ص ١٧٣).', 'nr', 0.35, 5.95, 12.63, 0.82, { bw: 2.7, tag: K.red, size: 14.5, bold: true });
}, { page: '١٧٧', notes: 'موارد الطاقة غير المتجددة (ص ١٧٧). الزمن: ٣ دقائق. استراتيجية السبب والنتيجة.\nاضغطي لإظهار الأسباب الثلاثة، ثم النتيجة، ثم ما يجب علينا فعله.' });

/* 17 reduce waste p177 */
add('waste', (s, ctx) => {
  frame(s, ctx, 'الاستفادة من الوقود الأحفوري والحدّ من هدر الطاقة', K.green, { titleSize: 24 });
  strat(s, 'التعلم التعاوني (الرؤوس المرقّمة)');
  box(s, 'من طرائق الاستفادة من الوقود الأحفوري بالشكل الأمثل والحدّ من هدر الطاقة:', 0.35, 1.7, 12.63, 0.65, { fill: K.greenSoft, line: K.green, size: 18, bold: true });
  const WY = [['الأبنية', 'تحسين مواصفات الأبنية.'], ['التنقّل', 'استعمال وسائل النقل العام.'], ['محطات الكهرباء', 'الاستفادة من المفقود الحراري في محطات توليد الكهرباء في تزويد المجتمعات المحلية بالماء الساخن.']];
  WY.forEach(([t, a], i) => {
    const x = W - 0.35 - (i + 1) * 4.05 - i * 0.24;
    s.addText(AR(i + 1), T({ shape: 'ellipse', x: x + 1.65, y: 2.55, w: 0.75, h: 0.75, fill: { color: K.green }, line: { color: K.green, width: 1 }, color: K.paper, fontSize: 22, bold: true, align: 'center', valign: 'middle', margin: 0 }));
    box(s, t, x, 3.4, 4.05, 0.6, { fill: K.paper, line: K.green, size: 18, bold: true, align: 'center' });
    tbtn(s, 'كيف نحدّ من الهدر هنا؟', x, 4.1, 4.05, 1.6, 'wy' + i, { size: 16, line: K.green, color: K.green });
    rbox(s, a, x, 4.1, 4.05, 1.6, 'wy' + i, { size: i === 2 ? 15 : 17, bold: true, align: 'center' });
  });
  box(s, 'كل مجموعة تقترح أولًا، ثم نتحقّق من إجابة الكتاب.', 0.35, 5.95, 12.63, 0.6, { fill: K.goldSoft, line: K.gold, size: 15, bold: true, align: 'center' });
}, { page: '١٧٧', notes: 'طرائق الحد من هدر الطاقة (ص ١٧٧). الزمن: ٣ دقائق. استراتيجية الرؤوس المرقّمة.\nتعطى كل مجموعة مجالًا (الأبنية، التنقّل، محطات الكهرباء) لتقترح طريقة، ثم تُظهر المعلمة طريقة الكتاب.' });

/* 18 test yourself p177 */
add('t177', (s, ctx) => {
  frame(s, ctx, 'أختبر نفسي', K.red);
  strat(s, 'فكّر – زاوج – شارك');
  clip(s, 'p177_diag.jpg', '١٧٧', 0.35, 1.25, 3.6, 5.55, { frame: K.red });
  box(s, [{ text: 'حقيقة أم رأي؟ ', options: { bold: true, color: K.red } }, { text: 'ينشأ الوقود الأحفوري عن تحلّل النبات والحيوان. هل هذه العبارة حقيقة أم رأي؟' }], 4.2, 1.7, 8.78, 1.0, { fill: K.paper, line: K.redSoft, size: 18 });
  reveal(s, 'الإجابة', 'حقيقة؛ لأنه يمكن إثباتها.', 'u1', 4.2, 2.8, 8.78, 0.9, { bw: 1.4, size: 17, bold: true });
  box(s, [{ text: 'التفكير الناقد: ', options: { bold: true, color: K.red } }, { text: 'أوضّح كيف أستهلك الوقود الأحفوري عندما أشاهد التلفاز؟' }], 4.2, 4.0, 8.78, 0.85, { fill: K.paper, line: K.redSoft, size: 18 });
  reveal(s, 'الإجابة', 'يستعمل التلفاز الكهرباء التي يمكن إنتاجها في محطات توليد كهرباء تحرق الوقود الأحفوري.', 'u2', 4.2, 4.95, 8.78, 1.1, { bw: 1.4, size: 17, bold: true });
}, { page: '١٧٧', notes: 'أختبر نفسي (ص ١٧٧). الزمن: دقيقتان.' });

/* 19 renewable p178 */
add('ren', (s, ctx) => {
  frame(s, ctx, 'موارد الطاقة المتجددة', K.green);
  strat(s, 'التعلم التعاوني (الخبراء)');
  box(s, 'هناك طرائق أخرى لإنتاج الطاقة من موارد طاقة دائمة وغير محدودة تُسمّى موارد الطاقة المتجددة. ومن مزاياها أنها توفّر طاقة نظيفة، ولا تلوّث الهواء الذي نتنفّسه.', 0.35, 1.65, 12.63, 1.05, { fill: K.greenSoft, line: K.green, size: 16, bold: true });
  const R = [['solar.jpg', 'الطاقة الشمسية', 'تُستعمل في أنحاء متعددة من العالم بسبب وفرتها، وتمتاز باستمرارها ما بقيت الشمس مشتعلة، وتُستعمل لإنتاج الكهرباء مباشرة أو لتسخين المياه.', K.gold],
    ['dam.jpg', 'طاقة المياه', 'للمياه الجارية في الأنهار والجداول والمندفعة من السدود وأمواج البحر طاقة كبيرة جدًا؛ تُستغلّ حركتها في تحريك المولّدات الكهربائية ليلًا ونهارًا.', K.blue],
    ['wind.jpg', 'طاقة الرياح', 'تُثبّت أعمدة طويلة عليها مراوح تنقل حركتها إلى مولّد كهربائي، ثم تُنقل الكهرباء عبر الأسلاك إلى المنازل والمنشآت.', K.teal]];
  R.forEach(([img, t, d, c], i) => {
    const x = W - 0.35 - (i + 1) * 4.05 - i * 0.24;
    s.addShape('roundRect', { rectRadius: 0.1, x, y: 2.85, w: 4.05, h: 3.95, fill: { color: K.paper }, line: { color: c, width: 2 } });
    box(s, t, x, 2.85, 4.05, 0.55, { fill: c, color: K.paper, size: 18, bold: true, align: 'center', r: 0.1 });
    s.addImage(Object.assign({ path: IMG(img), altText: t, objectName: 'img' }, fit(img, x + 0.1, 3.48, 3.85, 1.3)));
    tbtn(s, 'أنا الخبيرة… أشرح لزميلاتي', x + 0.1, 4.88, 3.85, 1.8, 'r' + i, { line: c, color: c, size: 15 });
    rbox(s, d, x + 0.1, 4.88, 3.85, 1.8, 'r' + i, { line: c, fill: K.paper, size: 13.5, bold: true });
  });
}, { page: '١٧٨', notes: 'موارد الطاقة المتجددة (ص ١٧٨). الزمن: ٥ دقائق. استراتيجية الخبراء.\nتقرأ كل مجموعة فقرة من الكتاب (الشمسية، المياه، الرياح)، ثم تشرحها خبيرة المجموعة، وتُظهر المعلمة الخلاصة.' });

/* 20 read the picture p178 */
add('picture', (s, ctx) => {
  frame(s, ctx, 'أقرأ الصورة', K.blue);
  strat(s, 'قراءة الصور');
  clip(s, 'p178_strip.jpg', '١٧٨', 0.35, 1.25, 7.6, 4.3, { frame: K.blue });
  box(s, 'أيّ طرائق توليد الطاقة المبيّنة في الصور يستخدم طاقة المياه؟', 8.2, 1.7, 4.78, 1.3, { fill: K.blueSoft, line: K.blue, size: 19, bold: true });
  box(s, [{ text: 'إرشاد: ', options: { bold: true, color: K.blue } }, { text: 'أنظر إلى المياه المندفعة.' }], 8.2, 3.15, 4.78, 0.6, { fill: K.paper, line: K.blueSoft, size: 16 });
  reveal(s, 'الإجابة', 'السد؛ فطاقة المياه المندفعة من السد تتحوّل إلى طاقة كهربائية.', 'pc', 8.2, 3.95, 4.78, 1.4, { bw: 1.3, size: 16, bold: true });
  box(s, 'ثلاث صور لموارد الطاقة المتجددة: طاقة الشمس، وطاقة المياه المندفعة من السد، وطاقة الرياح التي تحوّلها المراوح إلى طاقة كهربائية.', 0.35, 5.75, 12.63, 0.85, { fill: K.paper, line: K.blueSoft, size: 15 });
}, { page: '١٧٨', notes: 'أقرأ الصورة (ص ١٧٨). الزمن: دقيقة.' });

/* 21 test yourself p178 */
add('t178', (s, ctx) => {
  frame(s, ctx, 'أختبر نفسي', K.red);
  strat(s, 'فكّر – زاوج – شارك');
  clip(s, 'p178_text.jpg', '١٧٨', 0.35, 1.25, 3.6, 5.55, { frame: K.red });
  box(s, [{ text: 'حقيقة أم رأي؟ ', options: { bold: true, color: K.red } }, { text: 'سوف تدوم الطاقة الشمسية فترة طويلة. هل هذه العبارة حقيقة أم رأي؟' }], 4.2, 1.7, 8.78, 1.0, { fill: K.paper, line: K.redSoft, size: 18 });
  reveal(s, 'الإجابة', 'حقيقة؛ لأنه يمكن إثباتها؛ فالطاقة الشمسية تمتاز باستمرارها ما بقيت الشمس مشتعلة.', 'x1', 4.2, 2.8, 8.78, 1.0, { bw: 1.4, size: 16, bold: true });
  box(s, [{ text: 'التفكير الناقد: ', options: { bold: true, color: K.red } }, { text: 'إذا نفد الوقود الأحفوري فكيف يؤثّر ذلك في حياتنا؟' }], 4.2, 4.05, 8.78, 0.85, { fill: K.paper, line: K.redSoft, size: 18 });
  reveal(s, 'الإجابة', 'ستتوقف معظم أنشطة الحياة مثل توليد الطاقة الكهربائية وتسيير السيارات والتدفئة، إذا لم نستخدم مصادر الطاقة البديلة مثل الرياح والطاقة الشمسية.', 'x2', 4.2, 5.0, 8.78, 1.3, { bw: 1.4, size: 16, bold: true });
}, { page: '١٧٨', notes: 'أختبر نفسي (ص ١٧٨). الزمن: دقيقتان.' });

/* 22 compare */
add('compare', (s, ctx) => {
  frame(s, ctx, 'أقارن: موارد الطاقة المتجددة وغير المتجددة', K.teal, { titleSize: 25 });
  strat(s, 'المقارنة (جدول المقارنة)');
  const cx = [9.95, 5.15, 0.35], cw = [3.03, 4.6, 4.6];
  box(s, 'وجه المقارنة', cx[0], 1.7, cw[0], 0.6, { fill: K.dark, color: K.paper, size: 17, bold: true, align: 'center' });
  box(s, 'غير المتجددة', cx[1], 1.7, cw[1], 0.6, { fill: K.red, color: K.paper, size: 17, bold: true, align: 'center' });
  box(s, 'المتجددة', cx[2], 1.7, cw[2], 0.6, { fill: K.green, color: K.paper, size: 17, bold: true, align: 'center' });
  const ROWS = [['أمثلة', 'الوقود الأحفوري: الفحم الحجري، والنفط، والغاز الطبيعي.', 'الطاقة الشمسية، وطاقة المياه الجارية، وطاقة الرياح.'],
    ['هل تنفد؟', 'نعم، قابلة للنفاد؛ لأن استهلاكها أسرع من تكوّنها.', 'لا؛ دائمة وغير محدودة، وتتجدد باستمرار.'],
    ['مدة تكوّنها', 'تحتاج إلى ملايين السنين لإعادة إنتاجها.', 'تتجدد باستمرار.'],
    ['من مزاياها أو مشكلاتها', 'مورد الطاقة الرئيس اليوم، لكنها ستنفد يومًا ما.', 'توفّر طاقة نظيفة، ولا تلوّث الهواء.']];
  ROWS.forEach(([h, a, b], r) => {
    const y = 2.42 + r * 1.07;
    box(s, h, cx[0], y, cw[0], 0.95, { fill: K.tealSoft, line: K.teal, size: 16, bold: true, align: 'center' });
    [a, b].forEach((t, c) => {
      tbtn(s, '؟', cx[c + 1], y, cw[c + 1], 0.95, 'cm' + r + c, { size: 22, line: c ? K.green : K.red, color: c ? K.green : K.red });
      rbox(s, t, cx[c + 1], y, cw[c + 1], 0.95, 'cm' + r + c, { size: 14, bold: true, fill: c ? K.greenSoft : K.redSoft, line: c ? K.green : K.red });
    });
  });
}, { notes: 'أقارن بين موارد الطاقة المتجددة وغير المتجددة. الزمن: ٤ دقائق. استراتيجية جدول المقارنة.\nتكمل الطالبات كل خانة شفهيًا، ثم تضغط المعلمة «؟» لإظهار الإجابة. المعلومات من الكتاب ص ١٧٣ و١٧٧–١٧٨.' });

/* 23 apply */
add('apply', (s, ctx) => {
  frame(s, ctx, 'أطبّق وأحلّ: مشكلات من حياتنا', K.orange);
  strat(s, 'حل المشكلات');
  const P = [['منطقة تهبّ فيها الرياح باستمرار، وتحتاج إلى الكهرباء. ما مورد الطاقة المناسب لها؟', 'طاقة الرياح؛ فجدواها أكبر ما يمكن في المناطق التي تهبّ فيها الرياح باستمرار (ص ١٧٨).'],
    ['مدينة مشمسة معظم أيام السنة، وتريد تسخين المياه في المنازل دون تلويث الهواء.', 'الطاقة الشمسية؛ تُستعمل لإنتاج الكهرباء مباشرة أو لتسخين المياه، ولا تلوّث الهواء (ص ١٧٨).'],
    ['أسرة يستعمل كل فرد منها سيارة خاصة للذهاب إلى العمل والمدرسة. كيف تحدّ من هدر الطاقة؟', 'استعمال وسائل النقل العام (ص ١٧٧).'],
    ['محطة توليد كهرباء تفقد كمية كبيرة من الحرارة. كيف نستفيد منها؟', 'نستفيد من المفقود الحراري في تزويد المجتمعات المحلية بالماء الساخن (ص ١٧٧).']];
  P.forEach(([q, a], i) => {
    const y = 1.68 + i * 1.28;
    s.addText(AR(i + 1), T({ shape: 'ellipse', x: 12.4, y: y + 0.3, w: 0.55, h: 0.55, fill: { color: K.orange }, line: { color: K.orange, width: 1 }, color: K.paper, fontSize: 18, bold: true, align: 'center', valign: 'middle', margin: 0 }));
    box(s, q, 6.6, y, 5.7, 1.15, { fill: K.paper, line: K.orangeSoft, size: 15, bold: true });
    tbtn(s, 'اقترحي الحل ثم اضغطي', 0.35, y, 6.1, 1.15, 'ap' + i, { line: K.orange, color: K.orange, size: 15 });
    rbox(s, a, 0.35, y, 6.1, 1.15, 'ap' + i, { size: 15, bold: true });
  });
}, { notes: 'أطبّق وأحلّ. الزمن: ٤ دقائق. استراتيجية حل المشكلات.\nتناقش كل مجموعة مشكلة وتقترح الحل، ثم تُظهر المعلمة الحل المستند إلى الكتاب.' });

/* 24 classify game */
add('sort', (s, ctx) => {
  frame(s, ctx, 'تحدّي مدينة الطاقة: متجدد أم غير متجدد؟', K.purple, { titleSize: 25 });
  strat(s, 'التصنيف (التعلم باللعب)');
  const I = [['الفحم الحجري', 0], ['الطاقة الشمسية', 1], ['النفط', 0], ['طاقة الرياح', 1], ['الغاز الطبيعي', 0], ['المياه الجارية في الأنهار', 1], ['أمواج البحر', 1], ['المياه المندفعة من السدود', 1]];
  I.forEach(([t, r], i) => {
    const c = i % 4, row = Math.floor(i / 4);
    const x = W - 0.35 - (c + 1) * 3.0 - c * 0.21, y = 1.75 + row * 2.4;
    box(s, t, x, y, 3.0, 0.9, { fill: K.purpleSoft, line: K.purple, size: 18, bold: true, align: 'center' });
    tbtn(s, 'صنّفي', x, y + 1.0, 3.0, 1.0, 'cl' + i, { size: 18 });
    rbox(s, r ? 'مورد متجدد' : 'مورد غير متجدد', x, y + 1.0, 3.0, 1.0, 'cl' + i, { size: 18, bold: true, align: 'center', fill: r ? K.greenSoft : K.redSoft, line: r ? K.green : K.red, color: r ? K.green : K.red });
  });
  box(s, 'تقول كل طالبة إجابتها وتعلّل، ثم تضغط على «صنّفي» للتحقّق.', 0.35, 6.4, 12.63, 0.45, { fill: K.goldSoft, line: K.gold, size: 14, bold: true, align: 'center' });
}, { notes: 'تحدّي التصنيف. الزمن: ٣ دقائق. استراتيجية التعلم باللعب.\nتختار الطالبة بطاقة، وتقول: متجدد أم غير متجدد؟ ولماذا؟ ثم تضغط «صنّفي».\nالأمثلة من الكتاب ص ١٧٧–١٧٨.' });

/* 25 conclude */
add('conclude', (s, ctx) => {
  frame(s, ctx, 'أستنتج: أهمية ترشيد الطاقة', K.gold);
  strat(s, 'الاستنتاج (سؤال الرحلة)');
  box(s, 'نعود إلى سؤال الرحلة: هل يمكن أن تستمر مدينتنا في الحصول على الطاقة إذا نفد الوقود الأحفوري؟', 0.35, 1.7, 12.63, 0.9, { fill: K.goldSoft, line: K.gold, size: 19, bold: true });
  reveal(s, 'أستنتج', 'نعم، إذا استخدمنا موارد الطاقة المتجددة مثل الشمس والمياه والرياح؛ فهي دائمة وغير محدودة، وتوفّر طاقة نظيفة.', 'c1', 0.35, 2.8, 12.63, 1.0, { bw: 1.7, size: 17, bold: true });
  box(s, 'لماذا يجب أن نرشّد استهلاك الوقود الأحفوري؟', 0.35, 4.0, 12.63, 0.7, { fill: K.paper, line: K.gold, size: 19, bold: true });
  reveal(s, 'أستنتج', 'لأنه محدود ويُستهلك بسرعة، ويحتاج إلى ملايين السنين لإعادة إنتاجه؛ فإذا رشّدناه امتدّت فائدته إلى الأجيال القادمة (ص ١٧٧).', 'c2', 0.35, 4.85, 12.63, 1.0, { bw: 1.7, size: 16, bold: true });
  box(s, 'أكمل: أنا أحافظ على موارد الطاقة عندما …', 0.35, 6.05, 12.63, 0.62, { fill: K.purpleSoft, line: K.purple, size: 17, bold: true });
}, { notes: 'أستنتج: أهمية ترشيد الطاقة. الزمن: ٣ دقائق.\nنعود إلى سؤال الرحلة الذي طُرح في التمهيد. تكمل الطالبات العبارة الأخيرة شفهيًا.' });

/* 26-27 summative quiz */
const QZ = [
  ['أيّ مما يأتي من موارد الطاقة المتجددة؟', ['النفط', 'الرياح', 'الفحم الحجري'], 1],
  ['يتحوّل الخُثّ إلى فحم حجري بازدياد:', ['الضغط والحرارة', 'الرياح والأمطار', 'ضوء الشمس'], 0],
  ['تتحوّل بقايا المخلوقات البحرية المدفونة إلى نفط وغاز طبيعي نتيجة:', ['طاقة الرياح', 'الضغط والحرارة وتأثير البكتيريا', 'حركة أمواج البحر'], 1],
  ['من مزايا موارد الطاقة المتجددة أنها:', ['تحتاج إلى ملايين السنين لتتكوّن', 'قابلة للنفاد', 'توفّر طاقة نظيفة ولا تلوّث الهواء'], 2],
  ['من طرائق الحدّ من هدر الطاقة:', ['استعمال وسائل النقل العام', 'زيادة حرق الوقود الأحفوري', 'استعمال سيارة خاصة لكل فرد'], 0],
  ['«الطاقة الشمسية أجمل أنواع الطاقة» هذه العبارة:', ['حقيقة', 'رأي'], 1]
];
[0, 1].forEach(p => add(p ? 'quiz2' : 'quiz1', (s, ctx) => {
  frame(s, ctx, 'التقويم الختامي (' + AR(p + 1) + ' من ٢)', K.red);
  strat(s, 'الاختيار من متعدد (تغذية راجعة فورية)');
  QZ.slice(p * 3, p * 3 + 3).forEach(([q, ops, ok], j) => {
    const i = p * 3 + j, y = 1.68 + j * 1.72;
    box(s, AR(i + 1) + '. ' + q, 0.35, y, 12.63, 0.62, { fill: K.redSoft, line: K.red, size: 18, bold: true });
    const ow = (12.63 - (ops.length - 1) * 0.2) / ops.length;
    ops.forEach((o, k) => {
      const x = W - 0.35 - (k + 1) * ow - k * 0.2, key = 'q' + i + 'o' + k;
      tbtn(s, o, x, y + 0.72, ow, 0.78, key, { size: 16, dash: 'solid', line: K.gray, color: K.ink });
      rbox(s, k === ok ? o + '  ← إجابة صحيحة، أحسنتِ!' : o + '  ← حاولي مرة أخرى', x, y + 0.72, ow, 0.78, key, { size: 15, bold: true, align: 'center', fill: k === ok ? K.greenSoft : K.redSoft, line: k === ok ? K.green : K.red, color: k === ok ? '1D6B3D' : '9B2F43' });
    });
  });
}, { notes: 'التقويم الختامي. الزمن: ' + (p ? '٣' : '٣') + ' دقائق. تختار الطالبة إجابة وتضغط عليها: يظهر اللون الأخضر للإجابة الصحيحة، والأحمر للخطأ مع «حاولي مرة أخرى».' }));

/* 28 concept map */
add('map', (s, ctx) => {
  frame(s, ctx, 'ماذا تعلّمت؟ خريطة المفاهيم', K.teal);
  strat(s, 'خريطة المفاهيم الناقصة');
  s.addText('مصادر الطاقة', T({ shape: 'roundRect', rectRadius: 0.3, x: W / 2 - 1.8, y: 1.62, w: 3.6, h: 0.62, fill: { color: K.ink }, line: { color: K.ink, width: 1 }, color: K.paper, fontSize: 21, bold: true, align: 'center', valign: 'middle' }));
  const B = [['موارد طاقة غير متجددة', K.red, 'تحتاج إلى ملايين السنين لإعادة إنتاجها، وقابلة للنفاد', ['الفحم الحجري', 'النفط', 'الغاز الطبيعي'], 'مثل: الوقود الأحفوري'],
    ['موارد طاقة متجددة', K.green, 'دائمة وغير محدودة، وتوفّر طاقة نظيفة لا تلوّث الهواء', ['الطاقة الشمسية', 'طاقة المياه', 'طاقة الرياح'], 'مثل:']];
  B.forEach(([h, c, d, ex, lab], i) => {
    const x = i ? 0.35 : 6.92, w = 6.06, cx = x + w / 2;
    s.addShape('line', { x: Math.min(cx, W / 2), y: 2.24, w: Math.abs(cx - W / 2), h: 0.36, flipH: cx < W / 2, line: { color: K.ink, width: 2, endArrowType: 'triangle' } });
    s.addText(h, T({ shape: 'roundRect', rectRadius: 0.15, x, y: 2.6, w, h: 0.6, fill: { color: c }, line: { color: c, width: 1 }, color: K.paper, fontSize: 19, bold: true, align: 'center', valign: 'middle' }));
    tbtn(s, 'ما صفاتها؟', x, 3.3, w, 0.8, 'md' + i, { line: c, color: c, size: 17 });
    rbox(s, d, x, 3.3, w, 0.8, 'md' + i, { line: c, fill: K.paper, size: 15, bold: true, align: 'center' });
    s.addText(lab, T({ x, y: 4.2, w, h: 0.42, fontSize: 15, bold: true, color: c, align: 'center' }));
    ex.forEach((e, k) => {
      const bw = (w - 0.3) / 3, bx = x + w - (k + 1) * bw - k * 0.15;
      tbtn(s, '؟', bx, 4.7, bw, 0.75, 'me' + i + k, { line: c, color: c, size: 22 });
      rbox(s, e, bx, 4.7, bw, 0.75, 'me' + i + k, { line: c, fill: i ? K.greenSoft : K.redSoft, size: 16, bold: true, align: 'center' });
    });
  });
  s.addText('الحدّ من هدر الطاقة', T({ shape: 'roundRect', rectRadius: 0.15, x: 9.4, y: 5.65, w: 3.58, h: 0.95, fill: { color: K.gold }, line: { color: K.gold, width: 1 }, color: K.paper, fontSize: 18, bold: true, align: 'center', valign: 'middle' }));
  tbtn(s, '؟ ثلاث طرائق', 0.35, 5.65, 8.9, 0.95, 'mw', { line: K.gold, color: '7A5600', size: 17 });
  rbox(s, 'تحسين مواصفات الأبنية • استعمال وسائل النقل العام • الاستفادة من المفقود الحراري في محطات الكهرباء لتسخين الماء', 0.35, 5.65, 8.9, 0.95, 'mw', { line: K.gold, fill: K.goldSoft, size: 14.5, bold: true, align: 'center' });
}, { notes: 'خريطة المفاهيم «ماذا تعلّمت؟». الزمن: ٣ دقائق. استراتيجية الخريطة الناقصة.\nتكمل الطالبات كل فراغ شفهيًا، ثم تضغط المعلمة «؟» لإظهار الإجابة. كل المعلومات من الكتاب ص ١٧٣–١٧٨.' });

/* 29 exit ticket */
add('exit', (s, ctx) => {
  frame(s, ctx, 'تذكرة الخروج', K.purple);
  strat(s, 'تذكرة الخروج');
  s.addShape('roundRect', { rectRadius: 0.2, x: 0.35, y: 1.7, w: 12.63, h: 4.95, fill: { color: K.paper }, line: { color: K.purple, width: 3, dashType: 'dash' } });
  const E = [['أكتب فكرة واحدة أطبّقها لترشيد الطاقة.', 'مثل: أستعمل وسائل النقل العام (ص ١٧٧).'], ['أذكر موردًا متجددًا للطاقة، وموردًا غير متجدد.', 'متجدد: طاقة الرياح. غير متجدد: النفط.'], ['«الوقود الأحفوري سينفد يومًا ما»: حقيقة أم رأي؟', 'حقيقة؛ لأنه يمكن إثباتها (ص ١٧٧).']];
  E.forEach(([q, a], i) => {
    const y = 1.95 + i * 1.5;
    s.addText(AR(i + 1), T({ shape: 'ellipse', x: 12.1, y: y + 0.2, w: 0.65, h: 0.65, fill: { color: K.purple }, line: { color: K.purple, width: 1 }, color: K.paper, fontSize: 20, bold: true, align: 'center', valign: 'middle', margin: 0 }));
    box(s, q, 6.5, y, 5.45, 1.1, { fill: K.purpleSoft, line: K.purpleSoft, size: 17, bold: true });
    tbtn(s, 'إجابة نموذجية', 0.6, y, 5.7, 1.1, 'ex' + i, { size: 15 });
    rbox(s, a, 0.6, y, 5.7, 1.1, 'ex' + i, { size: 16, bold: true });
  });
}, { notes: 'تذكرة الخروج. الزمن: ٣ دقائق. تكتب كل طالبة إجاباتها في ورقة صغيرة وتسلّمها عند الخروج، ثم تُعرض الإجابات النموذجية.' });

/* 30 homework + close */
add('home', (s, ctx) => {
  frame(s, ctx, 'الواجب المنزلي', K.teal);
  box(s, 'حلّ الواجب في منصة مدرستي.', 0.35, 1.7, 12.63, 0.9, { fill: K.tealSoft, line: K.teal, size: 22, bold: true, align: 'center' });
  box(s, [{ text: 'مهمة منزلية: ', options: { bold: true, color: K.teal } }, { text: 'أبحث مع أسرتي عن طريقة نستعمل بها الوقود الأحفوري في المنزل، وأقترح طريقة من الكتاب للحدّ من هدر الطاقة.' }], 0.35, 2.85, 12.63, 1.1, { fill: K.paper, line: K.teal, size: 18 });
  s.addImage(Object.assign({ path: IMG('researcher.png'), altText: 'الباحثة', objectName: 'img' }, fit('researcher.png', 0.5, 4.05, 2.4, 2.75)));
  s.addText('شكرًا لكنّ يا مستكشفات مدينة الطاقة', T({ x: 3.1, y: 4.1, w: 9.88, h: 0.8, fontSize: 30, bold: true, color: K.purple, align: 'center', valign: 'middle' }));
  s.addText([{ text: 'إعداد المعلمة', options: { fontSize: 18, color: K.paper, breakLine: true } }, { text: 'أ/ شامه البقمي', options: { fontSize: 34, color: 'FFE08A' } }], T({ shape: 'roundRect', rectRadius: 0.25, x: 4.6, y: 5.0, w: 6.9, h: 1.55, fill: { color: K.purple }, line: { color: K.gold, width: 3 }, bold: true, align: 'center', valign: 'middle' }));
}, { notes: 'الواجب المنزلي في منصة مدرستي، والختام.' });

/* ======================= build ======================= */
SL.forEach((d, i) => { IDX[d.id] = i + 1; });
SL.forEach((d, i) => {
  const s = pres.addSlide({ masterName: 'MAIN' });
  const ctx = { n: i + 1, page: d.opt.page };
  d.fn(s, ctx);
  if (d.opt.notes) notes(s, d.opt.notes);
});
pres.writeFile({ fileName: __dirname + '/raw.pptx' }).then(() => console.log('slides', SL.length));
