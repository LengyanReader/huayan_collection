#!/usr/bin/env python3
"""Verify web/demo build output (index + 6 tab pages) structure before deployment."""
import sys
import os
import shutil
import subprocess, re
import json

# Windows console cp1252 下中文输出会 UnicodeEncodeError — 强制 UTF-8
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = os.path.join(ROOT, 'web', 'demo')
ARTICLES = os.path.join(DEMO, 'articles')

TABS = ['lineage', 'gap', 'jiaoxing', 'frontier', 'cosmology', 'spirit']
TAB_TITLES = ['法脉传承', '华严文献', '教海行云', '前沿对话', '世主妙严', '灵性仁本']
DATA_VARS = {
    'lineage': ['var GRAPH'],
    'gap': ['var GAP'],
    'jiaoxing': ['var PRACTICE_DATA'],
    'frontier': ['var FRONTIER_DATA', 'var SPIRIT_DATA'],  # 任一即可
    'cosmology': ['var COSMOLOGY_DATA', 'var SPIRIT_DATA'],
    'spirit': ['var SPIRIT_DATA'],
}

errors = 0

def fail(msg):
    global errors
    errors += 1
    print(f'  FAIL: {msg}')

def ok(msg):
    print(f'  OK:   {msg}')

# ── index.html (导航主页) ──
idx_path = os.path.join(DEMO, 'index.html')
print(f'Verifying {idx_path}\n')
if not os.path.exists(idx_path):
    fail('index.html missing')
