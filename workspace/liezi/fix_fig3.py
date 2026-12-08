# -*- coding: utf-8 -*-
"""Fix the lower band of figure 3 in p06."""
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = 'parts/p06.md'
t = open(p, encoding='utf-8').read()

old = '''<path d="M104 250 L104 276 L300 276" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.5"/>
<path d="M300 276 L300 288" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.5"/>
<path d="M514 250 L514 276 L300 276" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.5"/>
<text x="330" y="295" font-size="12" fill="currentColor" opacity="0.75">清輕者上為天・濁重者下為地・沖和氣者為人</text>'''

new = '''<text x="24" y="270" font-size="12" fill="currentColor" opacity="0.7">一、七、九之後，氣分為三：</text>
<rect x="24" y="280" width="280" height="46" rx="6" fill="#3f5f5a" opacity="0.07" stroke="#3f5f5a" stroke-opacity="0.3"/>
<text x="164" y="300" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">天</text>
<text x="164" y="318" text-anchor="middle" font-size="11.5" fill="currentColor" opacity="0.75">清輕之氣上浮</text>
<rect x="330" y="280" width="280" height="46" rx="6" fill="#3f5f5a" opacity="0.07" stroke="#3f5f5a" stroke-opacity="0.3"/>
<text x="470" y="300" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">地</text>
<text x="470" y="318" text-anchor="middle" font-size="11.5" fill="currentColor" opacity="0.75">濁重之形下凝</text>
<rect x="636" y="280" width="280" height="46" rx="6" fill="#3f5f5a" opacity="0.07" stroke="#3f5f5a" stroke-opacity="0.3"/>
<text x="776" y="300" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">人</text>
<text x="776" y="318" text-anchor="middle" font-size="11.5" fill="currentColor" opacity="0.75">沖和之氣在中</text>'''

assert old in t
t = t.replace(old, new)
t = t.replace('viewBox="0 0 940 330"', 'viewBox="0 0 940 360"')
t = t.replace('<text x="24" y="320" font-size="11.5" opacity="0.65" fill="currentColor">「七」的解釋',
              '<text x="24" y="348" font-size="11.5" opacity="0.65" fill="currentColor">「七」的解釋')
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('ok')
