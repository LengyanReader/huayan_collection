# -*- coding: utf-8 -*-
"""Fetch Daoist primary-source digital surrogates from Wikisource."""
import sys
import os
import re
import json
import time
import datetime
import hashlib
import requests
import xml.etree.ElementTree as ET

from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(HERE, 'sources')
NS = '{http://www.mediawiki.org/xml/export-0.11/}'
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-daojia-research/0.1 (low-rate manual research; contact: repo owner)'

PAGES = [
    ('daodejing', '道德經', 'B'),
    ('zhuangzi_xiaoyaoyou', '莊子/逍遙遊', 'B'),
    ('zhuangzi_qiwulun', '莊子/齊物論', 'B'),
    ('zhuangzi_yangshengzhu', '莊子/養生主', 'B'),
    ('zhuangzi_dazongshi', '莊子/大宗師', 'B'),
    ('zhuangzi_yingdiwang', '莊子/應帝王', 'B'),
    ('shiji_laozi', '史記 (維基文庫點校本)/卷063', 'B'),
    ('huainanzi_yuandao', '淮南子/原道訓', 'B'),
    ('huainanzi_yaolue', '淮南子/要略', 'B'),
    ('lushi_chunqiu', '呂氏春秋', 'B'),
    ('lushi_dangran', '呂氏春秋注/仲春紀', 'B'),
    ('lushi_buer', '呂氏春秋/卷十七', 'B'),
    ('erya', '爾雅', 'C'),
    ('shuowen', '說文解字', 'C'),
    ('shuowen_02', '說文解字/02', 'C'),
    ('shuowen_07', '說文解字/07', 'C'),
    ('laozi_boshu', '老子 (帛書本)', 'A_candidate'),
    ('laozi_boshu_jia', '老子 (帛書甲本)', 'A_candidate'),
    ('laozi_boshu_yi', '老子 (帛書乙本)', 'A_candidate'),
    ('laozi_huijiao', '老子 (匯校版)', 'D'),
    ('laozi_guodian', '老子 (郭店楚簡本)', 'A_candidate'),
    ('daodejing_wangbi', '道德經 (王弼本)', 'B'),
    ('daodejing_dunhuang', '道德經 (敦煌寫本)', 'A_candidate'),
    ('shiji_lishu', '史記 (維基文庫點校本)/卷023', 'B'),
    ('shiji_caoxhi', '史記 (維基文庫點校本)/卷054', 'B'),
    ('shiji_mengzi_xunqing', '史記 (維基文庫點校本)/卷074', 'B'),
    ('shiji_zixu', '史記 (維基文庫點校本)/卷130', 'B'),
    ('zheng_yi_tianshi_jiaojie', '正一法文天師教戒科經', 'C'),
    ('laojun_yinsong_jie', '老君音誦戒經', 'C'),
]

LOCAL_SOURCES = [
    ('mengzi_jinxin', 'data/references/rujia_mengzi/KR1h0002_013.txt', '孟子/盡心上', 'B',
     'SBCK 電子整理；正文與趙岐注同存，直引僅取正文。'),
    ('mengzi_tengwen', 'data/references/rujia_mengzi/KR1h0002_014.txt', '孟子/滕文公下', 'B',
     'SBCK 電子整理；正文與趙岐注同存，直引僅取正文。'),
    ('xunzi_feishierzi', 'data/references/zhuzi_xunzi/KR3a0002_003.txt', '荀子/非十二子', 'B',
     'SBCK 電子整理；正文與楊倞注同存，注文另按 C 層處理。'),
    ('xunzi_xushu', 'data/references/zhuzi_xunzi/KR3a0002_020.txt', '荀子/卷第二十校書序', 'C',
     'SBCK 電子整理；所取劉向校書序屬後世序傳。'),
    ('zhuangzi_keqi', 'data/references/daojia_zhuangzi/KR5c0138_006.txt', '莊子/刻意', 'B',
     '文淵閣《四庫全書》郭象注本電子整理；正文與郭象注同存，直引僅取正文。'),
    ('tongdian_zengziwen', 'data/references/shiji/tongdian/KR2m0001_091.txt', '通典/卷八十六', 'C',
     '文淵閣《四庫全書》電子整理；《曾子問》文字由《通典》轉引，非同期禮書原件。'),
]

