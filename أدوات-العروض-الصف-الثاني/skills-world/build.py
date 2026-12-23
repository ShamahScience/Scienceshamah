"""Build «عالم المهارات»: inline three.js and the questions, treasures and verses from «أبواب المهارات».
Usage: python3 build.py THREE_MIN_JS DOORS_HTML OUT_HTML"""
import re, sys
three, doors, out = sys.argv[1:4]
src = open(__file__.replace('build.py', 'world.src.html'), encoding='utf-8').read()
d = open(doors, encoding='utf-8').read()
def block(name):
    m = re.search(r'const ' + name + r' = \[.*?\n\];', d, re.S)
    assert m, name
    return m.group(0)
data = '\n'.join(block(n) for n in ('Q', 'TR', 'V'))
js = open(three, encoding='utf-8').read()
assert '</script' not in js
src = src.replace('/*THREE*/', js).replace('/*DATA*/', data)
open(out, 'w', encoding='utf-8').write(src)
print('ok', len(src))
