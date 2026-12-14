"""Crop the book sections from the teacher's screenshots and find the blue answer boxes (to cover them on the slides)."""
import json
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
U = '/root/.claude/uploads/1c41ab0e-a142-5782-9329-8c39cd9d6dc4/'
A, B, C = (Image.open(U + f).convert('RGB') for f in ('691972f1-image.png', '62f68aeb-image.png', '690cf2aa-image.png'))
CROPS = {'vocab': (A, (186, 408, 1190, 1218)), 'q67': (B, (0, 560, 1320, 1112)), 'q89': (B, (0, 1112, 1320, 1560)),
         'table': (C, (300, 50, 985, 420)), 'test1': (C, (243, 975, 1190, 1410)), 'test2': (C, (243, 1425, 1190, 1925))}
out = {}
for n, (im, b) in CROPS.items():
    c = im.crop(b); c.save(f'pg/{n}.png')
    a = np.asarray(c).astype(int); r, g, bl = a[..., 0], a[..., 1], a[..., 2]
    mask = (bl > 130) & (r < 90) & (g < 120) & (bl - r > 70)
    lab, k = ndimage.label(ndimage.binary_dilation(mask, iterations=2))
    boxes = []
    for sl in ndimage.find_objects(lab):
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        if (x1 - x0) > 40 and (y1 - y0) > 18:
            boxes.append([x0, y0, x1, y1])
    boxes = [q for q in boxes if not any(o != q and o[0] <= q[0] and o[1] <= q[1] and o[2] >= q[2] and o[3] >= q[3] for o in boxes)]
    out[n] = {'size': c.size, 'boxes': sorted(boxes, key=lambda q: (q[1], -q[0]))}
    v = c.copy(); d = ImageDraw.Draw(v)
    for q in boxes: d.rectangle(q, outline=(255, 0, 0), width=4)
    v.save(f'pg/_{n}.png')
json.dump(out, open('pg/boxes.json', 'w'), indent=1)
for n in out: print(n, out[n]['size'], len(out[n]['boxes']), out[n]['boxes'])
