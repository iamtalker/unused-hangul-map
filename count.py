"""한글 음절 11,172개가 한국어 위키백과와 위키낱말사전의 제목에 몇 번 나오는지 센다."""
import gzip, collections, json, re
titles = 0
C, E = {}, collections.defaultdict(list)
for w in ('kowiki', 'kowiktionary'):
    c = collections.Counter(); n = 0
    for t in gzip.open(f'work/{w}.gz', 'rt', encoding='utf-8'):
        t = t.strip().replace('_', ' ')
        if len(re.findall('[가-힣]', t)) < 2: continue  # 글자 자체를 설명하는 한 글자 제목은 뺀다
        n += 1
        for ch in set(re.findall('[가-힣]', t)):
            c[ch] += 1
            if len(E[ch]) < 400: E[ch].append(t)
    titles += n; C[w] = c; print(w, '제목', n, '나온 글자', len(c))
A = [chr(0xAC00 + i) for i in range(11172)]
tot = {a: C['kowiki'][a] + C['kowiktionary'][a] for a in A}
json.dump({a: [tot[a], sorted(E[a], key=len)[:3]] for a in A if tot[a]}, open('work/count.json', 'w', encoding='utf-8'), ensure_ascii=False)
if __name__ == '__main__':
    u = [a for a in A if tot[a]]
    print('한 번이라도', len(u), '안 나옴', 11172 - len(u))
    s = sorted(tot.values(), reverse=True); S = sum(s); k = 0; acc = 0
    while acc < S * .99: acc += s[k]; k += 1
    print('99%를 채우는 글자 수', k)
    print('딱 한 번', [(a, E[a][0]) for a in u if tot[a] == 1][:40])
    J = ['', *'ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ']
    print('받침별 나온 글자/399', [(J[j] or '없음', sum(tot[A[i]] > 0 for i in range(j, 11172, 28))) for j in range(28)])
