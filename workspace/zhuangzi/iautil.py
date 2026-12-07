# -*- coding: utf-8 -*-
"""Shared IA fetch helpers with retry (proxy 127.0.0.1:7890)."""
import io
import json
import os
import time
import urllib.parse
import urllib.request

PROXY = 'http://127.0.0.1:7890'
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/120.0 Safari/537.36')


def _opener():
    return urllib.request.build_opener(
        urllib.request.ProxyHandler({'http': PROXY, 'https': PROXY}))


def fetch(url, tries=6, timeout=90, binary=False):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with _opener().open(req, timeout=timeout) as r:
                data = r.read()
            return data if binary else data.decode('utf-8', 'replace')
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (i + 1))
    raise last


def search(term, rows=80):
    q = 'title:(%s)' % term
    url = ('https://archive.org/advancedsearch.php?q=%s'
           '&fl%%5B%%5D=identifier&fl%%5B%%5D=title&fl%%5B%%5D=creator'
           '&fl%%5B%%5D=date&fl%%5B%%5D=publisher&fl%%5B%%5D=volume'
           '&rows=%d&page=1&output=json' % (urllib.parse.quote(q), rows))
    return json.loads(fetch(url))['response']['docs']


def meta(ident):
    return json.loads(fetch('https://archive.org/metadata/' + ident))


def download(ident, name, dest, force=False):
    if os.path.exists(dest) and not force and os.path.getsize(dest) > 0:
        return dest
    url = 'https://archive.org/download/%s/%s' % (
        ident, urllib.parse.quote(name))
    data = fetch(url, binary=True, timeout=300)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with io.open(dest, 'wb') as f:
        f.write(data)
    return dest