else:
    with open(idx_path, encoding='utf-8') as f:
        idx = f.read()
    ok(f'index.html ({len(idx):,} bytes)')
    if not idx.lstrip().startswith('<!DOCTYPE html>'):
        fail('index: missing <!DOCTYPE html>')
    else:
        ok('index: starts with <!DOCTYPE html>')
    if not idx.strip().endswith('</html>'):
        fail('index: must end with </html>')
    else:
        ok('index: ends with </html>')
    for t in TABS:
        if t == 'lineage':
            # F.0 双子页架构：lineage 经法脉传承模块壳路由（famai/index.html 内直链 tabs/lineage.html）
            if 'tabs/lineage.html' not in idx and 'famai/index.html' not in idx:
                fail('index: lineage entry missing (direct tabs/lineage.html or via famai/index.html shell)')
            shell_path = os.path.join(DEMO, 'famai', 'index.html')
            if not os.path.exists(shell_path):
                fail('famai shell missing (web/demo/famai/index.html)')
            else:
                with open(shell_path, encoding='utf-8') as f:
                    shell = f.read()
                if '../tabs/lineage.html' not in shell:
                    fail('famai shell: missing link to ../tabs/lineage.html')
                if 'famai_subpages.yaml' not in shell:
                    fail('famai shell: missing registry provenance (famai_subpages.yaml)')
                else:
                    ok('famai shell: routes lineage subpage + registry provenance present')
                # F.2 registry-driven：status=live 的子页文件必须实存（扩编性验证）
                try:
                    import yaml as _yaml
                    with open(os.path.join(ROOT, 'data', 'famai_subpages.yaml'), encoding='utf-8') as f:
                        reg = _yaml.safe_load(f)
                    for s in (reg or {}).get('subpages', []):
                        fp = s.get('file', '')
                        if s.get('status') == 'live' and fp and not os.path.exists(
                                os.path.normpath(os.path.join(DEMO, 'famai', fp))):
                            fail('registry live subpage file missing: %s' % fp)
                except Exception as e:
                    fail('cannot verify famai registry: %s' % e)
                if 'shanhe.html' not in shell:
                    fail('famai shell: live subpage B (shanhe.html) not linked')
                shp = os.path.join(DEMO, 'famai', 'shanhe.html')
                lic = os.path.join(DEMO, 'famai', 'license.html')
                if not os.path.exists(shp):
                    fail('shanhe.html missing (registry says live)')
                else:
                    with open(shp, encoding='utf-8') as f:
                        sh = f.read()
                    for marker in ['var SHANHE', 'Ghost Diff', 'manifest.yaml', 'license.html',
                                   'Harvard Dataverse', '静态兜底', 'GPL-3.0',
                                   # F.3 S2 点人溯事 + S6 零坐标深链
                                   'id="g-person"', 'id="person-select"', 'id="st-prev"',
                                   'id="st-next"', 'cite-card', '点人溯事']:
                        if marker not in sh:
                            fail('shanhe.html missing marker: %s' % marker)
                    # F.3 逐字回源引文挂载完整性（数据↔页面一致·miss=0 的页面侧证）
                    _cyp = os.path.join(ROOT, 'data', 'events', 'person_chronicle_citations.yaml')
                    if not os.path.exists(_cyp):
                        fail('person_chronicle_citations.yaml missing (F.3)')
                    else:
                        import yaml as _cyaml
                        with open(_cyp, encoding='utf-8') as _cf:
                            _cit = _cyaml.safe_load(_cf)
                        _st = [s for p in _cit.get('persons', {}).values() for s in p.get('stations', [])]
                        _src = [s for s in _st if s.get('status') == 'sourced']
                        _pend = [s for s in _st if s.get('status') == 'pending']
                        if len(_st) != 33 or len(_src) != 28 or len(_pend) != 5:
                            fail('F.3 chronicle counts off: st=%d sourced=%d pending=%d'
                                 % (len(_st), len(_src), len(_pend)))
                        for s in _src:  # 每条 sourced 引文逐字在场（繁体回源字节·信息無损）
                            if s.get('quote') and s['quote'] not in sh:
                                fail('F.3 sourced quote not in shanhe.html: %s#%s'
                                     % (s.get('source'), s.get('anchor')))
                        if sh.count('〔待核〕底本未载此站逐字句') != len(_pend):
                            fail('F.3 station-level 〔待核〕 count mismatch in fallback')
                        ok('F.3 person-chronicle 5祖/33站·sourced28逐字在场·pending5标〔待核〕')

                    # ── F.4 地谱卡(S3)+法脉展开(S4)+图例隔离(S5)·只读投影页侧证 ──
                    for m4 in ['id="g-temple"', 'id="lineage-select"', 'id="legend"',
                               'id="lineage-svg"', '只读投影', '递归弟子链', '法系分支图例']:
                        if m4 not in sh:
                            fail('F.4 shanhe.html missing marker: %s' % m4)
                    _mm = re.search(r'var SHANHE = (\{.*?\});</script>', sh, re.S)
                    if not _mm:
                        fail('F.4 cannot locate SHANHE payload for projection check')
                    else:
                        _sh = json.loads(_mm.group(1).replace('<\\/', '</'))
                        _tpl = _sh.get('temples', [])
                        _lin = _sh.get('lineage', {})
                        _mast = _lin.get('masters', [])
                        _br = _lin.get('branches', [])
                        _bb = _lin.get('backbone', [])
                        # 计数守卫（与 build._f4_* 投影预期一致）
                        if len(_tpl) != 12:
                            fail('F.4 S3 华严要地应 12 处，实得 %d' % len(_tpl))
                        if len(_mast) != 18:
                            fail('F.4 S4 可展开祖师应 18 位，实得 %d' % len(_mast))
                        if len(_br) != 6:
                            fail('F.4 S5 法系色块应 6 支，实得 %d' % len(_br))
                        if len(_bb) < 5:
                            fail('F.4 五祖骨干应≥5 世，实得 %d' % len(_bb))
                        # 只读投影一致性：每要地 school 必含华严/贤首 或 id t_huayan_ 前缀
                        for t in _tpl:
                            _s = t.get('school') or ''
                            if not (('华严' in _s) or ('贤首' in _s) or str(t.get('id', '')).startswith('t_huayan_')):
                                fail('F.4 要地投影越界（非华严核心子集）: %s' % t.get('id'))
                        # 未具名弟子→静态兜底逐条标〔待核〕；计数与 trees 中 dverified=false 边数一致
                        _unnamed = sum(1 for mid in _lin.get('trees', {})
                                       for e in _lin['trees'][mid] if not e.get('dverified'))
                        _pend_markers = sh.count('〔待核〕无 name 记录')
                        if _pend_markers != _unnamed:
                            fail('F.4 未具名弟子〔待核〕兜底计数不符: 页=%d 数据=%d'
                                 % (_pend_markers, _unnamed))
                        # 反向边守卫：法统序次内不得出现 高序→低序 直系边（如 宗密→澄观）
                        _order = {'person_001': 1, 'person_002': 2, 'person_003': 3,
                                  'person_004': 4, 'person_005': 5}
                        for mid in _lin.get('trees', {}):
                            for e in _lin['trees'][mid]:
                                f, d = e.get('parent'), e.get('disc')
                                if f in _order and d in _order and e.get('rel') == 'MASTER_OF' \
                                        and _order[f] > _order[d]:
                                    fail('F.4 反向直系边漏网: %s→%s' % (f, d))
                        ok('F.4 只读投影 S3要地12·S4祖师18/骨干%d世·S5色块6·未具名弟子%d标〔待核〕·反向边已剔'
                           % (len(_bb), _unnamed))

                    # ── F.5 视觉持平批·静态侧证（对标 jiangshan-map 八项·clean-room）──
                    for m5 in ['id="tl-range"', 'id="tl-year"', 'id="tl-meta"', 'id="gs-input"',
                               'id="gs-drop"', 'id="tip"', '@keyframes nodeIn',
                               '@media(max-width:820px)', '--verm:#a83a24']:
                        if m5 not in sh:
                            fail('F.5 shanhe.html missing marker: %s' % m5)
                    if 'Songti SC' not in sh or 'Noto Serif CJK SC' not in sh:
                        fail('F.5 羊皮纸衬线字栈缺失（Songti/Noto Serif 任一不在场）')
                    if '#__YMIN__' in sh or '#__YMAX__' in sh or '__Y0__' in sh or '__YMIN__' in sh:
                        fail('F.5 时间滑轨模板 token 未替换完全')
                    _ym = re.search(r'id="tl-range"[^>]*min="(\d+)" max="(\d+)"', sh)
                    if not _ym:
                        fail('F.5 tl-range min/max 不可解析（数据驱动滑轨未落地）')
                    elif int(_ym.group(1)) >= int(_ym.group(2)):
                        fail('F.5 tl-range min≥max: %s≥%s' % (_ym.group(1), _ym.group(2)))
                    if '帝号/年号〔待核·断代底图未含〕' not in sh:
                        fail('F.5 帝号/年号诚实〔待核〕标不在场（不得臆造年号）')
                    ok('F.5 视觉持平 滑轨%s–%s·搜索/tooltip·朱红Ghost·羊皮纸字栈·断点动画·年号诚实〔待核〕'
                       % (_ym.group(1), _ym.group(2)))

                    # ── F.6a 法脉时间化·静态侧证 ──
                    for m6 in ['id="g-linmap"', 'id="lingeo-toggle"', 'renderLinGeo', 'person_geo']:
                        if m6 not in sh:
                            fail('F.6a shanhe.html missing marker: %s' % m6)
                    _pg = _sh.get('person_geo', {})
                    if len(_pg) < 40:
                        fail('F.6a person_geo 应≥40 条目（42 祖师有 route），实得 %d' % len(_pg))
                    _lin_masters = [m['id'] for m in _lin.get('masters', [])]
                    _geo_covered = sum(1 for mid in _lin_masters if mid in _pg)
                    if _geo_covered < 15:
                        fail('F.6a 18 可展开祖师中仅 %d 位有 geo（应≥15）' % _geo_covered)
                    ok('F.6a 法脉时间化 g-linmap·toggle·person_geo %d 条·祖师 geo 覆盖 %d/%d'
                       % (len(_pg), _geo_covered, len(_lin_masters)))

                    # ── G.0 D3 基座 + 全法脉网络只读投影·静态侧证 ──
                    if 'd3js.org v7.9.0' not in sh:
                        fail('G.0 shanhe.html 未内联 D3 v7.9.0（vendor/d3.v7.min.js 缺失或未前置）')
                    if '"lineage_net"' not in sh:
                        fail('G.0 shanhe.html 缺 lineage_net 投影')
                    _net = _sh.get('lineage_net', {})
                    _nn, _nl = len(_net.get('nodes', [])), len(_net.get('links', []))
                    if _nn < 40:
                        fail('G.0 lineage_net 节点应≥40（全库 80），实得 %d' % _nn)
                    if _nl < 90:
                        fail('G.0 lineage_net 边应≥90（98 剔自环=97），实得 %d' % _nl)
                    _loose = [e for e in _net.get('links', []) if e.get('source') == e.get('target')]
                    if _loose:
                        fail('G.0 lineage_net 含自环（应剔）: %d' % len(_loose))
                    _badrel = [e for e in _net.get('links', [])
                               if e.get('rel') not in ('MASTER_OF', 'INFLUENCED', 'CONTEMPORARY')]
                    if _badrel:
                        fail('G.0 lineage_net 含非法/臆造关系: %d' % len(_badrel))
                    ok('G.0 D3 v7.9.0 内联·lineage_net 只读投影 %d 点/%d 边/%d 支·零自环·零臆造边'
                       % (_nn, _nl, len(_net.get('branches', []))))

                    # ── G.1 单祖子树 d3-hierarchy 跃迁·静态侧证（内联 shanhe.js）──
                    for m1 in ['DS.hierarchy', 'DS.tree().nodeSize', 'DS.zoom()',
                               'collapseSet', "'g.lin-g'", "'lg-edge'"]:
                        if m1 not in sh:
                            fail('G.1 shanhe.html 缺 d3-tree 升级标记: %s（renderTree 未跃迁）' % m1)
                    ok('G.1 单祖子树 d3-hierarchy：hierarchy/tree.nodeSize/zoom/折叠/lin-g/elbow 连线齐备')

                    # ── G.2 全法脉网络总览 d3-force·静态侧证 ──
                    for m2 in ['id="lineage-net-svg"', 'id="net-reset"', 'DS.forceSimulation',
                               'forceManyBody', "'net-node'", "'net-link'", '全法脉网络边表']:
                        if m2 not in sh:
                            fail('G.2 shanhe.html 缺网络总览标记: %s' % m2)
                    _nl2 = _net.get('links', [])
                    _tri = set(e.get('rel') for e in _nl2)
                    if not {'MASTER_OF', 'INFLUENCED', 'CONTEMPORARY'} <= _tri:
                        fail('G.2 lineage_net 未同时含三类边（实：%s）' % _tri)
                    ok('G.2 全法脉网络 d3-force：lineage-net-svg 容器·力导向·三边型·静态兜底边表在场')

                    # ── G.3 放射式·时间轴法脉 d3.tree radial·静态侧证 ──
                    for m3 in ['id="lineage-radial-svg"', 'id="radial-reset"', 'id="rd-angle-year"',
                               'DS.linkRadial', 'DS.tree().size', "'rd-node'", "'rd-link'"]:
                        if m3 not in sh:
                            fail('G.3 shanhe.html 缺放射式标记: %s（renderRadial 未跃迁）' % m3)
                    if '递归弟子链' not in sh:
                        fail('G.3 放射子树无 S4 逐字代际兜底链表（信息無损失守）')
                    ok('G.3 放射式时间轴 d3.tree radial：lineage-radial-svg 容器·linkRadial 连线·纪年/代际角·S4 弟子链逐字兜底在场')

                    # ── G.4 四视图联动·选择总线（linked brushing）·静态侧证 ──
                    for m4 in ['id="bs-status"', 'function bsSelect', 'function bsApply',
                               "'bs-hl'", "'bs-neighbor'", "sel=' + encodeURIComponent", "view=' + encodeURIComponent"]:
                        if m4 not in sh:
                            fail('G.4 shanhe.html 缺选择总线标记: %s（linked brushing 未跃迁）' % m4)
                    # 零坐标深链铁律：sel/view 只携语义 id，不得入经纬
                    if re.search(r"(lat|lon|lng)='\s*\+", sh):
                        fail('G.4 syncURL 疑似将坐标拼入深链（违反零坐标铁律）')
                    ok('G.4 四视图联动·选择总线：bs-status 面板·bsSelect/bsApply 跨视图高亮·.bs-hl/.bs-neighbor·URL 含 sel/view 零坐标')

                    if not os.path.exists(lic):
                        fail('license.html missing')
                    else:
                        with open(lic, encoding='utf-8') as f:
                            L = f.read()
                        for m2 in ['GPL-3.0', 'Public Domain', 'redistribution',
                                   'manifest.yaml', 'f2_fetch_geo.py']:
                            if m2 not in L:
                                fail('license.html missing marker: %s' % m2)
                        ok('F.2 shanhe subpage + license page complete (registry live verified)')
        elif f'tabs/{t}.html' not in idx:
            fail(f'index: missing link to tabs/{t}.html')
    ok('index: links to all 6 tab pages')
    for title in TAB_TITLES:
        if title not in idx:
            fail(f'index: missing module title "{title}"')

