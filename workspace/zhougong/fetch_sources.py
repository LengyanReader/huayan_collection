# -*- coding: utf-8 -*-
"""Fetch primary-source digital surrogates for the Duke of Zhou article."""
import datetime
import hashlib
import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET

import requests
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(HERE, 'sources')
NS = '{http://www.mediawiki.org/xml/export-0.11/}'
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zhougong-research/0.1 (low-rate manual research; contact: repo owner)'

PAGES = [
    ('shangshu_jinteng', '尚書/金縢', 'B', '傳世今文《尚書》篇目；涉及武王疾病、周公祈禱與成王啟匱的敘事，敘事層次另議。'),
    ('shangshu_dagao', '尚書/大誥', 'B', '傳世今文《尚書》篇目；涉及周公東征前訓誥，發言與敘事主體須依原文分辨。'),
    ('shangshu_kanggao', '尚書/康誥', 'B', '傳世今文《尚書》篇目；涉及康叔封國與治國訓誥。'),
    ('shangshu_jiugao', '尚書/酒誥', 'B', '傳世今文《尚書》篇目；涉及戒酒與職事規範。'),
    ('shangshu_zicai', '尚書/梓材', 'B', '傳世今文《尚書》篇目；成書與說話主體有爭議。'),
    ('shangshu_shaogao', '尚書/召誥', 'B', '傳世今文《尚書》篇目；涉及營洛與召公訓誥。'),
    ('shangshu_luogao', '尚書/洛誥', 'B', '傳世今文《尚書》篇目；涉及周公還政、成王與周公對話。'),
    ('shangshu_duoshi', '尚書/多士', 'B', '傳世今文《尚書》篇目；涉及殷遺民與成周治理。'),
    ('shangshu_duofang', '尚書/多方', 'B', '傳世今文《尚書》篇目；涉及多方治理與天命論述。'),
    ('shangshu_wuyi', '尚書/無逸', 'B', '傳世今文《尚書》篇目；周公勸戒成王，涉及勤政與憂患意識。'),
    ('shangshu_junshi', '尚書/君奭', 'B', '傳世今文《尚書》篇目；涉及周公與召公輔政。'),
    ('shangshu_lizheng', '尚書/立政', 'B', '傳世今文《尚書》篇目；涉及任官與行政。'),
    ('shangshu_guming', '尚書/顧命', 'B', '傳世今文《尚書》篇目；提供成王晚年與康王繼承的文本背景。'),
    ('shijing_pofu', '詩經/破斧', 'B', '傳世《詩經》篇目；毛序稱美周公東征，詩本文與序文分層。'),
    ('shijing_dongshan', '詩經/東山', 'B', '傳世《詩經》篇目；毛序稱周公東征，詩本文與序文分層。'),
    ('shijing_bigong', '詩經/閟宮', 'B', '傳世《詩經》篇目；魯國頌詩中的周公形象，屬後世子孫追述。'),
    ('yizhoushu', '逸周書', 'B', '傳世《逸周書》數字代本；各篇年代、編纂與史料層次不一，不假定全部同期。'),
    ('yizhoushu_j4', '逸周書/卷四', 'B', '《逸周書》卷四數字代本；含〈克殷〉〈大聚〉〈世俘〉等篇，記事性質與年代待辨。'),
    ('yizhoushu_j5', '逸周書/卷五', 'B', '《逸周書》卷五數字代本；含〈度邑〉〈作雒〉〈皇門〉〈大戒〉等篇，史料層次待辨。'),
    ('yizhoushu_j6', '逸周書/卷六', 'B', '《逸周書》卷六數字代本；含〈明堂〉〈嘗麥〉〈本典〉等篇，禮制敘述層次待辨。'),
    ('yizhoushu_j7', '逸周書/卷七', 'B', '《逸周書》卷七數字代本；含〈官人〉〈王會〉等篇，成篇層次待辨。'),
    ('zhouli', '周禮', 'B', '傳世禮書數字代本；作者、成書與制度原型均有爭議，不直接等同周公親撰。'),
    ('zhouli_taiguan', '周禮/天官冢宰', 'B', '《周禮·天官冢宰》數字代本；職官體系，不直接等同周公親撰。'),
    ('zhouli_chunguan', '周禮/春官宗伯', 'B', '《周禮·春官宗伯》數字代本；禮樂職官體系，不直接等同周公親撰。'),
    ('zhouli_dongguan', '周禮/冬官考工記', 'B', '《周禮·冬官考工記》數字代本；工藝制度，成書層次另議。'),
    ('liji_mingtangwei', '禮記/明堂位', 'B', '傳世《禮記》篇目；漢代禮書中的周公攝政與明堂敘述，非同期檔案。'),
    ('liji_wangzhi', '禮記/王制', 'B', '傳世《禮記》篇目；制度理想與後世建構須分層。'),
    ('liji_liyun', '禮記/禮運', 'B', '傳世《禮記》篇目；大同小康敘述屬後世禮學文本。'),
    ('liji_wenwangshichen', '禮記/文王世子', 'B', '傳世《禮記》篇目；世子教育與成王幼弱背景，篇目層次待辨。'),
    ('liji_zengziwen', '禮記/曾子問', 'B', '傳世《禮記》篇目；禮制問答中的周公形象，敘事與制度層次待辨。'),
    ('liji_dachuan', '禮記/大傳', 'B', '傳世《禮記》篇目；宗法與服制敘述，不直接等同周初實錄。'),
    ('liji_jiaotesheng', '禮記/郊特牲', 'B', '傳世《禮記》篇目；祭禮敘述與後世禮學解釋。'),
    ('mengzi_gongsunchou_xia', '孟子/公孫丑下', 'B', '傳世《孟子》篇目；涉及周公與管叔、舜與象的歷史論述。'),
    ('xunzi_ruxiao', '荀子/儒效篇', 'B', '傳世《荀子·儒效》數字代本；周公「大儒之效」的戰國後期詮釋。'),
    ('xunzi_jundao', '荀子/君道篇', 'B', '傳世《荀子·君道》數字代本；論君臣與治道。'),
    ('zuozhuan_wengong', '春秋左氏傳/文公', 'B', '傳世《左傳》文公諸年；提供春秋時期對周公與禮樂的追溯。'),
    ('zuozhuan_xuangong', '春秋左氏傳/宣公', 'B', '傳世《左傳》宣公諸年數字代本；可核對宣公十八年記事，但不含太史克論禮段。'),
    ('guoyu_zhouyu', '國語/卷01', 'B', '傳世《國語·周語上》數字代本；提供春秋時期政治與禮制敘述。'),
    ('shiji_zhoubenji', '史記 (維基文庫點校本)/卷004', 'B', '《史記·周本紀》數字點校本；漢代史家對周初史的整合。'),
    ('shiji_luzhougong_shijia', '史記 (維基文庫點校本)/卷033', 'B', '《史記·魯周公世家》數字點校本；周公生平敘事的主要傳世來源。'),
    ('yuandao', '原道', 'C', '韓愈《原道》數字代本；唐代儒學道統敘述，非周初史料。'),
    ('fengjianlun', '柳河東全集/卷03', 'C', '柳宗元《封建論》所在卷數字代本；唐代制度史論，非周初實錄。'),
    ('chuanxilu_shang', '傳習錄/卷上', 'C', '王陽明《傳習錄》卷上數字代本；明代哲學問答中的周公形象。'),
    ('zhuziyulei_087', '朱子語類/087', 'C', '《朱子語類》卷八十七數字代本；宋代經學討論中的周公與禮制。'),
    ('zhuziyulei_090', '朱子語類/090', 'C', '《朱子語類》卷九十數字代本；宋代禮學討論，非周初實錄。'),
]


