# -*- coding: utf-8 -*-
"""Fetch Zhuangzi source texts from zh.wikisource.org via Special:Export.

Wikisource is a *digital surrogate* only; the article cites the underlying
editions (郭象注成玄英疏本、四庫本、船山遺書本 etc.) and records the surrogate
URL, revid and access date in manifest.json.
"""
import sys
import os
import re
import json
import time
import datetime
import requests
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')

PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zhuangzi-research/0.1 (low-rate manual research; contact: repo owner)'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
NS = '{http://www.mediawiki.org/xml/export-0.11/}'

PAGES = [
    # 白文三十三篇（底本層，A 級）
    ('zz_01_xiaoyao', '莊子/逍遙遊'),
    ('zz_02_qiwu', '莊子/齊物論'),
    ('zz_03_yangsheng', '莊子/養生主'),
    ('zz_04_renjianshi', '莊子/人間世'),
    ('zz_05_dechongfu', '莊子/德充符'),
    ('zz_06_dazongshi', '莊子/大宗師'),
    ('zz_07_yingdiwang', '莊子/應帝王'),
    ('zz_08_pianmu', '莊子/駢拇'),
    ('zz_09_mati', '莊子/馬蹄'),
    ('zz_10_quqie', '莊子/胠篋'),
    ('zz_11_zaiyou', '莊子/在宥'),
    ('zz_12_tiandi', '莊子/天地'),
    ('zz_13_tiandao', '莊子/天道'),
    ('zz_14_tianyun', '莊子/天運'),
    ('zz_15_keyi', '莊子/刻意'),
    ('zz_16_shanxing', '莊子/繕性'),
    ('zz_17_qiushui', '莊子/秋水'),
    ('zz_18_zhile', '莊子/至樂'),
    ('zz_19_dasheng', '莊子/達生'),
    ('zz_20_shanmu', '莊子/山木'),
    ('zz_21_tianzifang', '莊子/田子方'),
    ('zz_22_zhibeiyou', '莊子/知北遊'),
    ('zz_23_gengsangchu', '莊子/庚桑楚'),
    ('zz_24_xuwugui', '莊子/徐無鬼'),
    ('zz_25_zeyang', '莊子/則陽'),
    ('zz_26_waiwu', '莊子/外物'),
    ('zz_27_yuyan', '莊子/寓言'),
    ('zz_28_rangwang', '莊子/讓王'),
    ('zz_29_daozhi', '莊子/盜跖'),
    ('zz_30_shuojian', '莊子/說劍'),
    ('zz_31_yufu', '莊子/漁父'),
    ('zz_32_lieyukou', '莊子/列禦寇'),
    ('zz_33_tianxia', '莊子/天下'),
    # 郭象注成玄英疏（詮釋層，B 級）
    ('nanzhua_zhushu_toc', '南華真經註疏'),
    ('nanzhua_zhushu_01', '南華真經註疏/卷一'),
    ('nanzhua_zhushu_02', '南華真經註疏/卷二'),
    ('nanzhua_zhushu_03', '南華真經註疏/卷三'),
    ('nanzhua_zhushu_04', '南華真經註疏/卷四'),
    ('nanzhua_zhushu_06', '南華真經註疏/卷六'),
    ('nanzhua_zhushu_07', '南華真經註疏/卷七'),
    ('nanzhua_zhushu_15', '南華真經註疏/卷十五'),
    ('nanzhua_zhushu_17', '南華真經註疏/卷十七'),
    ('nanzhua_zhushu_19', '南華真經註疏/卷十九'),
    ('nanzhua_zhushu_20', '南華真經註疏/卷二十'),
    ('nanzhua_zhushu_25', '南華真經註疏/卷二十五'),
    ('nanzhua_zhushu_30', '南華真經註疏/卷三十'),
    ('nanzhua_zhushu_35', '南華真經註疏/卷三十五'),
    ('nanzhua_zhushu_05', '南華真經註疏/卷五'),
    ('nanzhua_zhushu_08', '南華真經註疏/卷八'),
    ('nanzhua_zhushu_09', '南華真經註疏/卷九'),
    ('nanzhua_zhushu_10', '南華真經註疏/卷十'),
    ('nanzhua_zhushu_11', '南華真經註疏/卷十一'),
    ('nanzhua_zhushu_12', '南華真經註疏/卷十二'),
    ('nanzhua_zhushu_13', '南華真經註疏/卷十三'),
    ('nanzhua_zhushu_14', '南華真經註疏/卷十四'),
    ('nanzhua_zhushu_16', '南華真經註疏/卷十六'),
    ('nanzhua_zhushu_18', '南華真經註疏/卷十八'),
    ('nanzhua_zhushu_21', '南華真經註疏/卷二十一'),
    ('nanzhua_zhushu_22', '南華真經註疏/卷二十二'),
    ('nanzhua_zhushu_23', '南華真經註疏/卷二十三'),
    ('nanzhua_zhushu_24', '南華真經註疏/卷二十四'),
    ('nanzhua_zhushu_26', '南華真經註疏/卷二十六'),
    ('nanzhua_zhushu_27', '南華真經註疏/卷二十七'),
    ('nanzhua_zhushu_28', '南華真經註疏/卷二十八'),
    ('nanzhua_zhushu_29', '南華真經註疏/卷二十九'),
    ('nanzhua_zhushu_31', '南華真經註疏/卷三十一'),
    ('nanzhua_zhushu_32', '南華真經註疏/卷三十二'),
    ('nanzhua_zhushu_33', '南華真經註疏/卷三十三'),
    ('nanzhua_zhushu_34', '南華真經註疏/卷三十四'),
    # 清人集釋／集解（通行點校底本層，B 級）
    ('zhuangzi_jishi', '莊子集釋'),
    ('zhuangzi_jijie', '莊子集解'),
    # 序跋與後世注家（詮釋層，B 級）
    ('guoxiang_xu', '莊子注序'),
    ('chengxuanying_xu', '南華真經疏序'),
    ('zhuangzi_yi_siku', '莊子翼 (四庫全書本)'),
    ('zhuangzi_yi_quewu', '莊子翼 (四庫全書本)/闕誤'),
    ('zhuangzi_kouyi_01', '莊子口義 (四庫全書本)/卷01'),
    ('nanhua_kouyi', '南華真經口義'),
    ('zhuangzi_jiegu', '莊子解故'),
    ('zhuangzi_zhangyi_xu', '莊子章義序'),
    ('hanshan_neipian_01', '莊子內篇註/卷一'),
    ('chuanshan_jie', '莊子解'),
    ('chuanshan_tong', '船山遺書/莊子通'),
    # 史傳、目錄、學術史（C 級脈絡）
    ('shiji_063', '史記 (維基文庫點校本)/卷063'),
    ('hanshu_030', '漢書/卷030'),
    ('suishu_34', '隋書 (四庫全書本)/卷34'),
    ('xintangshu_059', '新唐書/卷059'),
    ('songshi_205', '宋史/卷205'),
    ('tongzhi_067', '通志 (四庫全書本)/卷067'),
    # 評論與接受史
    ('xunzi_jiebi', '荀子/解蔽篇'),
    ('huainanzi_yaolue', '淮南子/要略'),
    ('shishuo_wenxue', '世說新語/文學'),
    ('ruanji_daren', '大人先生傳'),
    ('zhuzi_yulei_125', '朱子語類/125'),
    ('tanghuiyao_050', '唐會要/卷050'),
    ('jiutangshu_009', '舊唐書/卷9'),
    ('songshi_021', '宋史/卷021'),
    ('songshi_022', '宋史/卷022'),
    ('lisshi_zhenxian_6', '歷世真仙體道通鑑/6'),
]

