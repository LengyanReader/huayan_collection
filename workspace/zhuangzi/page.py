# -*- coding: utf-8 -*-
"""Fetch IA page images (jp2-derived jpg) for a given item."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, r'C:\DA_Practice\huayan_collection\workspace\zhuangzi')
import iautil  # noqa: E402

OUT = r'C:\DA_Practice\huayan_collection\workspace\zhuangzi\plates'


def page(ident, n, scale=1):
    """n = IA leaf index (0-based)."""
    url = 'https://archive.org/download/%s/page/n%d.jpg' % (ident, n)
    if scale != 1:
        url = 'https://archive.org/download/%s/page/n%d_w800.jpg' % (ident, n)
    dest = os.path.join(OUT, '%s_n%03d.jpg' % (ident, n))
    return iautil.download(ident, 'page/n%d.jpg' % n, dest)


if __name__ == '__main__':
    ident = sys.argv[1]
    n = int(sys.argv[2])
    p = page(ident, n)
    print(p, os.path.getsize(p))