print()

# ── 6 个 Tab 页面 ──
for t, title in zip(TABS, TAB_TITLES):
    path = os.path.join(DEMO, 'tabs', f'{t}.html')
    print(f'Verifying tabs/{t}.html ({title})')
    if not os.path.exists(path):
        fail(f'{t}: file missing')
        continue
    with open(path, encoding='utf-8') as f:
        html = f.read()

    # 结构
    if not html.lstrip().startswith('<!DOCTYPE html>'):
        fail(f'{t}: missing <!DOCTYPE html>')
    else:
        ok(f'{t}: DOCTYPE')
    if not html.strip().endswith('</html>'):
        fail(f'{t}: must end with </html>')
    else:
        ok(f'{t}: ends with </html>')

    # div 平衡 (此前多次空白页根因)
    opens = len(re.findall(r'<div\b', html))
    closes = html.count('</div>')
    if opens != closes:
        fail(f'{t}: div mismatch — {opens} open vs {closes} close')
    else:
        ok(f'{t}: div balanced ({opens})')

    # 数据变量已内嵌
    for var in DATA_VARS[t]:
        if var in html:
            ok(f'{t}: {var} embedded')
            break
    else:
        fail(f'{t}: missing embedded data ({DATA_VARS[t]})')

    # 侧边栏导航存在 (lineage用独立布局，无sidebar)
    if t != 'lineage':
        nav_count = html.count('nav-link')
        if nav_count >= 3:
            ok(f'{t}: sidebar nav links ({nav_count})')
        else:
            fail(f'{t}: sidebar nav links missing or too few ({nav_count})')

    # 大小合理 (>10KB)
    if len(html) < 10000:
        fail(f'{t}: size {len(html):,} too small')
    else:
        ok(f'{t}: size {len(html):,} bytes')
# ─── 海云修行体系实证库门禁（源文档级）────────────────────────────
# 与世主妙严品门禁同理：作用于 Markdown 源文档 + YAML 实证库，非构建产物。
# 两道：①verify_haiyun_evidence.py 逐条回源（行号＋字串，信度与台账对账）
#       ②verify_haiyun_draft.py     草稿↔实证库编号一致、无伪断言回潮
# 反向验证（scripts/_verify_haiyun_reverse.py）以破坏性变异确认各项断言真能捕获
# （L109：首轮 6 项盲区——行号容差使偏移通过、下限过松使删条目通过、信度无值域、
#  否定性记录无下限——皆已修，门禁自身之缺陷亦须如实修正，不可迁就）。
_hai_gates = [('evidence', 'verify_haiyun_evidence.py'),
              ('draft', 'verify_haiyun_draft.py')]
for _tag, _fn in _hai_gates:
    _g = os.path.join(os.path.dirname(os.path.abspath(__file__)), _fn)
    if not os.path.exists(_g):
        fail('%s not found — 海云实证库门禁缺失' % _fn)
        continue
    _r = subprocess.run([sys.executable, _g], capture_output=True,
                        encoding='utf-8', errors='replace')
    _out = (_r.stdout or '')
    if _r.returncode != 0 or not _out.strip():
        for _l in [x for x in _out.splitlines() if x.strip()][-6:]:
            print('    ' + _l)
        fail('haiyun: %s 门禁失败（rc=%d）' % (_tag, _r.returncode))
    else:
        _line = [l for l in _out.splitlines() if 'ALL CHECKS PASSED' in l]
        _cnt = [l for l in _out.splitlines() if '条目：' in l]
        ok('haiyun %s: %s' % (_tag, (_cnt[0].strip() if _cnt else
                                     (_line[0].strip() if _line else 'ran'))))

_hai_rev = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        '_verify_haiyun_reverse.py')
if not os.path.exists(_hai_rev):
    print('  SKIP: _verify_haiyun_reverse.py not found')
