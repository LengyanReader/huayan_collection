# -*- coding: utf-8 -*-
"""Fetch Confucian source texts from zh.wikisource.org via Special:Export.

One POST per batch (default 15 titles) instead of one API call per page,
to stay well inside Wikimedia rate limits.

Saves per key:
  sources/<key>.wiki.txt   raw wikitext
  sources/<key>.txt        cleaned plain text (for quote verification)
  manifest.json            key -> {title, url, revid, fetched_at, chars}

Wikisource is used as a *digital surrogate* only; the article cites the
underlying editions and records the surrogate URL + access date.

Usage: python fetch_sources.py [--force]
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
UA = 'huayan_collection-ruxue-research/0.1 (low-rate manual research; contact: repo owner)'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
NS = '{http://www.mediawiki.org/xml/export-0.11/}'

PAGES = [
    ('lunyu_01', '論語/學而第一'), ('lunyu_02', '論語/爲政第二'),
    ('lunyu_03', '論語/八佾第三'), ('lunyu_04', '論語/里仁第四'),
    ('lunyu_05', '論語/公冶長第五'), ('lunyu_06', '論語/雍也第六'),
    ('lunyu_07', '論語/述而第七'), ('lunyu_08', '論語/泰伯第八'),
    ('lunyu_09', '論語/子罕第九'), ('lunyu_10', '論語/鄉黨第十'),
    ('lunyu_11', '論語/先進第十一'), ('lunyu_12', '論語/顏淵第十二'),
    ('lunyu_13', '論語/子路第十三'), ('lunyu_14', '論語/憲問第十四'),
    ('lunyu_15', '論語/衞靈公第十五'), ('lunyu_16', '論語/季氏第十六'),
    ('lunyu_17', '論語/陽貨第十七'), ('lunyu_18', '論語/微子第十八'),
    ('lunyu_19', '論語/子張第十九'), ('lunyu_20', '論語/堯曰第二十'),
    ('mengzi_lianghuiwang_shang', '孟子/梁惠王上'),
    ('mengzi_gongsunchou_shang', '孟子/公孫丑上'),
    ('mengzi_tengwengong_shang', '孟子/滕文公上'),
    ('mengzi_lilou_shang', '孟子/離婁上'),
    ('mengzi_wanchang_shang', '孟子/萬章上'),
    ('mengzi_gaozi_shang', '孟子/告子上'),
    ('mengzi_jinxin_shang', '孟子/盡心上'),
    ('mengzi_jinxin_xia', '孟子/盡心下'),
    ('liji_daxue', '禮記/大學'), ('liji_zhongyong', '禮記/中庸'),
    ('liji_liyun', '禮記/禮運'), ('liji_xueji', '禮記/學記'),
    ('liji_yueji', '禮記/樂記'), ('liji_quli_shang', '禮記/曲禮上'),
    ('yijing_qian', '周易/乾'), ('yizhuan_xici_shang', '易傳/繫辭上'),
    ('yizhuan_xici_xia', '易傳/繫辭下'),
    ('shangshu_yaodian', '尚書/堯典'), ('shangshu_hongfan', '尚書/洪範'),
    ('shijing_guanju', '詩經/關雎'),
    ('xunzi_quanxue', '荀子/勸學篇'), ('xunzi_xinge', '荀子/性惡篇'),
    ('xunzi_tianlun', '荀子/天論篇'), ('xunzi_lilun', '荀子/禮論篇'),
    ('xunzi_feishierzi', '荀子/非十二子篇'),
    ('chunqiufanlu', '春秋繁露'), ('yuandao', '原道'),
    ('taijitushuo', '太極圖說'), ('tongshu', '通書'),
    ('ximing', '西銘'), ('zhengmeng', '正蒙'),
    ('erchng_yishu', '二程遺書'),
    ('jinsilu_01', '近思錄/卷01'), ('jinsilu_02', '近思錄/卷02'),
    ('jinsilu_04', '近思錄/卷04'),
    ('chuanxilu_shang', '傳習錄/卷上'), ('chuanxilu_zhong', '傳習錄/卷中'),
    ('chuanxilu_xia', '傳習錄/卷下'),
    ('mingyi', '明夷待訪錄'), ('rizhilu', '日知錄'),
    ('mengzi_ziyi', '孟子字義疏證'), ('wenshi_tongyi', '文史通義/卷1'),
    # 追加：漢唐制度與經學、宋明語錄、清代
    ('hanshu_yiwenzhi', '漢書/卷030'),
    ('hanshu_dongzhongshu', '漢書/卷056'),
    ('chunqiufanlu_10', '春秋繁露 (四庫全書本)/卷10'),
    ('chunqiufanlu_11', '春秋繁露 (四庫全書本)/卷11'),
    ('erchng_18', '二程遺書/卷18'),
    ('rizhilu_13', '日知錄/卷13'),
    ('zhengmeng_taihe', '正蒙/太和篇'),
    ('zuozhuan_zhao', '春秋左氏傳/昭公'),
    ('gongyang_yin', '春秋公羊傳/隱公'),
    ('daxue_zhangju', '大學章句'),
    ('zhongyong_zhangju', '中庸章句'),
    ('xiangshan_02', '象山集 (四庫全書本)/卷02'),
    ('rizhilu_18', '日知錄/卷18'),
    ('rizhilu_jishi_17', '日知錄集釋/17'),
    # 追加：先秦兩漢魏唐史料、宋明清文獻
    ('shiji_qin', '史記/卷006'),
    ('suishu_rulin', '隋書/卷075'),
    ('zhuzi_yulei_13', '朱子語類/卷013'),
    ('rizhilu_jishi_13', '日知錄集釋/13'),
    ('shijing_wenwang', '詩經/大雅/文王'),
    ('shangshu_kanggao', '尚書/康誥'),
    ('shangshu_zhaogao', '尚書/召誥'),
    ('liji_jingjie', '禮記/經解'),
    ('hanfeizi_xianxue', '韓非子/顯學'),
    ('zhuangzi_tianxia', '莊子/天下'),
    ('liji_jiaotesheng', '禮記/郊特牲'),
    ('sanzijing', '三字經'),
    ('lushi_xiangyue', '呂氏鄉約'),
    ('bailudong', '白鹿洞書院揭示'),
    ('shiji_qin2', '史記 (維基文庫點校本)/卷006'),
    ('suishu_rulin2', '隋書 (四庫全書本)/卷75'),
    ('zhuzi_yulei_13b', '朱子語類 (四庫全書本)/卷013'),
    # 追加：「儒」起源、身份与学派义
    ('zhouli_tianguan', '周禮/天官冢宰'),
    ('liji_ruxing', '禮記/儒行'),
    ('mozi_gongmeng', '墨子/公孟'),
    ('xunzi_ruxiao', '荀子/儒效篇'),
]


def clean(wt):
    t = wt
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'\{\{另2?\|([^|}]*)\|[^}]*\}\}', r'\1', t)
    t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r"'''?", '', t)
    t = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'\[\[([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'^[*:#]+', '', t, flags=re.M)
    return t.replace('&nbsp;', ' ')


def main():
    force = '--force' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(HERE, 'manifest.json')
    manifest = json.load(open(mpath, encoding='utf-8')) if os.path.exists(mpath) else {}
    todo = [(k, t) for k, t in PAGES if force or k not in manifest]
    print('todo:', len(todo))
    sess = requests.Session()
    sess.proxies.update(PROXY)
    sess.headers.update({'User-Agent': UA})
    for i in range(0, len(todo), 15):
        batch = todo[i:i + 15]
        titles = [t for _, t in batch]
        try:
            r = sess.post('https://zh.wikisource.org/wiki/Special:Export',
                          data={'pages': '\n'.join(titles), 'curonly': '1'},
                          timeout=120)
        except Exception as e:
            print('BATCH ERR %s' % e)
            continue
        if r.status_code != 200 or not r.text.lstrip().startswith('<'):
            print('BATCH %d status=%s %s' % (i, r.status_code, r.text[:120]))
            time.sleep(20)
            continue
        root = ET.fromstring(r.text)
        got = {}
        for p in root.findall(NS + 'page'):
            title = p.findtext(NS + 'title')
            txt = p.find('.//' + NS + 'text')
            rev = p.findtext(NS + 'revision/' + NS + 'id')
            got[title] = (txt.text if txt is not None and txt.text else '', rev)
        for key, title in batch:
            if title not in got:
                print('MISS %-26s %s' % (key, title))
                continue
            wt, rev = got[title]
            if not wt:
                print('EMPTY %-25s %s' % (key, title))
                continue
            ct = clean(wt)
            open(os.path.join(OUT, key + '.wiki.txt'), 'w', encoding='utf-8').write(wt)
            open(os.path.join(OUT, key + '.txt'), 'w', encoding='utf-8').write(ct)
            manifest[key] = {
                'title': title,
                'url': 'https://zh.wikisource.org/wiki/' + requests.utils.quote(title.replace(' ', '_')),
                'revid': rev,
                'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
                'chars': len(ct),
            }
            print('OK  %-26s %-24s %6d chars' % (key, title, len(ct)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(3)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