WEB_SOURCES = [
    {
        'key': 'fudan_mawangdui_2024',
        'url': 'https://wmzx.fudan.edu.cn/81/91/c20566a688529/page.htm',
        'selector': '.wp_articlecontent',
        'title': '復旦大學：《長沙馬王堆漢墓簡帛集成》（修訂本）出版',
        'published_at': '2024-08-18',
        'source_type': 'official_publication_notice',
        'evidence_tier': 'D',
        'usable_for_quotes': True,
        'edition_note': '復旦大學出土文獻與古文字研究中心官方出版說明；只支持整理本出版、結構與修訂信息，不提供《老子》全文或原圖版。',
    },
    {
        'key': 'wuhan_guodian_jizi',
        'url': 'https://m.bsm.org.cn/?chujian/7596.html',
        'selector': 'div.about',
        'title': '郭店楚墓竹簡《老子·甲》「季子」釋讀',
        'published_at': '2017-08-04',
        'author': '黃芮玟',
        'source_type': 'academic_article',
        'evidence_tier': 'D',
        'usable_for_quotes': True,
        'edition_note': '武漢大學簡帛研究中心現代研究文章；所引簡文是整理者及裘錫圭審訂釋讀，不等於已直接核验原簡或完整權威釋本。',
    },
    {
        'key': 'chaoxing_boshu_old',
        'url': 'http://share1.chaoxing.com/share/mobile/mooc/tocard/81894820?courseId=81892128&name=%E9%99%84%E5%BD%95%E4%B8%80%EF%BC%9A%E5%B8%9B%E4%B9%A6%E8%80%81%E5%AD%90%E7%94%B2%E4%B9%99%E6%9C%AC%E9%87%8A%E6%96%87&code=null&appId=0',
        'selector': '#contentBox',
        'title': '附錄一：帛書老子甲乙本釋文',
        'source_type': 'third_party_transcription',
        'evidence_tier': 'D',
        'usable_for_quotes': False,
        'content_status': 'isolated_third_party_old_transcription',
        'edition_note': '第三方託管的馬王堆漢墓帛書整理小組舊釋文數字轉錄；頁面自稱分段、標點及個別文字與原書稍有不同。非原圖版、非 2024 修訂本，未與權威出版物對校前禁止直引。',
    },
    {
        'key': 'chinakongzi_guodian_lecture',
        'url': 'https://www.chinakongzi.org/content/4267_588427.html',
        'selector': '.cont_info',
        'title': '湖北郭店竹簡《老子》的國際價值',
        'published_at': '2026-06-22',
        'author': '辛紅娟',
        'source_type': 'public_lecture',
        'evidence_tier': 'D',
        'usable_for_quotes': True,
        'edition_note': '孔子網轉載辛紅娟在湖北省圖書館長江講壇的公開演講；只作現代研究與傳播史材料，所引簡文須回原始整理本核驗。',
    },
    {
        'key': 'sep_religious_daoism_2023',
        'url': 'https://plato.stanford.edu/archives/fall2023/entries/daoism-religion/',
        'selector': 'div#article',
        'title': 'Religious Daoism — Stanford Encyclopedia of Philosophy, Fall 2023 Edition',
        'published_at': '2016-08-19',
        'author': 'Fabrizio Pregadio',
        'source_type': 'academic_encyclopedia_article',
        'evidence_tier': 'D',
        'usable_for_quotes': True,
        'edition_note': 'SEP 固定存檔；首刊 2016-08-19，實質修訂 2020-08-31，Fall 2023 版。現代學術綜述，所引原典另按本體年代與性質分層；不以本文代替原典。',
    },
    {
        'key': 'pku_sanjiao_workshop_2018',
        'url': 'https://phil.pku.edu.cn/xwgg/xzxw/xzdt/69Religiousstudies491385.htm',
        'selector': 'div.article.art',
        'title': '何以為教：儒釋道三教在南北朝時期的確立及互動',
        'published_at': '2018-09-18',
        'source_type': 'workshop_report',
        'evidence_tier': 'D',
        'usable_for_quotes': True,
        'edition_note': '北京大學工作坊報道，工作坊日期 2018-09-15；所介紹學者觀點須保留歸屬，不是會議論文全文，也不取代原典。',
    },
    {
        'key': 'nopss_daoist_xinxing_2024',
        'url': 'http://www.nopss.gov.cn/n1/2024/0704/c373410-40271024.html',
        'selector': 'div.text_con',
        'title': '道教心性學研究',
        'published_at': '2024-07-04',
        'source_type': 'official_project_summary',
        'evidence_tier': 'D',
        'usable_for_quotes': True,
        'edition_note': '國家社科基金成果摘要，介紹鄭開主持專著的主要觀點；不是專著全文，也不是先秦或南北朝原典。',
    },
    {
        'key': 'scu_zhan_shichuang_2016',
        'url': 'https://news.scu.edu.cn/info/1146/20055.htm',
        'selector': 'div#vsb_content',
        'title': '尊道貴德 濟世利人——訪四川大學老子研究院院長詹石窗',
        'published_at': '2016-04-14',
        'author': '詹石窗',
        'source_type': 'interview',
        'evidence_tier': 'D',
        'usable_for_quotes': True,
        'edition_note': '中新網訪談、四川大學新聞網轉載；只代表受訪者提出的分期與研究立場，不把其理論框架當作已證史實。',
    },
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


def snapshot_local_sources(manifest):
    for key_, local, title, tier, edition_note in LOCAL_SOURCES:
        if key_ in manifest:
            continue
        src = os.path.join(ROOT, local)
        if not os.path.exists(src):
            print('MISS LOCAL %-20s %s' % (key_, local))
            continue
        dst = os.path.join(OUT, key_ + '.txt')
        with open(src, 'r', encoding='utf-8') as fh:
            text = fh.read()
        with open(dst, 'w', encoding='utf-8', newline='') as fh:
            fh.write(text)
        manifest[key_] = {
            'title': title,
            'local_path': local,
            'copied_at': datetime.date.today().isoformat(),
            'copied_from': local,
            'source_type': 'local_edition_transcription',
            'evidence_tier': tier,
            'edition_note': edition_note + ' 非校勘底本。',
            'usable_for_quotes': True,
            'chars': len(text),
            'sha256': {'txt': sha256(dst)},
        }
        print('OK LOCAL %-20s %6d chars' % (key_, len(text)))


def snapshot_web_sources(manifest, session, force=False):
    for item in WEB_SOURCES:
        key_ = item['key']
        if key_ in manifest and not force:
            continue
        response = session.get(item['url'], timeout=90)
        response.raise_for_status()
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        body = soup.select_one(item['selector'])
        if body is None:
            raise RuntimeError('%s: article container not found' % key_)
        for br in body.find_all('br'):
            br.replace_with('\n')
        text = body.get_text('\n', strip=True)
        text = re.sub(r'\n{3,}', '\n\n', text).strip()
        heading = '\n'.join([
            item['title'],
            '來源：' + item['url'],
            '頁面日期：' + item.get('published_at', '未標示'),
            '作者：' + item.get('author', '未標示'),
            '',
        ])
        text = heading + text + '\n'
        raw_rel = 'sources/%s.raw.html' % key_
        txt_rel = 'sources/%s.txt' % key_
        raw_path = os.path.join(HERE, raw_rel)
        txt_path = os.path.join(HERE, txt_rel)
        with open(raw_path, 'wb') as fh:
            fh.write(response.content)
        with open(txt_path, 'w', encoding='utf-8', newline='') as fh:
            fh.write(text)
        now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
        entry = {
            'title': item['title'],
            'url': item['url'],
            'fetched_at': now,
            'raw_local_path': raw_rel,
            'raw_sha256': sha256(raw_path),
            'source_type': item['source_type'],
            'evidence_tier': item['evidence_tier'],
            'edition_note': item['edition_note'],
            'local_path': txt_rel,
            'usable_for_quotes': item['usable_for_quotes'],
            'chars': len(text),
            'sha256': {'txt': sha256(txt_path)},
        }
        if item.get('published_at'):
            entry['published_at'] = item['published_at']
        if item.get('author'):
            entry['author'] = item['author']
        if item.get('content_status'):
            entry['content_status'] = item['content_status']
        manifest[key_] = entry
        print('OK WEB %-26s %6d chars%s' % (
            key_, len(text), ' [isolated]' if not item['usable_for_quotes'] else ''))


def main():
    force = '--force' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(HERE, 'manifest.json')
    with open(mpath, encoding='utf-8') as fh:
        manifest = json.load(fh)
    snapshot_local_sources(manifest)
    session = requests.Session()
    session.proxies.update(PROXY)
    session.headers.update({'User-Agent': UA})
    snapshot_web_sources(manifest, session, force=force)
    with open(mpath, 'w', encoding='utf-8') as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    todo = [(k, t, tier) for k, t, tier in PAGES if force or k not in manifest]
    print('todo:', len(todo))
    for i in range(0, len(todo), 10):
        batch = todo[i:i + 10]
        titles = [t for _, t, _ in batch]
        try:
            r = session.post('https://zh.wikisource.org/wiki/Special:Export',
                          data={'pages': '\n'.join(titles), 'curonly': '1'},
                          timeout=120)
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
        for key_, title, tier in batch:
            if title not in got:
                print('MISS %-26s %s' % (key_, title))
                continue
            wt, rev, pid = got[title]
            if not wt:
                print('EMPTY %-25s %s' % (key_, title))
                continue
            ct = clean(wt)
            raw_path = os.path.join(OUT, key_ + '.wiki.txt')
            txt_path = os.path.join(OUT, key_ + '.txt')
            with open(raw_path, 'w', encoding='utf-8') as fh:
                fh.write(wt)
            with open(txt_path, 'w', encoding='utf-8') as fh:
                fh.write(ct)
            manifest[key_] = {
                'title': title,
                'url': 'https://zh.wikisource.org/wiki/' + requests.utils.quote(title.replace(' ', '_')),
                'revid': rev,
                'page_id': pid,
                'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
                'source_type': 'wikisource_digital_surrogate',
                'evidence_tier': tier,
                'edition_note': '維基文庫數字代本，非校勘底本；引用以本地快照字面為準。',
                'chars': len(ct),
                'sha256': {
                    'wiki.txt': sha256(raw_path),
                    'txt': sha256(txt_path),
                },
            }
            print('OK  %-26s %-24s %6d chars' % (key_, title, len(ct)))
        with open(mpath, 'w', encoding='utf-8') as fh:
            json.dump(manifest, fh, ensure_ascii=False, indent=2)
        if i + 10 < len(todo):
            time.sleep(3)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
