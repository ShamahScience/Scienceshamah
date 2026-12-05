"""Draw the soil-layers and explore-more simulation pictures as SVG (rendered to PNG by kit/render.js)."""
import random, sys, os
OUT = sys.argv[1]
R = random.Random(7)
def w(n, s): open(os.path.join(OUT, n + '.svg'), 'w').write(s)
def leaf(x, y, sc, rot, c):
    return f'<path transform="translate({x} {y}) rotate({rot}) scale({sc})" d="M0 0 q30 -26 66 -8 q-26 26 -66 8Z" fill="{c}" stroke="#4A2C14" stroke-width="2"/>'
def rock(x, y, rx, ry, c='#E9E4DA'):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" stroke="#9C8F80" stroke-width="3" transform="rotate({R.randint(-25,25)} {x} {y})"/>'
def specks(x0, y0, x1, y1, n, cols, r=(2, 6)):
    return ''.join(f'<circle cx="{R.uniform(x0,x1):.0f}" cy="{R.uniform(y0,y1):.0f}" r="{R.uniform(*r):.1f}" fill="{R.choice(cols)}"/>' for _ in range(n))

# ---------- soil cross-section: grass, surface soil (dark, roots, decayed remains), subsurface soil (light, rock pieces)
g = '<rect x="0" y="80" width="1000" height="250" fill="#4A2E1A"/><rect x="0" y="330" width="1000" height="430" fill="#C8863F"/>'
g += '<path d="M0 330 Q250 316 500 334 T1000 326 L1000 345 Q750 352 500 340 T0 348Z" fill="#8A5A2E"/>'
g += specks(0, 90, 1000, 320, 260, ['#2E1C10', '#6B4426', '#3A2414', '#7A5232'])
for _ in range(10):
    g += leaf(R.uniform(40, 940), R.uniform(110, 300), R.uniform(.5, .8), R.randint(0, 360), R.choice(['#7A4A20', '#5E3A1A', '#8B5A2B']))
for _ in range(5):
    x, y = R.uniform(60, 940), R.uniform(130, 300)
    g += f'<path d="M{x:.0f} {y:.0f} q22 -10 44 4 q20 12 40 2" stroke="#C9A27A" stroke-width="5" fill="none" stroke-linecap="round"/>'
for x in (160, 420, 700, 880):  # roots from the grass into the surface soil
    g += (f'<path d="M{x} 85 q-8 60 6 120 q10 50 -6 100 M{x} 120 q-40 30 -70 80 M{x+4} 170 q40 20 60 70" stroke="#E8D6B0" stroke-width="5" fill="none" stroke-linecap="round"/>')
g += specks(0, 350, 1000, 750, 220, ['#E0A55E', '#A86A2E', '#F0C489', '#B57434'], (2, 5))
for _ in range(16):
    g += rock(R.uniform(50, 950), R.uniform(420, 730), R.uniform(18, 46), R.uniform(10, 22))
g += ''.join(f'<path d="M{x} 82 q{R.randint(-14,14)} -50 {R.randint(-6,6)} -78" stroke="{R.choice(["#3E9A2E", "#56B33D", "#2F7F22"])}" stroke-width="7" fill="none" stroke-linecap="round"/>'
             for x in range(8, 1000, 16))
g += '<rect x="0" y="78" width="1000" height="10" fill="#3B7A26"/>'
w('section', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 760">{g}<rect x="2" y="2" width="996" height="756" fill="none" stroke="#5D3A22" stroke-width="5"/></svg>')

# ---------- shovel
w('shovel', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 420">'
  '<rect x="88" y="10" width="24" height="250" rx="10" fill="#B07A45" stroke="#6E4520" stroke-width="4"/>'
  '<rect x="60" y="6" width="80" height="26" rx="12" fill="#D23B3B" stroke="#8E2424" stroke-width="4"/>'
  '<path d="M40 250 h120 v70 q0 70 -60 92 q-60 -22 -60 -92Z" fill="#AEB6BD" stroke="#5F676E" stroke-width="5"/>'
  '<path d="M60 270 v50 q0 40 30 60" stroke="#E3E8EC" stroke-width="8" fill="none" stroke-linecap="round"/></svg>')

# ---------- seedling with roots
w('seedling', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 360">'
  '<path d="M150 200 q-6 60 4 150 M150 230 q-50 30 -80 90 M152 260 q50 20 70 80 M150 300 q-25 20 -30 50" stroke="#E8D6B0" stroke-width="7" fill="none" stroke-linecap="round"/>'
  '<path d="M150 205 q-4 -90 6 -170" stroke="#3E8E2E" stroke-width="12" fill="none" stroke-linecap="round"/>'
  '<path d="M152 110 q-90 -60 -130 -10 q60 50 130 10Z" fill="#56B33D" stroke="#2F6B22" stroke-width="5"/>'
  '<path d="M156 70 q80 -70 130 -20 q-60 60 -130 20Z" fill="#6CC24A" stroke="#2F6B22" stroke-width="5"/>'
  '<path d="M156 40 q-30 -40 -10 -36 q30 6 10 36Z" fill="#7ED957" stroke="#2F6B22" stroke-width="4"/></svg>')

# ---------- magnified circles
def mag(name, bg, inner):
    w(name, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 420"><defs><clipPath id="c"><circle cx="210" cy="210" r="190"/></clipPath></defs>'
      f'<g clip-path="url(#c)"><rect width="420" height="420" fill="{bg}"/>{inner}</g>'
      '<circle cx="210" cy="210" r="192" fill="none" stroke="#2B2B2B" stroke-width="16"/><circle cx="210" cy="210" r="182" fill="none" stroke="#FFFFFF" stroke-width="5" opacity=".6"/></svg>')
inner = specks(20, 20, 400, 400, 160, ['#2E1C10', '#6B4426', '#7A5232'], (3, 8))
for _ in range(6):
    inner += leaf(R.uniform(60, 330), R.uniform(80, 340), R.uniform(.9, 1.3), R.randint(0, 360), R.choice(['#7A4A20', '#A0602A', '#5E3A1A']))
inner += '<path d="M60 300 q60 -30 120 0 q50 24 110 -10" stroke="#E8D6B0" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M120 110 q40 -20 90 6" stroke="#C9A27A" stroke-width="8" fill="none" stroke-linecap="round"/>'
mag('mag_top', '#4A2E1A', inner)
inner = specks(20, 20, 400, 400, 170, ['#E0A55E', '#A86A2E', '#F0C489'], (3, 8))
inner += ''.join(rock(R.uniform(70, 350), R.uniform(70, 350), R.uniform(30, 60), R.uniform(18, 34)) for _ in range(5))
mag('mag_sub', '#C8863F', inner)
inner = ''.join(rock(R.uniform(60, 360), R.uniform(60, 360), R.uniform(30, 58), R.uniform(22, 40), R.choice(['#CFC6BA', '#B8AEA2', '#DCD3C7', '#A79B8C'])) for _ in range(11))
mag('mag_gravel', '#B58B5E', specks(20, 20, 400, 400, 90, ['#8A6440', '#6B4C30'], (3, 7)) + inner)

# ---------- gravel left in the sieve, light fine soil
g = ''.join(rock(R.uniform(40, 560), R.uniform(70, 150), R.uniform(20, 40), R.uniform(14, 24), R.choice(['#CFC6BA', '#B8AEA2', '#DCD3C7', '#A79B8C'])) for _ in range(14))
w('gravel', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 180">{g}</svg>')
