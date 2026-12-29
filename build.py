"""work/의 제목 목록으로 index.html을 만든다. 사용: python build.py"""
import json, count as K
rows = [[i, K.tot[a], sorted(K.E[a], key=lambda t: (len(t), t))[:3]] for i, a in enumerate(K.A) if K.tot[a]]
s = sorted(K.tot.values(), reverse=True); acc = top = 0
while acc < sum(s) * .99: acc += s[top]; top += 1
b = json.load(open('work/body.json', encoding='utf-8')); c = b['count']; whole = sum(c.values()); acc = btop = 0
while acc < whole * .99: acc += list(c.values())[btop]; btop += 1
# 본문에서 차지하는 몫이 제목에서보다 몇 배인지 (본문 표본에 400번 넘게 나온 글자만)
ratio = {a: (n / whole) / (K.tot[a] / sum(s)) for a, n in c.items() if n >= 400 and K.tot[a]}
body = {'docs': b['docs'], 'chars': whole, 'top': btop, 'n': {K.A.index(a): n for a, n in c.items()},
        'up': sorted(ratio, key=ratio.get, reverse=True)[:12], 'only': [a for a in c if not K.tot[a]][:12],
        'nonly': sum(not K.tot[a] for a in c)}
d = {'titles': K.titles, 'top': top, 'rows': rows, 'body': body}
# 검산: 예로 든 제목에 그 글자가 정말 있는지, 자모 조합 공식과 맞는지
assert all(K.A[r[0]] in t for r in rows for t in r[2]) and K.A[-1] == '힣' and len(K.A) == 19 * 21 * 28
j = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
h = open('template.html', encoding='utf-8').read().replace('/*DATA*/', j)
open('index.html', 'w', encoding='utf-8', newline='\n').write(h)
print(body['docs'], whole, btop, body['nonly'], body['up'], body['only'])
print(len(rows), 11172 - len(rows), K.titles, top, len(h))
