# -*- coding: utf-8 -*-
import io

FIX = {
    'web/demo/articles/zhougong.html': '202612011124',
    'web/demo/articles/index.html': '202612121734',
    'web/demo/tabs/gap.html': '202612121734',
}
for path, old in FIX.items():
    with io.open(path, encoding='utf-8') as f:
        t = f.read()
    n = t.count('202612131521')
    t = t.replace('202612131521', old)
    with io.open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(t)
    print(path, 'replaced', n)
