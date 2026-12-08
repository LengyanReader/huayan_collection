# -*- coding: utf-8 -*-
"""390px overflow + console check for the Liezi article page."""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(r'C:\DA_Practice\huayan_collection')
HTML = ROOT / 'web' / 'demo' / 'articles' / 'liezi.html'

errors = []
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.on('pageerror', lambda e: errors.append('pageerror: %s' % e))
    pg.on('console', lambda m: errors.append('console: %s' % m.text)
          if m.type == 'error' else None)
    pg.goto(HTML.as_uri())
    pg.wait_for_timeout(700)

    d = pg.evaluate("""() => {
      document.querySelectorAll('.secfold-body').forEach(b => b.style.display = 'block');
      const iw = window.innerWidth;
      const bad = [];
      const skip = (el) => el.closest('.scroll-x') || el.closest('pre');
      document.querySelectorAll('body *').forEach(el => {
        if (skip(el)) return;
        const r = el.getBoundingClientRect();
        if (r.width === 0) return;
        if (r.right > iw + 1 || r.left < -1) {
          bad.push({tag: el.tagName, cls: (el.className||'').toString().slice(0,40),
                    right: Math.round(r.right), w: Math.round(r.width),
                    txt: (el.textContent||'').trim().slice(0,30)});
        }
      });
      return {docSW: document.documentElement.scrollWidth, bodySW: document.body.scrollWidth,
              innerWidth: iw, bad: bad.slice(0, 12), badN: bad.length,
              tables: document.querySelectorAll('table').length,
              figs: document.querySelectorAll('figure').length};
    }""")
    print('docSW=%(docSW)s bodySW=%(bodySW)s innerWidth=%(innerWidth)s '
          'tables=%(tables)s figures=%(figs)s' % d)
    print('bad elements:', d['badN'])
    for x in d['bad']:
        print('  ', x)
    print('console/page errors:', len(errors))
    for e in errors[:10]:
        print('  ', e)
    b.close()
