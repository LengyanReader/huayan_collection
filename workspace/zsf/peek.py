import sys, re
sys.stdout.reconfigure(encoding='utf-8')
for v in range(3, 9):
    t = open('sources/zsf_qj%d.txt' % v, encoding='utf-8').read()
    hs = re.findall(r'^==\s*(.+?)\s*==$', t, re.M)
    print('--- 卷%d (%d chars, %d heads)' % (v, len(t), len(hs)))
    print(' | '.join(hs))
    print()
