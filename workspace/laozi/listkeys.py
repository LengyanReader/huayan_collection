# -*- coding: utf-8 -*-
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
m = json.load(open('workspace/laozi/manifest.json', encoding='utf-8'))
for k, v in m.items():
    print(k, '|', (v.get('title') or '')[:60], '|', v.get('evidence_tier'),
          v.get('usable_for_quotes'), v.get('chars'))
