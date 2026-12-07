# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
a = "'未聞弒君也。', '梁惠王下8；誅一夫'"
b = "'未聞弒君也。」', '梁惠王下8；誅一夫'"
if a in s:
    s = s.replace(a, b)
    print('ok')
else:
    print('MISS')
s = s.replace("    with open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8') as f:",
              "    out.sort(key=lambda x: x['id'])\n    with open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8') as f:")
open(p, 'w', encoding='utf-8').write(s)
