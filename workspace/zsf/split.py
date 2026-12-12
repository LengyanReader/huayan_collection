import io, sys
sys.stdout.reconfigure(encoding='utf-8')
p = r'parts/p01.md'
t = open(p, encoding='utf-8').read()
k = t.find('\n## 名相：')
head, tail = t[:k], t[k + 1:]
open(p, 'w', encoding='utf-8', newline='\n').write(head.rstrip('\n') + '\n')
open('parts/p02.md', 'w', encoding='utf-8', newline='\n').write(tail)
print('p01', len(head), 'p02', len(tail))
print(tail[:60])
