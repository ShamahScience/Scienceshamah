"""«بريد السعادة – من القلب إلى القلب»: five thank-you certificates for the mothers of grade 2 girls, A4 landscape.
Visual identity from the teacher's picture: pastel pink and lilac, airmail stripes, bows, flowers, the girl and the pink mailbox.
The certificate text is the teacher's, with only spelling fixed (الغاليه→الغالية، خلفِ→خلفَ، يِنضب→يَنضب، الإبتدائي→الابتدائي)."""
import sys, base64, random
ART = sys.argv[1]; OUT = sys.argv[2]
B64 = lambda n: 'data:image/png;base64,' + base64.b64encode(open(f'{ART}/{n}.png', 'rb').read()).decode()
GIRL, MAILBOX, BOW, STAMP = B64('girl'), B64('mailbox'), B64('bow'), B64('stamp')

TITLE = 'بريد السعادة'
SUB = 'من القلب إلى القلب'
TO = 'إلى أم عالمتي الغالية ..'
P1 = 'خلفَ كل صغيرة تتألق، أم عظيمة تبذل وتساند بكل حب.'
P2 = 'شكراً لكِ على تعاونكِ وحرصكِ ومساندتكِ لنا خلال رحلة التعلم عن بُعد، فقد كنتِ شريكة في النجاح، وأثراً جميلاً في رحلة ابنتكِ التعليمية.'
P3 = 'دمتِ عطاءً لا يَنضب، وقلباً يصنع التميز.'
FOOT = 'معلمة العلوم | أ/ شامه البقمي'
TAG = 'الصف الثاني الابتدائي'

R = random.Random(11)
HEART = 'M50 88C20 66 6 50 10 32c4-16 26-22 40-6c14-16 36-10 40 6c4 18-10 34-40 56z'


def defs():
    return '''<svg width="0" height="0" style="position:absolute"><defs>
 <radialGradient id="gPink" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#FFE3EE"/><stop offset=".55" stop-color="#F49AC1"/><stop offset="1" stop-color="#C9568A"/></radialGradient>
 <radialGradient id="gLil" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#F1E6FF"/><stop offset=".55" stop-color="#C4A6EC"/><stop offset="1" stop-color="#8C66C4"/></radialGradient>
 <radialGradient id="gCream" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#FFFDF7"/><stop offset=".6" stop-color="#FBE7D6"/><stop offset="1" stop-color="#E9BFA4"/></radialGradient>
 <linearGradient id="gGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1B8"/><stop offset=".35" stop-color="#E7B53C"/><stop offset=".6" stop-color="#FFE38A"/><stop offset="1" stop-color="#B07A12"/></linearGradient>
 <linearGradient id="gLeaf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B9E4A6"/><stop offset="1" stop-color="#5E9E52"/></linearGradient>
 <linearGradient id="gEnv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF7F2"/><stop offset="1" stop-color="#F6D9DF"/></linearGradient>
 <linearGradient id="gWrap" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F7C9DC"/><stop offset=".5" stop-color="#FDE8F0"/><stop offset="1" stop-color="#E9A3C2"/></linearGradient>
 <filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#9C5C7E" flood-opacity=".28"/></filter>
</defs></svg>'''


def heart(x, y, s, fill='url(#gPink)', rot=0, op=1):
    return f'<path d="{HEART}" transform="translate({x} {y}) rotate({rot}) scale({s})" fill="{fill}" opacity="{op}" filter="url(#sh)"/>'


def rose(x, y, r, grad):
    g = f'<g filter="url(#sh)"><circle cx="{x}" cy="{y}" r="{r}" fill="url(#{grad})"/>'
    for k, (rr, a) in enumerate([(.78, 0), (.56, 60), (.36, 130)]):
        g += f'<path d="M{x - r * rr} {y}a{r * rr} {r * rr} 0 1 1 {r * rr * 1.6} {r * rr * .5}" fill="none" stroke="#ffffff" stroke-opacity=".55" stroke-width="{max(1.2, r * .08)}" transform="rotate({a} {x} {y})"/>'
    return g + '</g>'