else:
    _r3 = subprocess.run([sys.executable, _hai_rev], capture_output=True,
                         encoding='utf-8', errors='replace')
    _out3 = (_r3.stdout or '')
    if _r3.returncode != 0 or not _out3.strip():
        for _l in _out3.splitlines()[-8:]:
            print('    ' + _l)
        fail('haiyun: 反向验证未全数捕获（rc=%d）' % _r3.returncode)
    else:
        _last = [l for l in _out3.splitlines() if '反向验证' in l]
        ok('haiyun: %s' % (_last[-1].strip() if _last else '反向验证 ran'))

# ─── T1 比勘门禁（祖典原文级·L.109 立）────────────────────────────
# 〔分源〕T0 ＝ 法师原话库（haiyun_practice_system_evidence.yaml）
#         T1 ＝ 祖典引文库（t1_bikan_evidence.yaml）——**分源立册**，
#         二者不可互相顶替：T1 之引文**不得**充作法师原话。
# 三道：①t1_quote.py --check   27 条引文逐字回源（行号＋归一字位）
#       ②verify_t1_bikan.py    台账对账六项（计数／连号／字段／否定记录／结论／引用不悬空）
#       ③_verify_t1_reverse.py 破坏性变异反向验证（职责分离：指派应捕获之门禁）
_t1_gates = [('quote', ['t1_quote.py', '--check',
                        'data/research/t1_bikan_evidence.yaml']),
             ('bikan', ['verify_t1_bikan.py'])]
for _tag, _argv in _t1_gates:
    _g = os.path.join(os.path.dirname(os.path.abspath(__file__)), _argv[0])
    if not os.path.exists(_g):
        fail('%s not found — T1 比勘门禁缺失' % _argv[0])
        continue
    _r = subprocess.run([sys.executable, _g] + _argv[1:], capture_output=True,
                        encoding='utf-8', errors='replace')
    _out = (_r.stdout or '')
    # 〔防假绿〕非 ASCII 输出遇 locale 解码失败时 rc 仍为 0 而 stdout 为空
    if _r.returncode != 0 or not _out.strip():
        for _l in [x for x in _out.splitlines() if x.strip()][-6:]:
            print('    ' + _l)
        fail('t1: %s 门禁失败（rc=%d）' % (_tag, _r.returncode))
    else:
        _line = [l for l in _out.splitlines() if 'ALL CHECKS PASSED' in l]
        _cnt = [l for l in _out.splitlines() if '引文' in l and '失配' in l]
        ok('t1 %s: %s' % (_tag, (_cnt[-1].strip() if _cnt else
                                   (_line[-1].strip() if _line else 'ran'))))

_t1_rev = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '_verify_t1_reverse.py')
if not os.path.exists(_t1_rev):
    print('  SKIP: _verify_t1_reverse.py not found')
else:
    _r4 = subprocess.run([sys.executable, _t1_rev], capture_output=True,
                         encoding='utf-8', errors='replace')
    _out4 = (_r4.stdout or '')
    if _r4.returncode != 0 or not _out4.strip():
        for _l in _out4.splitlines()[-8:]:
            print('    ' + _l)
        fail('t1: 反向验证未全数捕获（rc=%d）' % _r4.returncode)
    else:
        _last4 = [l for l in _out4.splitlines() if '反向验证' in l]
        ok('t1: %s' % (_last4[-1].strip() if _last4 else '反向验证 ran'))

# ─── L.111《九九華嚴》OCR 立册门禁 ──────────────────────────────────────
# 【第四层·语料】T0 ＝ 法师原话（T0 一手栈 docs/huayanhai）
#         T1 ＝ 祖典引文｜本讲座 OCR 稿为**第四层之待校语料**——
#         寺方原始字幕已遗失、硬字幕影像还原、时间码 ±1s、含幻燈片文字，
#         故**不得**充逐字依据；立册与门禁即为此设。
# 两道：①verify_jj_lectures.py  七道（结构／实测对账／出处可点／校定诚实／
#         T0 限栈／否定记录／越界断言／月份自洽）
#       ②_verify_jj_reverse.py  八类破坏性变异（职责分离：异文件执行）
_jj_gate = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'verify_jj_lectures.py')
_jj_rev = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '_verify_jj_reverse.py')
for _tag, _p in (('门禁', _jj_gate), ('反向', _jj_rev)):
    if not os.path.exists(_p):
        fail('%s not found — 九九華嚴 OCR 立册门禁缺失' % os.path.basename(_p))
        continue
    _r5 = subprocess.run([sys.executable, _p], capture_output=True,
                         encoding='utf-8', errors='replace')
    _out5 = (_r5.stdout or '')
    # 〔防假绿〕stdout 空亦计失败（locale 解码失败时 rc 仍 0，见 L.105）
    if _r5.returncode != 0 or not _out5.strip():
        for _l in _out5.splitlines()[-8:]:
            print('    ' + _l)
        fail('jj: %s 失败（rc=%d）' % (_tag, _r5.returncode))
    else:
        _last5 = [l for l in _out5.splitlines()
                  if 'ALL CHECKS PASSED' in l or '反向验证' in l]
        ok('jj %s: %s' % (_tag, (_last5[-1].strip() if _last5 else 'ran')))

print()

# ── 独立文章页 (articles/<id>.html) ──
print('Verifying articles/ (standalone article pages)\n')
aidx = os.path.join(ARTICLES, 'index.html')
if not os.path.exists(aidx):
    fail('articles/index.html missing')
else:
    with open(aidx, encoding='utf-8') as f:
        idx = f.read()
    if '独立文章目录' not in idx:
        fail('articles/index: missing title')
    else:
        ok('articles/index: catalog title')
    hrefs = re.findall(r'href="([^"]+\.html)"', idx)
    art_files = {h for h in hrefs if not h.startswith('../')}
    ok(f'articles/index: links to {len(art_files)} article pages')
    missing = [h for h in art_files if not os.path.exists(os.path.join(ARTICLES, h))]
    if missing:
        fail(f'articles/index: broken hrefs {missing}')
    else:
        ok('articles/index: all hrefs resolve')

# ── 「最后更新」时间带：登记源 → 产物 一一对账 ──
# 不变量：① 页面上出现的每个「最后更新：」日期必能在 YAML 注册表找到同值（禁凭空日期）；
#         ② 注册表声明 updated_at 者产物必显；③ 未注册者产物时间带须为空（不得以构建时间冒充内容更新时间）；
#         ④ 日期须为 ISO YYYY-MM-DD。
import re as _re
import yaml as _yaml
_reg = _yaml.safe_load(open(os.path.join(ROOT, 'data', 'translation', 'standalone_articles.yaml'), encoding='utf-8')) or {}
_decl = {}
for _o in (_reg.get('others') or []):
    if _o.get('updated_at'):
        _decl[_o['id']] = str(_o['updated_at'])
