# -*- coding: utf-8 -*-
"""Archive verified external sources used by the Duke of Zhou article."""
import datetime
import hashlib
import json
import os
import re
import sys

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
MANIFEST = os.path.join(HERE, 'manifest.json')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zhougong-research/0.1 (low-rate manual research)'

SOURCES = [
    {
        'key': 'hezun_qingtan', 'kind': 'html', 'tier': 'A_museum_excerpt',
        'title': '何尊：穿越千年的“中国”之源', 'publisher': '北京清华艺术博物馆',
        'url': 'https://www.bjqtm.com/gzzx/gnyw/%E4%BD%95%E5%B0%8A%EF%BC%9A%E7%A9%BF%E8%B6%8A%E5%8D%83%E5%B9%B4%E7%9A%84%E4%B8%AD%E5%9B%BD%E4%B9%8B%E6%BA%90',
        'date': '2025-02-13', 'usable': True,
        'note': '收藏机构官方说明；可直引页面明確標示的銘文片段，其他說明屬現代闡釋，非逐字銘文。'
    },
    {
        'key': 'hezun_shanghai_museum', 'kind': 'html', 'tier': 'A_museum_excerpt',
        'title': '宅兹中国：河南夏商周三代文明展', 'publisher': '上海博物馆',
        'url': 'https://www.shanghaimuseum.net/mu/frontend/pg/m/article/id/E00004145',
        'date': '2022-07-30', 'usable': True,
        'note': '收藏机构官方展覽說明；「宅兹中國」按頁面字形，標點不計。'
    },
    {
        'key': 'dayuding_national_museum', 'kind': 'html', 'tier': 'A_museum_excerpt',
        'title': '守护好、传承好、展示好中华文明优秀成果', 'publisher': '中国国家博物馆',
        'url': 'https://www.chnmuseum.cn/zx/gbxw/202207/t20220716_256752.shtml',
        'date': '2022-07-16', 'usable': True,
        'note': '收藏机构官方說明；大盂鼎內容為概述，不作整段金文逐字引文。'
    },
    {
        'key': 'shiqiangpan_neac', 'kind': 'html', 'tier': 'D',
        'title': '文物TalkShow｜3000多年前的“青铜史书”史墙盘中记录着什么秘密？',
        'publisher': '国家民族事务委员会网站转载“道中华”', 'author': '郑茜、周玉州',
        'url': 'https://www.neac.gov.cn/seac/c103391/202308/1167300.shtml',
        'date': '2023-08-31', 'usable': True,
        'note': '現代文物闡釋；正文自述編自《何以中華》，非金文整理本。'
    },
    {
        'key': 'lingfangyi_cass', 'kind': 'html', 'tier': 'D',
        'title': '西周昭王末年的青铜方彝', 'publisher': '中国社会科学院',
        'author': '刘义峰',
        'url': 'https://www.cass.cn/xueshuchengguo/xscg_lsyjy/202303/t20230323_5615229.shtml',
        'date': '2023-03-23', 'usable': True,
        'note': '劉義峰對令方彝、祈方彝斷代與「明保」問題的現代研究；屬學術觀點，不作唯一定論。'
    },
    {
        'key': 'luogao_lingfangyi_nccu', 'kind': 'pdf', 'tier': 'D',
        'title': '《尚书·洛诰》、令方彝“明保”问题再议', 'publisher': '政治大学',
        'url': 'https://bdcl.nccu.edu.tw/uploads/chapter_file/file/6499c77b36737600804fed1b/_%E5%B0%9A%E6%9B%B8_%E6%B4%9B%E8%AA%A5___%E4%BB%A4%E6%96%B9%E5%BD%9D__%E6%98%8E%E4%BF%9D_%E5%95%8F%E9%A1%8C%E5%86%8D%E8%AD%B0.pdf',
        'date': None, 'usable': True,
        'note': '學術論文 PDF；與劉義峰觀點對讀，不能把單篇結論寫成定論。'
    },
    {
        'key': 'wuyi_pines_kern', 'kind': 'pdf', 'tier': 'D',
        'title': 'The Wu-Yi Chapter of the Shangshu', 'publisher': 'Yuri Pines / Martin Kern',
        'url': 'https://yuri-pines-sinology.com/wp-content/uploads/2017/12/Wu-Yi-final.pdf',
        'date': None, 'usable': True,
        'note': 'Pines 與 Kern 對《無逸》的英文學術研究；以 PDF 文本快照為準。'
    },
    {
        'key': 'wuyi_ihp', 'kind': 'pdf', 'tier': 'D',
        'title': '《尚书·无逸》今古文异同与错简问题', 'publisher': '中央研究院历史语言研究所',
        'url': 'https://www1.ihp.sinica.edu.tw/storage/w2_file/2840jzRVfUI.pdf',
        'date': None, 'usable': True,
        'note': '學術論文 PDF；用於文本層次、今古文與錯簡爭議。'
    },
    {
        'key': 'hezun_dongshan', 'kind': 'pdf', 'tier': 'D',
        'title': '“宅兹中国”——何尊新说', 'publisher': '西南大学', 'author': '董珊',
        'url': 'https://wxs.swu.edu.cn/__local/7/F6/60/525AEFDB0F844BB2C3B7E673A9D_84C3ECD1_40E0E3.pdf?e=.pdf',
        'date': None, 'usable': True,
        'note': '董珊關於何尊與「中國」語境的現代研究；銘文斷代與釋讀須保留分歧。'
    },
    {
        'key': 'jinyuxiaoniu_jiangyubin', 'kind': 'html', 'tier': 'D',
        'title': '令方尊、令方彝所谓“金小牛”再考', 'publisher': '复旦大学出土文献与古文字研究中心',
        'author': '蒋玉斌', 'url': 'https://www.fdgwz.org.cn/Web/Show/1180',
        'date': None, 'usable': True,
        'note': '蔣玉斌對令方器銘文的現代考釋。'
    },
    {
        'key': 'tsinghua_jinteng_official', 'kind': 'html', 'tier': 'D',
        'title': '惊世“清华简”', 'publisher': '清华大学',
        'url': 'https://www.tsinghua.edu.cn/info/1175/20102.htm',
        'date': '2016-10-09', 'usable': True,
        'note': '清華大學官方科普說明；非《清華大學藏戰國竹簡》整理本，不用作逐字簡文來源。'
    },
    {
        'key': 'liyue_guochangbao', 'kind': 'html', 'tier': 'D',
        'title': '西周制礼作乐与经典的生成', 'publisher': '全国哲学社会科学工作办公室',
        'author': '过常宝', 'url': 'http://www.nopss.gov.cn/n/2015/0304/c230113-26634284.html',
        'date': '2015-03-04', 'usable': True,
        'note': '現代學術隨筆；「制禮作樂」屬歷史建構與經典生成問題。'
    },
    {
        'key': 'liyue_gmw', 'kind': 'html', 'tier': 'D',
        'title': '周公“制礼作乐”与“制礼作刑”', 'publisher': '光明网',
        'url': 'https://news.gmw.cn/2025-02/15/content_37852136.htm',
        'date': '2025-02-15', 'usable': True,
        'note': '現代學術評論；與考古證據分層使用。'
    },
    {
        'key': 'lizhi_yangchaoming', 'kind': 'html', 'tier': 'D',
        'title': '制礼垂统与思想溯源', 'publisher': '中国孔子基金会',
        'author': '杨朝明', 'url': 'https://www.kongziyjy.org/nd.jsp?id=4626',
        'date': None, 'usable': True,
        'note': '現代儒學研究；可用於後世典範化，不代替周初實錄。'
    },
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def normalize(text):
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    text = re.sub(r'[ \t\u3000]+', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip() + '\n'


def html_text(data):
    soup = BeautifulSoup(data, 'html.parser')
    for node in soup(['script', 'style', 'noscript']):
        node.decompose()
    return normalize(soup.get_text('\n', strip=True))


def pdf_text(path):
    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or '')
    return normalize('\n\n'.join(pages)), len(reader.pages)


def main():
    force = '--force' in sys.argv
    with open(MANIFEST, encoding='utf-8') as fh:
        manifest = json.load(fh)
    session = requests.Session()
    session.proxies.update(PROXY)
    session.headers.update({'User-Agent': UA})
    for source in SOURCES:
        key_ = source['key']
        if key_ in manifest and not force:
            print('SKIP %-28s' % key_)
            continue
        try:
            response = session.get(source['url'], timeout=120)
            response.raise_for_status()
        except Exception as exc:
            print('FAIL %-28s %s' % (key_, exc))
            continue
        ext = 'pdf' if source['kind'] == 'pdf' else 'html'
        raw_path = os.path.join(OUT, key_ + '.' + ext)
        text_path = os.path.join(OUT, key_ + '.txt')
        with open(raw_path, 'wb') as fh:
            fh.write(response.content)
        pages = None
        if source['kind'] == 'pdf':
            text, pages = pdf_text(raw_path)
        else:
            data = response.content
            for charset in ('utf-8', 'gb18030'):
                try:
                    decoded = data.decode(charset)
                    break
                except UnicodeDecodeError:
                    continue
            else:
                decoded = data.decode('utf-8', errors='replace')
            text = html_text(decoded)
        if not text.strip() or text.strip() == '':
            print('EMPTY %-27s' % key_)
            continue
        with open(text_path, 'w', encoding='utf-8', newline='') as fh:
            fh.write(text)
        usable = source['usable'] and len(text.strip()) >= 30
        item = {
            'title': source['title'],
            'url': source['url'],
            'author': source.get('author'),
            'publisher': source.get('publisher'),
            'published_at': source.get('date'),
            'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
            'source_type': 'scholarly_pdf' if ext == 'pdf' else 'official_web_page',
            'evidence_tier': source['tier'],
            'edition_note': source['note'],
            'usable_for_quotes': usable,
            'chars': len(text),
            'pages': pages,
            'sha256': {ext: sha256(raw_path), 'txt': sha256(text_path)},
        }
        manifest[key_] = item
        print('OK   %-28s %7d chars%s' % (key_, len(text), ' [NO TEXT]' if not usable else ''))
        with open(MANIFEST, 'w', encoding='utf-8') as fh:
            json.dump(manifest, fh, ensure_ascii=False, indent=2)
    print('done. manifest keys: %d' % len(manifest))


if __name__ == '__main__':
    main()