def leaf(x, y, s, rot):
    return f'<path d="M0 0q30-26 64-6q-30 26-64 6z" transform="translate({x} {y}) rotate({rot}) scale({s})" fill="url(#gLeaf)" filter="url(#sh)"/>'


def bokeh():
    out = ''
    for _ in range(26):
        c = R.choice(['#F9C7DC', '#E3D1FA', '#FFF0C7', '#FFFFFF'])
        out += f'<span class="bk" style="left:{R.uniform(0, 100):.1f}%;top:{R.uniform(0, 100):.1f}%;width:{R.uniform(6, 22):.1f}mm;height:auto;background:{c};opacity:{R.uniform(.25, .6):.2f}"></span>'
    return out


def text_block(cls='txt', name_first=False):
    name = '<div class="name"><span>اسم الطالبة:</span><i class="nameline"></i></div>'
    return f'''<div class="{cls}">
  <h1>{TITLE}<svg class="hh" viewBox="0 0 100 92"><path d="{HEART}" fill="none" stroke="#D9A441" stroke-width="7"/></svg></h1>
  <div class="ribbon">{SUB}</div>
  <h2>{TO}</h2>
  <p class="p1">{P1}</p>
  <p class="p2">{P2}</p>
  <p class="p3">{P3}</p>
  {name}
  <div class="foot">{FOOT}</div>
</div>'''


def bow(cls=''):
    return f'''<svg class="{cls}" viewBox="0 0 200 110"><g filter="url(#sh)">
  <path d="M100 52C70 10 18 8 22 44c4 30 50 26 78 8z" fill="url(#gLil)"/><path d="M100 52C130 10 182 8 178 44c-4 30-50 26-78 8z" fill="url(#gLil)"/>
  <path d="M96 58l-26 48l16-4l10 10l8-50zM104 58l26 48l-16-4l-10 10l-8-50z" fill="#B48BE0"/>
  <ellipse cx="100" cy="54" rx="16" ry="14" fill="#C9A6F0"/><path d="M40 40q20-14 46 6M160 40q-20-14-46 6" stroke="#fff" stroke-opacity=".6" stroke-width="4" fill="none"/></g></svg>'''


def tag():
    return f'<div class="tag">{bow("tbow")}<span>{TAG}</span></div>'


def page(kind, inner):
    return f'<section class="pg {kind}"><div class="frame"></div>{bokeh()}{inner}</section>'


# ---------------------------------------------------------------- 1. a letter inside an elegant envelope
env = f'''<svg class="art a1" viewBox="0 0 420 330">
  <g filter="url(#sh)"><path d="M20 120L210 10L400 120V310H20Z" fill="#F3C9D8"/>
  <rect x="20" y="120" width="380" height="190" rx="10" fill="url(#gEnv)"/>
  <path d="M20 310L170 205Q210 180 250 205L400 310Z" fill="#F7DCE5"/>
  <path d="M20 120L190 230Q210 242 230 230L400 120" fill="none" stroke="#E8B4C8" stroke-width="3"/></g>
  {heart(185, 196, .5, 'url(#gPink)')}
  <g stroke="#B79BD8" stroke-width="4" opacity=".8">{''.join(f'<line x1="{x}" y1="300" x2="{x + 14}" y2="300"/>' for x in range(36, 390, 28))}</g>
</svg>'''
p1 = page('d1', f'''<div class="card c1">{text_block()}</div>{env}
  {bow('bowtop')}<img class="stampimg" src="{STAMP}" alt="">{tag()}''')

# ---------------------------------------------------------------- 2. a bouquet holding a card of gratitude
flowers = ''
for (x, y, r, g) in [(150, 120, 46, 'gPink'), (95, 165, 40, 'gLil'), (205, 168, 42, 'gCream'), (120, 70, 34, 'gCream'), (190, 70, 36, 'gLil'), (150, 200, 36, 'gPink'), (60, 110, 30, 'gPink'), (240, 115, 30, 'gPink')]:
    flowers += rose(x, y, r, g)