_ts = _yaml.safe_load(open(os.path.join(ROOT, 'data', 'translation', 'topic_studies.yaml'), encoding='utf-8')) or {}
for _a in (_ts.get('articles') or []):
    if _a.get('id') and _a.get('updated_at'):
        _decl[_a['id']] = str(_a['updated_at'])
# L.491：五十三参子页为运行时程序汇编（不入 YAML others）——声明源＝rufajie_can_lib 生成清单
try:
    import sys as _sys
    _sys.path.insert(0, os.path.join(ROOT, 'web', 'demo', 'scripts'))
    import rufajie_can_lib as _rcl
    for _a in _rcl.load_articles(ROOT):
        if _a.get('updated_at'):
            _decl[_a['id']] = str(_a['updated_at'])
except Exception as _e:
    print('  (can pages updated_at 读取失败：%s)' % _e)
_badfmt = {k: v for k, v in _decl.items() if not _re.fullmatch(r'\d{4}-\d{2}-\d{2}', v)}
if _badfmt:
    fail(f'articles updated_at: 非 ISO 日期 {sorted(_badfmt)}')
else:
    ok(f'articles updated_at: {_len if False else len(_decl)} 条声明皆为 ISO YYYY-MM-DD')
_orph, _miss = [], []
for _id, _v in sorted(_decl.items()):
    _p = os.path.join(ARTICLES, _id + '.html')
    if not os.path.exists(_p):
        _miss.append(_id + '(page absent)')
        continue
    _h = open(_p, encoding='utf-8').read()
    _m = _re.search(r'<span class="art-updated">(.*?)</span>', _h, _re.S)
    _shown = (_m.group(1).strip() if _m else '')
    if _v not in _shown:
        _miss.append(f'{_id}(声明 {_v} / 产物 {_shown or "空"})')
for _obj in sorted(os.listdir(ARTICLES)):
    if not _obj.endswith('.html') or _obj == 'index.html':
        continue
    _id = _obj[:-5]
    if _id in _decl:
        continue
    _h = open(os.path.join(ARTICLES, _obj), encoding='utf-8').read()
    for _d in _re.findall(r'<span class="art-updated">([^<]*最后更新[^<]*)</span>', _h):
        if _d.strip():
            _orph.append(f'{_id}:{_d.strip()}')
if _orph:
    fail(f'articles updated_at: 未注册却显时间 {_orph}')
else:
    ok('articles updated_at: 无未注册而显时间者')
if _miss:
    fail(f'articles updated_at: 声明与产物不符 {_miss}')
else:
    ok(f'articles updated_at: {_len if False else len(_decl)} 条声明与产物一一对账')