def clean(wt):
    t = wt
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    for _ in range(4):
        t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r"'''?", '', t)
    t = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'\[\[([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'^[*:#]+', '', t, flags=re.M)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.replace('&nbsp;', ' ')


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def session():
    s = requests.Session()
    s.proxies.update(PROXY)
    s.headers.update({'User-Agent': UA})
    return s


def append_note(item, note):
    text = item.get('edition_note', '')
    while note in text:
        text = text.replace(note, '').strip()
    item['edition_note'] = ((text + ' ') if text else '') + note


def postprocess(manifest):
    if 'fengjianlun' in manifest:
        manifest['fengjianlun']['usable_for_quotes'] = False
        append_note(manifest['fengjianlun'], '本頁僅存《封建論》等篇目，無正文，不作引文來源。')
    if 'zuozhuan_xuangong' in manifest:
        append_note(manifest['zuozhuan_xuangong'], '已核至宣公十八年；本快照不含太史克論禮段，不得據此引用該段。')
    for key_ in ('yizhoushu', 'zhouli', 'shijing_bigong'):
        if key_ in manifest:
            manifest[key_]['usable_for_quotes'] = False
            if key_ == 'shijing_bigong':
                append_note(manifest[key_], '清洗後大量缺字，不作直引來源；後世子孫頌詩功能僅據可靠另源。')
            else:
                append_note(manifest[key_], '本條僅供目錄核對，不作引文來源。')

    source_key = 'shangshu_jinteng'
    if source_key not in manifest:
        return
    source_path = os.path.join(OUT, source_key + '.txt')
    with open(source_path, encoding='utf-8') as fh:
        mixed = fh.read()
    received, marker, tsinghua = mixed.partition('==清華簡==')
    if not marker:
        raise RuntimeError('《尚書·金縢》快照缺少清華簡分節標記')
    variants = [
        ('shangshu_jinteng_received', received.strip() + '\n', 'B', True,
         '《尚書·金縢》傳世本節錄；敘事層次另議。'),
        ('shangshu_jinteng_tsinghua', '==清華簡==\n' + tsinghua.strip() + '\n', 'A_candidate', False,
         '《金縢》頁所附清華簡數字轉錄；未經權威整理本逐字核驗，暫不直引。'),
    ]
    for key_, text, tier, usable, note in variants:
        path = os.path.join(OUT, key_ + '.txt')
        with open(path, 'w', encoding='utf-8', newline='') as fh:
            fh.write(text)
        item = dict(manifest[source_key])
        item.update({
            'title': item['title'] + ('（傳世本）' if usable else '（清華簡轉錄）'),
            'evidence_tier': tier,
            'edition_note': note + ' 由同一維基文庫頁面機械分節；非校勘底本。',
            'usable_for_quotes': usable,
            'derived_from': source_key,
            'chars': len(text),
            'sha256': {'txt': sha256(path)},
        })
        manifest[key_] = item
    manifest[source_key]['usable_for_quotes'] = False
    append_note(manifest[source_key], '本頁混合傳世本與清華簡轉錄，已拆分，不作直引來源。')


def main():
    force = '--force' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(HERE, 'manifest.json')
    with open(mpath, encoding='utf-8') as fh:
        manifest = json.load(fh)
    s = session()
    todo = [row for row in PAGES if force or row[0] not in manifest]
    for i in range(0, len(todo), 10):
        batch = todo[i:i + 10]
        titles = [row[1] for row in batch]
        try:
            r = s.post('https://zh.wikisource.org/wiki/Special:Export',
                       data={'pages': '\n'.join(titles), 'curonly': '1'}, timeout=120)
        except Exception as exc:
            print('BATCH ERR %s' % exc)
            continue
        if r.status_code != 200 or not r.text.lstrip().startswith('<'):
            print('BATCH %d status=%s %s' % (i, r.status_code, r.text[:120]))
            continue
        root = ET.fromstring(r.text)
        got = {}
        for p in root.findall(NS + 'page'):
            title = p.findtext(NS + 'title')
            txt = p.find('.//' + NS + 'text')
            rev = p.findtext(NS + 'revision/' + NS + 'id')
            pid = p.findtext(NS + 'id')
            got[title] = (txt.text if txt is not None and txt.text else '', rev, pid)
        for key_, title, tier, note in batch:
            if title not in got:
                print('MISS %-28s %s' % (key_, title))
                continue
            wt, rev, pid = got[title]
            if not wt:
                print('EMPTY %-27s %s' % (key_, title))
                continue
            ct = clean(wt)
            raw_path = os.path.join(OUT, key_ + '.wiki.txt')
            txt_path = os.path.join(OUT, key_ + '.txt')
            with open(raw_path, 'w', encoding='utf-8', newline='') as fh:
                fh.write(wt)
            with open(txt_path, 'w', encoding='utf-8', newline='') as fh:
                fh.write(ct)
            manifest[key_] = {
                'title': title,
                'url': 'https://zh.wikisource.org/wiki/' + requests.utils.quote(title.replace(' ', '_')),
                'revid': rev,
                'page_id': pid,
                'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
                'source_type': 'wikisource_digital_surrogate',
                'evidence_tier': tier,
                'edition_note': note + ' 維基文庫數字代本，非校勘底本；引用以本地快照字面為準。',
                'usable_for_quotes': True,
                'chars': len(ct),
                'sha256': {'wiki.txt': sha256(raw_path), 'txt': sha256(txt_path)},
            }
            print('OK  %-28s %-24s %7d chars' % (key_, title, len(ct)))
        with open(mpath, 'w', encoding='utf-8') as fh:
            json.dump(manifest, fh, ensure_ascii=False, indent=2)
        if i + 10 < len(todo):
            time.sleep(3)
    postprocess(manifest)
    with open(mpath, 'w', encoding='utf-8') as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    print('done. manifest keys: %d' % len(manifest))


if __name__ == '__main__':
    main()