bouquet = f'''<svg class="art a2" viewBox="0 0 300 470">
  {leaf(40, 170, 1.1, -150)}{leaf(250, 160, 1.1, -30)}{leaf(70, 60, .9, -120)}{leaf(230, 50, .9, -60)}
  {flowers}
  <path d="M60 210L150 450L240 210Q150 250 60 210Z" fill="url(#gWrap)" filter="url(#sh)"/>
  <path d="M60 210Q150 250 240 210" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>
  <path d="M150 330c-40-30-80-10-60 14c18 18 50 0 60-14c10 14 42 32 60 14c20-24-20-44-60-14z" fill="url(#gLil)" filter="url(#sh)"/>
  <circle cx="150" cy="333" r="11" fill="#B28AE0"/>
  <path d="M150 340q-24 50-44 80M150 340q22 50 40 82" stroke="#B28AE0" stroke-width="8" fill="none" stroke-linecap="round"/>
</svg>'''
p2 = page('d2', f'''{bouquet}<div class="card c2">{text_block()}</div>{tag()}
  <svg class="mini h2a" viewBox="0 0 100 92">{heart(0, 0, 1)}</svg><svg class="mini h2b" viewBox="0 0 100 92">{heart(0, 0, 1, 'url(#gLil)')}</svg>''')

# ---------------------------------------------------------------- 3. a girl giving her mother a letter of love and thanks
trail = ''.join(heart(40 + i * 46, 60 - i * 9 + (i % 2) * 14, .32 + i * .05, ['url(#gPink)', 'url(#gLil)'][i % 2], (i % 3 - 1) * 12) for i in range(6))
gift = f'''<div class="girlwrap"><img class="girl" src="{GIRL}" alt=""></div>
<svg class="art a3" viewBox="0 0 330 225"><g filter="url(#sh)"><rect x="40" y="90" width="150" height="100" rx="10" fill="url(#gEnv)"/>
  <path d="M40 92L115 150L190 92" fill="none" stroke="#E8B4C8" stroke-width="4"/></g>{heart(95, 118, .42)}
  {trail}<text x="115" y="215" text-anchor="middle" font-size="26" font-family="El Messiri" font-weight="700" fill="#C2568A">إلى أمي</text></svg>'''
p3 = page('d3', f'''{gift}<div class="card c3">{text_block()}</div>{tag()}''')

# ---------------------------------------------------------------- 4. a mailbox overflowing with hearts and letters
fly = ''
for i in range(9):
    x, y = 30 + i * 30 + R.uniform(-10, 10), 250 - i * 26 + R.uniform(-12, 12)
    if i % 3 == 1:
        fly += f'<g transform="translate({x} {y}) rotate({R.uniform(-25, 25):.0f})" filter="url(#sh)"><rect width="58" height="40" rx="5" fill="url(#gEnv)"/><path d="M2 3L29 24L56 3" fill="none" stroke="#E8B4C8" stroke-width="3"/>{heart(20, 14, .18)}</g>'
    else:
        fly += heart(x, y, R.uniform(.28, .5), ['url(#gPink)', 'url(#gLil)'][i % 2], R.uniform(-25, 25))
mail = f'''<div class="mailwrap"><img class="mailbox" src="{MAILBOX}" alt=""></div><svg class="art a4" viewBox="0 0 330 330">{fly}</svg>'''
p4 = page('d4', f'''{mail}<div class="card c4">{text_block()}</div>{tag()}''')

