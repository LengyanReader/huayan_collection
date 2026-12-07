# -*- coding: utf-8 -*-
"""Build 2x2 composites of the first text page of each 南華真經注疏 volume,
so the 卷<->冊 mapping can be read off in a few images."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, r'C:\DA_Practice\huayan_collection\workspace\zhuangzi')
from PIL import Image  # noqa: E402
import page as pg  # noqa: E402

IDENTS = ['02092062.cn', '02092063.cn', '02092064.cn', '02092065.cn', '02092066.cn',
          '02092067.cn', '02092068.cn', '02092069.cn', '02092070.cn', '02092071.cn',
          '02092072.cn', '02092073.cn', '02092074.cn', '02092075.cn', '02092076.cn',
          '02092077.cn', '02092078.cn', '02092079.cn', '02092080.cn', '02092081.cn',
          '02092082.cn', '02092083.cn']

PAGE_NO = 2
TILE_W = 820

paths = []
for i, ident in enumerate(IDENTS, 1):
    p = pg.page(ident, PAGE_NO)
    paths.append((i, p))

groups = [paths[i:i + 4] for i in range(0, len(paths), 4)]
for gi, grp in enumerate(groups, 1):
    tiles = []
    for vol, p in grp:
        im = Image.open(p).convert('RGB')
        h = int(im.height * TILE_W / im.width)
        im = im.resize((TILE_W, h), Image.LANCZOS)
        tiles.append((vol, im))
    th = max(t[1].height for t in tiles)
    canvas = Image.new('RGB', (TILE_W * 2, th * 2 + 20), 'white')
    for k, (vol, im) in enumerate(tiles):
        x = (k % 2) * TILE_W
        y = (k // 2) * (th + 20)
        canvas.paste(im, (x, y))
    out = os.path.join(pg.OUT, 'grid_%02d.png' % gi)
    canvas.save(out)
    print(out, [v for v, _ in grp])
