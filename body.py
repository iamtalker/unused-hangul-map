"""한국어 위키백과에서 무작위로 고른 문서의 본문에 글자가 몇 번 나오는지 센다.

덤프 전체를 받지 않고, 문서 100개씩 묶인 압축 덩어리 가운데 일부만 부분 요청으로 받는다.
사용: python body.py   (work/body.json 을 만든다)
"""
import bz2, collections, html, json, os, random, re, urllib.request
from concurrent.futures import ThreadPoolExecutor
URL = 'https://dumps.wikimedia.org/kowiki/latest/kowiki-latest-pages-articles-multistream'
HEAD = {'User-Agent': 'unused-hangul-map/0.2 (https://github.com/iamtalker/unused-hangul-map)'}
BLOCKS = 400

def get(url, a=None, b=None):
    h = dict(HEAD, **({'Range': f'bytes={a}-{b - 1}'} if a is not None else {}))
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60) as r:
        assert a is None or r.status == 206
        return r.read()

def plain(t):
    """위키 문법을 걷어 내고 읽는 글만 남긴다."""
    t = html.unescape(t)
    t = re.sub(r'<!--.*?-->|<ref[^>/]*/>|<ref.*?</ref>|<(math|gallery|syntaxhighlight|timeline)\b.*?</\1>', ' ', t, flags=re.S)
    while True:                                  # 안쪽 틀부터 지운다
        n = re.sub(r'\{\{[^{}]*\}\}|\{\|(?:(?!\{\|).)*?\|\}', ' ', t, flags=re.S)
        if n == t: break
        t = n
    t = re.sub(r'\[\[(?:파일|그림|분류|File|Image|Category):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]', ' ', t, flags=re.I)
    t = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', t)
    return re.sub(r'\[https?:\S+|https?:\S+|<[^>]+>', ' ', t)

def pages(xml):
    for p in re.findall(r'<page>.*?</page>', xml, re.S):
        if '<ns>0</ns>' in p and '<redirect ' not in p:
            m = re.search(r'<text[^>]*>(.*?)</text>', p, re.S)
            if m: yield plain(html.unescape(m.group(1)))

if __name__ == '__main__':
    if not os.path.exists('work/index.bz2'):
        open('work/index.bz2', 'wb').write(get(URL + '-index.txt.bz2'))
    off = sorted({int(l.split(':', 1)[0]) for l in bz2.open('work/index.bz2', 'rt', encoding='utf-8')})
    pick = random.Random(20261230).sample(range(len(off) - 1), BLOCKS)
    def one(i):
        c, docs = collections.Counter(), 0
        for t in pages(bz2.decompress(get(URL + '.xml.bz2', off[i], off[i + 1])).decode('utf-8')):
            s = re.findall('[가-힣]', t)
            if s: docs += 1; c.update(s)
        return docs, c
    n, tot = 0, collections.Counter()
    with ThreadPoolExecutor(3) as ex:
        for d, c in ex.map(one, pick): n += d; tot += c
    json.dump({'docs': n, 'blocks': [BLOCKS, len(off)], 'count': dict(tot.most_common())}, open('work/body.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('문서', n, '글자', sum(tot.values()), '종류', len(tot), '덩어리', len(off))