# ---------------------------------------------------------------- 5. a luxurious postcard with a golden stamp
scallop = ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#FFF8EC"/>' for x in range(16, 186, 17) for y in (6, 224)) + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#FFF8EC"/>' for y in range(23, 220, 17) for x in (6, 196))
stamp = f'''<svg class="art a5" viewBox="0 0 330 260">
  <g filter="url(#sh)" transform="translate(110 10)"><rect x="0" y="0" width="202" height="230" rx="4" fill="url(#gGold)"/>{scallop}
    <rect x="20" y="20" width="162" height="190" rx="6" fill="#FFF6DD" stroke="#D2A23A" stroke-width="3"/>
    {heart(51, 50, 1.0, 'url(#gGold)')}<text x="101" y="175" text-anchor="middle" font-size="18" font-family="El Messiri" font-weight="700" fill="#A8761A">بريد السعادة</text>
    <text x="101" y="198" text-anchor="middle" font-size="13" font-family="Almarai" fill="#A8761A">من القلب إلى القلب</text></g>
  <g fill="none" stroke="#C99A3A" stroke-width="3" opacity=".75"><circle cx="105" cy="140" r="62"/><circle cx="105" cy="140" r="50" stroke-dasharray="6 6"/>
  {''.join(f'<path d="M{-80 + 0} {110 + k * 16}q25-12 50 0t50 0t50 0"/>' for k in range(5))}</g>
</svg>'''
p5 = page('d5', f'''<div class="card c5">{text_block()}</div>{stamp}{tag()}''')

