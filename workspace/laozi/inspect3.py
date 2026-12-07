# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')
for k, kw in [('jiutangshu_liyi_4', '丙申，詔'), ('tanghuiyao_50', '乾封元年'),
              ('songshi_zhenzong', '庚午'), ('yuanshi_shilao', '太祖時方西征')]:
    t = open('workspace/laozi/sources/' + k + '.txt', encoding='utf-8').read()
    i = t.find(kw)
    print('##', k, i)
    print(t[max(0, i - 260):i + 420])
    print()
