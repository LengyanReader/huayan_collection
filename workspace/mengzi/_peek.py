# -*- coding: utf-8 -*-
import sys, json, yaml
sys.stdout.reconfigure(encoding='utf-8')
qs = yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8'))
print(json.dumps(qs[0], ensure_ascii=False, indent=1))
m = json.load(open('workspace/mengzi/manifest.json', encoding='utf-8'))
print(type(m))
if isinstance(m, dict):
    print(list(m)[:5])
    k = list(m)[0]
    print(json.dumps(m[k], ensure_ascii=False, indent=1)[:600])