CSS = '''
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Almarai,Tajawal,sans-serif;color:#5A3A57;background:#ccc}
.pg{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;direction:rtl;
  background:radial-gradient(circle at 80% 15%,#FFF6FA 0,transparent 45%),radial-gradient(circle at 10% 90%,#F6ECFF 0,transparent 50%),linear-gradient(135deg,#FDEFF4,#F7EAFB 55%,#FFF6EC)}
.frame{position:absolute;inset:5mm;border-radius:7mm;padding:3.2mm;background:repeating-linear-gradient(45deg,#F2A7C3 0 7mm,#fff 7mm 10mm,#B8A2E3 10mm 17mm,#fff 17mm 20mm);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;opacity:.85}
.bk{position:absolute;aspect-ratio:1;border-radius:50%;filter:blur(1.2mm)}
.card{position:absolute;top:50%!important;transform:translateY(-50%);background:linear-gradient(#FFFDF9,#FFF7F1);border-radius:7mm;box-shadow:0 3mm 8mm #B9799A33,inset 0 0 0 .8mm #F4D8E3;padding:10mm 12mm 8mm}
.txt{display:flex;flex-direction:column;align-items:center;text-align:center;gap:3.2mm}
.txt h1{margin:0;font:700 40pt/1.1 'El Messiri',serif;color:#8A4E85;display:flex;align-items:center;gap:3mm}
.txt .hh{width:14mm;height:13mm}
.ribbon{background:linear-gradient(#FBE0EA,#F5C9DA);color:#7B4570;font:700 17pt 'El Messiri';padding:1.6mm 14mm;border-radius:2mm;position:relative;box-shadow:0 1mm 2mm #C9799A33}
.ribbon::before,.ribbon::after{content:"";position:absolute;top:1.5mm;border:4mm solid #EFB7CC;border-block-width:3.5mm;z-index:-1}
.ribbon::before{right:-6mm;border-left-color:transparent}.ribbon::after{left:-6mm;border-right-color:transparent}
.txt h2{margin:1.5mm 0 0;font:700 22pt 'El Messiri';color:#8A4E85}
.txt p{margin:0;font-size:15.5pt;line-height:1.75;color:#5A3A57}
.p1{font-weight:700;font-size:15.5pt!important;white-space:nowrap}
.p3{background:linear-gradient(90deg,transparent,#F8D3E2 15%,#F8D3E2 85%,transparent);padding:1mm 10mm;font-weight:700;color:#8A4E85!important}
.name{display:flex;align-items:flex-end;gap:2mm;font:700 16pt 'El Messiri';color:#8A4E85;margin-top:1mm}
.nameline{display:inline-block;width:80mm;border-bottom:.6mm dashed #D99AB8;height:7mm}
.nameline.filled{width:auto;min-width:80mm;height:auto;padding:0 5mm .5mm;font:700 22pt/1.2 'El Messiri';font-style:normal;color:#C2568A;text-align:center;border-bottom-style:solid}
.foot{margin-top:1mm;font:700 16pt 'El Messiri';color:#7B4570;border-top:.4mm solid #EBC5D6;padding-top:1.6mm}
.tag{position:absolute;top:10mm;right:12mm;width:36mm;text-align:center}
.tag .tbow{width:34mm;display:block;margin:0 auto -7mm;position:relative;z-index:1}
.tag span{display:block;background:#FFF8F1;border:.5mm dashed #E3A6BF;border-radius:3mm;padding:7mm 2mm 3mm;font:700 12pt/1.35 'El Messiri';color:#7B4570;box-shadow:0 1.5mm 3mm #B9799A33}
.art{position:absolute}
/* 1 envelope */
.d1 .c1{right:50mm;width:160mm}
.d1 .a1{left:8mm;bottom:22mm;width:90mm}
.d1 .bowtop{position:absolute;right:104mm;top:10mm;width:48mm;z-index:2}
.d1 .stampimg{position:absolute;left:22mm;top:20mm;width:46mm;border-radius:3mm;box-shadow:0 2mm 4mm #B9799A44;transform:rotate(-6deg)}
/* 2 bouquet */
.d2 .c2{right:48mm;width:162mm}
.d2 .a2{left:12mm;top:24mm;width:82mm}
.mini{position:absolute;width:12mm}.h2a{left:96mm;top:16mm;transform:rotate(-14deg)}.h2b{left:86mm;bottom:18mm;width:9mm}
/* 3 girl */
.d3 .girlwrap{position:absolute;left:4mm;bottom:6mm;width:96mm;height:150mm;-webkit-mask:radial-gradient(ellipse 50% 50% at 50% 55%,#000 66%,transparent 100%);mask:radial-gradient(ellipse 50% 50% at 50% 55%,#000 66%,transparent 100%)}
.d3 .girl{width:100%;height:100%;object-fit:cover}
.d3 .a3{left:14mm;top:8mm;width:90mm}
.d3 .c3{right:44mm;width:148mm}
/* 4 mailbox */
.d4 .mailwrap{position:absolute;left:6mm;bottom:6mm;width:92mm;height:172mm;-webkit-mask:radial-gradient(ellipse 50% 50% at 50% 50%,#000 68%,transparent 100%);mask:radial-gradient(ellipse 50% 50% at 50% 50%,#000 68%,transparent 100%)}
.d4 .mailbox{width:100%;height:100%;object-fit:cover}
.d4 .a4{left:56mm;top:12mm;width:70mm}
.d4 .c4{right:46mm;width:156mm}
/* 5 golden postcard */
.d5 .c5{right:20mm;width:172mm;background:linear-gradient(#FFFCF4,#FFF5E3);box-shadow:0 3mm 8mm #B98A3933,inset 0 0 0 1mm #E6C774,inset 0 0 0 2.4mm #FFF8EA,inset 0 0 0 2.9mm #E6C774}
.d5 .tag{right:auto;left:14mm;top:auto;bottom:12mm}
.d5 .a5{left:4mm;top:40mm;width:104mm}
'''
# with a names file (one name per line, kept outside the repository) every girl gets her own page, the five designs in turn
NAMES = [x.strip() for x in open(sys.argv[3]).read().split('\n') if x.strip()] if len(sys.argv) > 3 else []
PAGES = [p1, p2, p3, p4, p5]
esc = lambda x: x.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
BODY = ''.join(PAGES[k % 5].replace('<i class="nameline"></i>', f'<i class="nameline filled">{esc(n)}</i>') for k, n in enumerate(NAMES)) if NAMES else ''.join(PAGES)
html = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>بريد السعادة</title>
<link href="https://fonts.googleapis.com/css2?family=El+Messiri:wght@500;700&family=Almarai:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{defs()}{BODY}</body></html>'''
open(OUT, 'w').write(html)
print('ok')
