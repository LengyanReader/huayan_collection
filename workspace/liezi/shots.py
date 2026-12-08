from playwright.sync_api import sync_playwright
from pathlib import Path

p = Path('workspace/liezi/shot1.png').resolve()
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={'width': 1280, 'height': 900})
    pg.goto(Path('web/demo/articles/liezi.html').resolve().as_uri())
    pg.wait_for_timeout(600)
    pg.evaluate("document.querySelectorAll('.secfold-body').forEach(b=>b.style.display='block')")
    pg.wait_for_timeout(300)
    figs = pg.query_selector_all('figure')
    for i, f in enumerate(figs):
        f.screenshot(path=str(p.with_name('shot%d.png' % (i + 1))))
    b.close()
print(p.parent)