for obj in sorted(os.listdir(ARTICLES)):
    if not obj.endswith('.html') or obj == 'index.html':
        continue
    _id_sk = obj[:-5]
    # 外部专项构建入口（yaml 中 skip_html: true）：build.py 不写同名 .html，
    # 由项目内其他脚本（如 scripts/build_jj_collation_page.py）自包含处理。
    # 本页必须存在且包含自身声明的 marker，但不必同享 build.py 内模的 ARTICLE /
    # PRACTICE_DATA / renderArticle 三签名——则属无意义的同构卡销。
    _skip_entry = next((o for o in (_reg.get('others') or []) if o.get('id') == _id_sk and o.get('skip_html')), None)
    if _skip_entry:
        _p_sk = os.path.join(ARTICLES, obj)
        if not os.path.exists(_p_sk):
            fail(f'articles/{obj}: skip_html 入口但页面缺失（外部构建脚本未跑或未入库）')
            continue
        _h_sk = open(_p_sk, encoding='utf-8').read()
        if not _h_sk.lstrip().startswith('<!DOCTYPE html') or not _h_sk.rstrip().endswith('</html>'):
            fail(f'articles/{obj}: skip_html 页面不属完整 HTML 开/收')
            continue
        if len(_h_sk) < 1024:
            fail(f'articles/{obj}: skip_html 页面体异常小 ({len(_h_sk)}B)')
            continue
        ok(f'articles/{obj}: skip_html 入口 (external builder·{os.path.getsize(_p_sk):,}B) — DOCTYPE/收尾/体量 OK')
        continue
    path = os.path.join(ARTICLES, obj)
    with open(path, encoding='utf-8') as f:
        html = f.read()
    checks = [
        ('DOCTYPE', html.lstrip().startswith('<!DOCTYPE html>')),
        ('ends </html>', html.strip().endswith('</html>')),
        ('ARTICLE embedded', 'var ARTICLE =' in html),
        # 独立文章页分两种形式：doc 驱动（内嵌 doc_md + renderArticle）或数据驱动
        # （内嵌 PRACTICE_DATA / GAP_DATA 数据源 + 自包含渲染脚本，正文单存于 YAML，
        #  如 chan-traces → renderChanTraces；avatamsaka-studies / panjiao → renderDynTopics；
        #  海云讲法全库 → renderWizLibrary）
        ('doc_md embedded', '"doc_md"' in html or 'var PRACTICE_DATA' in html or 'var GAP_DATA' in html),
        ('renderer inlined', 'function renderArticle' in html
            or 'function renderChanTraces' in html
            or 'function renderDynTopics' in html
            or 'function renderWizLibrary' in html),
        ('common.css', '../css/common.css' in html),
    ]
    bad = [c[0] for c in checks if not c[1]]
    if 'function renderArticle' in html and '// ARTICLE 已由 build.py 内嵌' in html:
        for label, token in (
            ('目录/引用锚点展开', 'function revealArticleTarget'),
            ('同页锚点点击处理', "root.addEventListener('click'"),
        ):
            if token not in html:
                bad.append(label)
        if not re.search(r"tag==='SVG'", html) or 'p.tagName.toUpperCase()' not in html:
            bad.append('祖师名深链未排除 SVG 文本')
        cjs_path = os.path.join(DEMO, 'js', 'common.js')
        cjs = open(cjs_path, encoding='utf-8').read() if os.path.exists(cjs_path) else ''
        if not re.search(r"n\.tagName\.toUpperCase\(\)\s*===\s*['\"]SVG['\"]", cjs):
            bad.append('共享术语标注未排除 SVG 文本')
    # 会众名号 EDA 页：数据与调用在页面内，渲染器本体在 js/common.js（外链共享），故分处检查。
    # 分源之要：经文事实（ARTICLE_ASSEMBLY）须与编辑性析构（ARTICLE_EDA）并存且页面明言之。
    if 'var ARTICLE_EDA' in html:
        eda_checks = [
            ('ARTICLE_ASSEMBLY (经文事实)', 'var ARTICLE_ASSEMBLY' in html),
            ('renderArticleEDA 调用', "renderArticleEDA('#article-eda" in html),
            ('edaGo 入口', 'function edaGo' in html),
            ('剖面节容器', 'id="article-eda"' in html),
        ]
        bad += [c[0] for c in eda_checks if not c[1]]
        # 渲染器要件（声明/群组/热力）落在外链 js/common.js
        cjs_path = os.path.join(DEMO, 'js', 'common.js')
        cjs = open(cjs_path, encoding='utf-8').read() if os.path.exists(cjs_path) else ''
        for label, token in (('renderArticleEDA 渲染器', 'function renderArticleEDA'),
                             ('方法与限度声明', '切分方法与限度'),
                             ('体例声明（编辑性析构）', '编辑性析构'),
                             ('群组纵深', '群组纵深'),
                             ('热力矩阵', '热力矩阵')):
            if token not in cjs:
                bad.append(f'js/common.js 缺 {label}')
        # 交互面板默认折叠壳（panel-fold）：数据科学/会众名号剖面/连环画·信息图须纳入可折叠 <details>，
        # 由 _foldShellHtml 生成，内容渲染入壳内 *-inner 容器；页首另设「全页折叠/展开」一对统管。
        pf_checks = [
            ('_foldShellHtml 折叠壳', "class=\"fold panel-fold\"" in cjs),
            ('EDA 折叠壳内渲染', "renderArticleEDA('#article-eda-inner')" in html),
            ('数据科学折叠壳内渲染', "_foldShellHtml('bi-report-inner'" in html),
            ('连环画折叠壳内渲染', "renderStoryComic('#story-comic-inner')" in html),
            ('全页折叠控件', 'function _installPageBar' in cjs or '_installPageBar' in cjs),
        ]
        bad += [c[0] for c in pf_checks if not c[1]]

    # 数据科学层：内嵌 ARTICLE_BI + article.js 内的 renderArticleBI。
    # schema 契约：校验「产物实际内嵌之 JSON」含渲染器所读之全部键路径——
    # 前端零硬编码，故键名笔误会静默渲染不出内容（而非报错），必以契约卡住。
    if 'var ARTICLE_BI' in html:
        bi_checks = [
            ('renderArticleBI 渲染器', 'function renderArticleBI' in html),
            ('biGo 入口', 'function biGo' in html),
            ('数据科学入口按钮', 'onclick="biGo()"' in html),
            ('数据科学节容器', 'id="bi-report"' in html),
        ]
        bad += [c[0] for c in bi_checks if not c[1]]
        # 锚定 </script>：数据科学层脚本仅一条赋值语句，故取「贪婪至最后一个 };」即全量 JSON
        # （不可用 };\n 或非贪婪 —— JSON 字符串值内可能含 `};` 之形）
        m = re.search(r'var ARTICLE_BI = (\{.*?\});</script>', html, re.S)
        if not m:
            bad.append('ARTICLE_BI JSON 无法定位')
        else:
            try:
                bi = json.loads(m.group(1))
            except Exception as e:
                bi = None
                bad.append(f'ARTICLE_BI JSON 解析失败({e.__class__.__name__})')
            if bi is not None:
                # (路径, 期望类型) —— 与 renderArticleBI 所读键一一对应
                contract = [
                    ('scorecard.items', list), ('funnel.track_names.stages', list),
                    ('funnel.track_tokens.stages', list), ('funnel.grades', dict),
                    ('funnel.conversion.tokens_per_name', (int, float)),
                    ('domain_landscape.rows', list), ('domain_landscape.concentration.hhi', (int, float)),
                    ('crosstab.groups', list), ('crosstab.domains', list), ('crosstab.matrix', list),
                    ('similarity.names', list), ('similarity.matrix', list),
                    ('clustering.clusters', list), ('clustering.curve', list),
                    ('pca.points', list), ('pca.explained', list),
                    ('pareto.series', list), ('network.top_pagerank', list),
                    ('network.truncation.n_used_edges', (int, float)),
                    ('ordinal.segments', list), ('ordinal.z', (int, float)),
                    ('quality.robustness', list), ('executive.findings', list),
                ]
                missing = []
                for path, typ in contract:
                    cur = bi
                    for k in path.split('.'):
                        if isinstance(cur, dict) and k in cur:
                            cur = cur[k]
                        else:
                            cur = None
                            break
                    if not isinstance(cur, typ) or (typ is list and not cur):
                        missing.append(path)
                if missing:
                    bad.append(f'ARTICLE_BI 契约缺键 {missing}')
                else:
                    ok(f'articles/{obj}: 数据科学 schema 契约 {len(contract)} 键路径齐备')
    if bad:
        fail(f'articles/{obj}: missing {", ".join(bad)}')
    else:
        ok(f'articles/{obj} ({len(html):,} bytes, all checks)')

# ── Tab 页内「独立文章页」入口条链接解析检查 ──
chip_errors = 0
for t in TABS:
    if t == 'lineage':
        continue
    with open(os.path.join(DEMO, 'tabs', f'{t}.html'), encoding='utf-8') as f:
        html = f.read()
    for href in re.findall(r'href="../articles/([^"]+\.html)"', html):
        if not os.path.exists(os.path.join(ARTICLES, href)):
            fail(f'tabs/{t}.html: chip href broken -> articles/{href}')
            chip_errors += 1
if chip_errors == 0:
    ok('tabs: all article-chip hrefs resolve')

# ── gap 侧栏「华严祖师 / 专题研究」→ 直接进入独立文章页 ──
gap_path = os.path.join(DEMO, 'tabs', 'gap.html')
with open(gap_path, encoding='utf-8') as f:
    gp_html = f.read()
gp_need = ['../articles/master-dushun.html', '../articles/master-zhiyan.html',
           '../articles/master-fazang.html', '../articles/master-chengguan.html',
           '../articles/master-zongmi.html', '../articles/master-litongxuan.html',
           '../articles/master-mengcan.html', '../articles/zhenwei.html']
gp_missing = [h for h in gp_need if h not in gp_html]
if gp_missing:
    fail(f'gap sidebar: missing direct article links {gp_missing}')
else:
    ok('gap sidebar: 8 article entries link straight to standalone pages')
if 'articlePageHref' not in gp_html:
    fail('gap: articlePageHref helper missing')
else:
    ok('gap: articlePageHref helper present')

print()

# ─── 构建产物 JS 语法校验（node --check）──────────────────────────────
# 说明：JS 语法错误不会令本脚本的字符串检查失败，却会使整份 common.js 不执行、
#       全站交互（含语言开关）失效，故须独立校验。node 缺失时跳过并如实标注。
print('Verifying built JavaScript syntax')
_js_dir = os.path.join(DEMO, 'js')
_js_files = sorted(f for f in os.listdir(_js_dir) if f.endswith('.js')) if os.path.isdir(_js_dir) else []
_node = shutil.which('node')
if not _node:
    print('  SKIP: node not found — JS syntax check skipped')
elif not _js_files:
    fail('js/: no built JavaScript files found')