DROP_NAMED = {
    'SK notes', 'SKchar', 'SKQS header', 'SKQS', 'Header', 'versions',
    'PD-old', 'YL', 'wikipedia', 'wikisource', 'commons',
    'header', 'header2', '專用', 'Inuse', 'inuse',
}


def clean(wt):
    """Wikitext -> plain text (content-bearing templates preserved)."""
    t = wt
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'-\{(?:H|T)\|[^}]*\}-', '', t)
    t = re.sub(r'-\{([^{}|]*)\}-', r'\1', t)

    def _tmpl(m):
        body = m.group(1)
        if '\n' in body:
            return ''
        name, sep, rest = body.partition('|')
        name = name.strip()
        if name in DROP_NAMED:
            return ''
        if not sep:
            return ''
        if name in ('另', '另2'):
            return rest.split('|')[0]
        parts = [p for p in rest.split('|') if p.strip()]
        return parts[-1] if parts else ''

    for _ in range(5):
        new = re.sub(r'\{\{([^{}]*)\}\}', _tmpl, t)
        if new == t:
            break
        t = new
    t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r"'''?", '', t)
    t = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'\[\[([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'^[*:#]+', '', t, flags=re.M)
    t = re.sub(r'〔\d+〕', '', t)
    t = re.sub(r'#\d+', '', t)
    t = t.replace('&nbsp;', ' ')
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t


def reclean():
    mpath = os.path.join(HERE, 'manifest.json')
    manifest = json.load(open(mpath, encoding='utf-8'))
    for key in sorted(manifest):
        wp = os.path.join(OUT, key + '.wiki.txt')
        if not os.path.exists(wp):
            print('SKIP', key)
            continue
        ct = clean(open(wp, encoding='utf-8').read())
        open(os.path.join(OUT, key + '.txt'), 'w', encoding='utf-8', newline='\n').write(ct)
        manifest[key]['chars'] = len(ct)
        print('RECLEAN %-22s %7d chars' % (key, len(ct)))
    json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('recleaned', len(manifest))


def export_batch(sess, titles):
    for attempt in range(4):
        try:
            r = sess.post('https://zh.wikisource.org/wiki/Special:Export',
                          data={'pages': '\n'.join(titles), 'curonly': '1'}, timeout=300)
            if r.status_code == 200 and r.text.lstrip().startswith('<'):
                return r.text
            print('  status=%s attempt=%d' % (r.status_code, attempt))
        except Exception as e:
            print('  err %s' % e)
        time.sleep(20 * (attempt + 1))
    return None


def main():
    if '--reclean' in sys.argv:
        reclean()
        return
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(HERE, 'manifest.json')
    manifest = json.load(open(mpath, encoding='utf-8')) if os.path.exists(mpath) else {}
    todo = [(k, t) for k, t in PAGES if k not in manifest]
    print('todo:', len(todo))
    sess = requests.Session()
    sess.proxies.update(PROXY)
    sess.headers.update({'User-Agent': UA})
    for i in range(0, len(todo), 6):
        batch = todo[i:i + 6]
        txt = export_batch(sess, [t for _, t in batch])
        if txt is None:
            print('BATCH FAIL %d' % i)
            continue
        root = ET.fromstring(txt)
        got = {}
        for p in root.findall(NS + 'page'):
            title = p.findtext(NS + 'title')
            node = p.find('.//' + NS + 'text')
            rev = p.findtext(NS + 'revision/' + NS + 'id')
            got[title] = (node.text if node is not None and node.text else '', rev)
        for key, title in batch:
            if title not in got:
                print('MISS %-22s %s' % (key, title))
                continue
            wt, rev = got[title]
            if not wt:
                print('EMPTY %-21s %s' % (key, title))
                continue
            ct = clean(wt)
            open(os.path.join(OUT, key + '.wiki.txt'), 'w', encoding='utf-8').write(wt)
            open(os.path.join(OUT, key + '.txt'), 'w', encoding='utf-8', newline='\n').write(ct)
            manifest[key] = {
                'title': title,
                'url': 'https://zh.wikisource.org/wiki/' + requests.utils.quote(title.replace(' ', '_')),
                'revid': rev,
                'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
                'chars': len(ct),
            }
            print('OK  %-22s %-30s %6d chars' % (key, title, len(ct)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(4)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