else:
    for _f in _js_files:
        _p = os.path.join(_js_dir, _f)
        _r = subprocess.run([_node, '--check', _p], capture_output=True, text=True)
        if _r.returncode != 0:
            _msg = (_r.stderr or '').strip().splitlines()
            fail(f'js/{_f}: syntax error — {_msg[0] if _msg else "parse failed"}')
        else:
            ok(f'js/{_f}: syntax OK')

    # 数据科学层渲染器冒烟测试（node）：renderArticleBI 纯拼字符串、不触 DOM，故可在 node 中实跑。
    # 仅 --check 语法不足以证其可运行 —— 键名笔误、类型误判皆为静默失败（渲染不出内容而不报错）。
    _smoke = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_bi_render.js')
    if not _node:
        print('  SKIP: node not found — data-science render smoke test skipped')
    elif not os.path.exists(_smoke):
        print('  SKIP: verify_bi_render.js not found')
    else:
        for _t in sorted(os.listdir(ARTICLES)):
            if not _t.endswith('.html') or _t == 'index.html':
                continue
            _p = os.path.join(ARTICLES, _t)
            if 'var ARTICLE_BI' not in open(_p, encoding='utf-8').read():
                continue
            _r = subprocess.run([_node, _smoke, _p], capture_output=True, text=True)
            if _r.returncode != 0:
                fail(f'articles/{_t}: data-science render — {(_r.stderr or "").strip().splitlines()[-1]}')
            else:
                ok(f'articles/{_t}: data-science render — {(_r.stdout or "").strip()}')

    # 连环画·分镜信息图门禁（node）：renderStoryComic 触 DOM，故以最小 DOM 桩**实跑**内联
    # 之 story_comic.js，校验静态版面诸不变量（分幕/格号连续/逐格回源出处/〔编辑判断〕在场/
    # 拍点出处在场/信息图 SVG 在场/无 undefined·NaN），并据 meta.expected 对账幕数与格数。
    # 本机无真机浏览器（CDP 拒连），故以此静态门禁＋反向验证证其「渲染得对」，而非仅证语法。
    _nsmoke = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'verify_story_comic_render.js')
    if not _node:
        print('  SKIP: node not found — story-comic render gate skipped')
    elif not os.path.exists(_nsmoke):
        print('  SKIP: verify_story_comic_render.js not found')
    else:
        for _t in sorted(os.listdir(ARTICLES)):
            if not _t.endswith('.html') or _t == 'index.html':
                continue
            _p = os.path.join(ARTICLES, _t)
            _src = open(_p, encoding='utf-8').read()
            if 'var MIAOYAN_NARR' not in _src and 'var MIAOYAN_SB' not in _src:
                continue
            _r = subprocess.run([_node, _nsmoke, _p], capture_output=True,
                                encoding='utf-8', errors='replace')
            if _r.returncode != 0 or not (_r.stdout or '').strip():
                # stdout 空亦计失败：非 ASCII 输出遇 locale 解码失败时 rc 仍为 0，
                # 若只验 rc 会出现「显示 OK 而无任何证据」的假绿。
                _msg = (_r.stderr or _r.stdout or 'no output (rc=%d)' % _r.returncode)
                fail(f'articles/{_t}: story-comic render — {_msg.strip().splitlines()[-1]}')
            else:
                ok(f'articles/{_t}: story-comic render — {(_r.stdout or "").strip()}')

        # 反向验证（破坏性变异，职责分离于异文件执行）：16 条变异须如期 FAIL，
        # 两正本须先通过——正本不过则反向无意义；变异空操作/只改 JSON 语法者计 FAIL 不计通过。
        _screv = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '_verify_story_comic_reverse.py')
        if os.path.exists(_screv):
            _rr = subprocess.run([sys.executable, _screv], capture_output=True,
                                 text=True, encoding='utf-8', errors='replace')
            _rtail = (_rr.stdout or '').strip().splitlines()
            if _rr.returncode != 0:
                fail('story-comic reverse — ' + (_rtail[-1].strip() if _rtail else 'no output'))
            else:
                ok('story-comic reverse — ' + (_rtail[-1].strip() if _rtail else 'done'))
        else:
            print('  SKIP: _verify_story_comic_reverse.py not found')

    # 要点导览门禁（node）：MiaoyanKeypoints 触 DOM/Canvas，故以最小 DOM+Canvas 桩实跑。
    # 与叙事门禁分工：那一路证曼荼罗六环，此一路证 8 要点之内挂正文（#article-kp）——
    # 故须先证 markdown 未吞占位（正文内挂载之前提），再证数据不变量（要点号连续/四层
    # 注册/point_at 落在单位圆上/判断者必附 judgment_zh/引文逐字见于 T279），末驱控件。
    # 皆以页面内联之源码/数据为准；改桩只会「测不到东西」。
    _ksmoke = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'verify_keypoints_render.js')
    _common_js = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                              'web', 'demo', 'js', 'common.js')
    _cbeta_t279 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                               'data', 'references', 'cbeta', 'T10n0279.xml')
    if not _node:
        print('  SKIP: node not found — keypoints render gate skipped')
    elif not os.path.exists(_ksmoke):
        print('  SKIP: verify_keypoints_render.js not found')
    else:
        for _t in sorted(os.listdir(ARTICLES)):
            if not _t.endswith('.html') or _t == 'index.html':
                continue
            _p = os.path.join(ARTICLES, _t)
            if 'var MIAOYAN_KP' not in open(_p, encoding='utf-8').read():
                continue
            _r = subprocess.run([_node, _ksmoke, _p, _common_js, _cbeta_t279],
                                capture_output=True, encoding='utf-8', errors='replace')
            if _r.returncode != 0 or not (_r.stdout or '').strip():
                _msg = (_r.stderr or _r.stdout or 'no output (rc=%d)' % _r.returncode)
                fail(f'articles/{_t}: keypoints render — {_msg.strip().splitlines()[-1]}')
            else:
                ok(f'articles/{_t}: keypoints render — {(_r.stdout or "").strip()}')

    # 会众全景流程门禁（node）：MiaoyanFlow 触 DOM，故以最小 DOM 桩实跑。与要点/叙事门禁分工：
    # 此一路证「详版全景流程图」之不损——四十类之类名/上首/全成员名号/本愿原文，
    # 既须逐字见于渲染产物（折叠亦在 DOM），亦须逐字见于 CBETA T10n0279（回源）；
    # 末驱检索/展开/折叠/跳转/目录诸控件。
    _fsmoke = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'verify_flow_render.js')
    if not _node:
        print('  SKIP: node not found — flow render gate skipped')
    elif not os.path.exists(_fsmoke):
        print('  SKIP: verify_flow_render.js not found')
    else:
        for _t in sorted(os.listdir(ARTICLES)):
            if not _t.endswith('.html') or _t == 'index.html':
                continue
            _p = os.path.join(ARTICLES, _t)
            _c = open(_p, encoding='utf-8').read()
            if 'var ARTICLE_ASSEMBLY' not in _c or 'function renderMiaoyanFlow' not in _c:
                continue
            _r = subprocess.run([_node, _fsmoke, _p, _common_js, _cbeta_t279],
                                capture_output=True, encoding='utf-8', errors='replace')
            if _r.returncode != 0 or not (_r.stdout or '').strip():
                _msg = (_r.stderr or _r.stdout or 'no output (rc=%d)' % _r.returncode)
                fail(f'articles/{_t}: flow render — {_msg.strip().splitlines()[-1]}')
            else:
                ok(f'articles/{_t}: flow render — {(_r.stdout or "").strip()}')

# 数据科学层（四视角）门禁（node，数据驱动）：遍历含 var ARTICLE_DS 之文章页，
# 自构建产物抽内嵌 ARTICLE_DS（验集成），再以最小 DOM 桩加载 web/demo/src/data_science.js，
# 实跑 renderDataScience；校验四视角节俱在、输出无 undefined/NaN，并核数据不变量
# （形分派：Burnside／普查；过滤 β1 恒等；H0 条数与连通、限维与全枚举之别）。
_dssmoke = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'verify_data_science_render.js')
if not _node:
    print('  SKIP: node not found — data-science render gate skipped')
elif not os.path.exists(_dssmoke):
    print('  SKIP: verify_data_science_render.js not found')
else:
    for _t in sorted(os.listdir(ARTICLES)):
        if not _t.endswith('.html') or _t == 'index.html':
            continue
        _p = os.path.join(ARTICLES, _t)
        if 'var ARTICLE_DS' not in open(_p, encoding='utf-8').read():
            continue
        _r = subprocess.run([_node, _dssmoke, _p],
                            capture_output=True, encoding='utf-8', errors='replace')
        if _r.returncode != 0 or not (_r.stdout or '').strip():
            _msg = (_r.stderr or _r.stdout or 'no output (rc=%d)' % _r.returncode)
            fail(f'articles/{_t}: data-science render — {_msg.strip().splitlines()[-1]}')
        else:
            ok(f'articles/{_t}: data-science render — {(_r.stdout or "").strip()}')

    # 反向验证（破坏性变异，职责分离于异文件执行）
    _dsrev = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          '_verify_data_science_reverse.py')
    if os.path.exists(_dsrev):
        _rr = subprocess.run([sys.executable, _dsrev], capture_output=True,
                             text=True, encoding='utf-8', errors='replace')
        _rtail = (_rr.stdout or '').strip().splitlines()
        if _rr.returncode != 0:
            fail('data-science reverse — ' + (_rtail[-1].strip() if _rtail else 'no output'))
        else:
            ok('data-science reverse — ' + (_rtail[-1].strip() if _rtail else 'done'))

# ─── 世主妙严品专书门禁（源文档级）────────────────────────────────────
# 前述诸门禁皆作用于**构建产物**（页面/JS）。本门禁作用于**Markdown 源文档**
# 《华严经细读_第一部_世主妙严品.md》之学术正确性：实测口径、旧数回潮、引文回源
# （含海云讲记逐字）、来源声明自洽。凡经此门禁，故其成果不因重建而失效。
# 内含反向验证（scripts/_verify_shizhu_reverse.py）：以破坏性变异确认各断言真能捕获，
# 否则「全绿」不足为凭（L106 已立之原则）。
_shizhu = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_shizhu.py')
_shizhu_rev = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           '_verify_shizhu_reverse.py')
if not os.path.exists(_shizhu):
    fail('verify_shizhu.py not found — 世主妙严品专书门禁缺失')
else:
    _r = subprocess.run([sys.executable, _shizhu], capture_output=True,
                        encoding='utf-8', errors='replace')
    _tail = [l for l in (_r.stdout or '').splitlines() if l.strip()][-6:]
    if _r.returncode != 0 or not (_r.stdout or '').strip():
        for _l in _tail:
            print('    ' + _l)
        fail('shizhu: 专书门禁失败（rc=%d）' % _r.returncode)
    else:
        _line = [l for l in (_r.stdout or '').splitlines() if 'ALL CHECKS PASSED' in l]
        ok('shizhu: 专书门禁 — %s' % (_line[0].strip() if _line else 'ran'))
    if os.path.exists(_shizhu_rev):
        _r2 = subprocess.run([sys.executable, _shizhu_rev], capture_output=True,
                             encoding='utf-8', errors='replace')
        _last = [l for l in (_r2.stdout or '').splitlines() if '反向验证' in l]
        if _r2.returncode != 0 or not (_r2.stdout or '').strip():
            for _l in (_r2.stdout or '').splitlines()[-6:]:
                print('    ' + _l)
            fail('shizhu: 反向验证未全数捕获（rc=%d）' % _r2.returncode)
        else:
            ok('shizhu: 反向验证 — %s' % (_last[-1].strip() if _last else 'ran'))
    else:
        print('  SKIP: _verify_shizhu_reverse.py not found')

# ─── 如来现相品专书门禁（源文档级）────────────────────────────────────
# 同 shizhu 之门禁模式，作用于《华严经细读_第二部_如来现相品.md》：实测口径
# （本品＝卷第六一卷 8,119 字／208 句／解脫門 0 见）、旧数回潮、§6.1 三译对读
# 引文回源（繁简 T2S ＋ 部首 RAD 归一）、来源自洽、事实契约。含反向验证
# （scripts/_verify_ru_lai_reverse.py）。
_rulai = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_ru_lai.py')
_rulai_rev = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          '_verify_ru_lai_reverse.py')
if not os.path.exists(_rulai):
    fail('verify_ru_lai.py not found — 如来现相品专书门禁缺失')
else:
    _r = subprocess.run([sys.executable, _rulai], capture_output=True,
                        encoding='utf-8', errors='replace')
    _tail = [l for l in (_r.stdout or '').splitlines() if l.strip()][-6:]
    if _r.returncode != 0 or not (_r.stdout or '').strip():
        for _l in _tail:
            print('    ' + _l)
        fail('ru-lai: 专书门禁失败（rc=%d）' % _r.returncode)
    else:
        _line = [l for l in (_r.stdout or '').splitlines() if 'ALL CHECKS PASSED' in l]
        ok('ru-lai: 专书门禁 — %s' % (_line[0].strip() if _line else 'ran'))
    if os.path.exists(_rulai_rev):
        _r2 = subprocess.run([sys.executable, _rulai_rev], capture_output=True,
                             encoding='utf-8', errors='replace')
        _last = [l for l in (_r2.stdout or '').splitlines() if '反向验证' in l]
        if _r2.returncode != 0 or not (_r2.stdout or '').strip():
            for _l in (_r2.stdout or '').splitlines()[-6:]:
                print('    ' + _l)
            fail('ru-lai: 反向验证未全数捕获（rc=%d）' % _r2.returncode)
        else:
            ok('ru-lai: 反向验证 — %s' % (_last[-1].strip() if _last else 'ran'))
    else:
        print('  SKIP: _verify_ru_lai_reverse.py not found')

print()

print('=' * 40)
if errors == 0:
    print('✅ ALL CHECKS PASSED')
    sys.exit(0)
else:
    print(f'❌ {errors} ERROR(S) FOUND')
    sys.exit(1)
