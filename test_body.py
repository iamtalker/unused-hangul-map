import json, re, unittest
from body import pages, plain

class Body(unittest.TestCase):
    def test_plain(self):
        t = "'''가나'''는 [[나무|풀]]{{틀|안{{속}}}}이다.<ref>각주</ref> [[파일:그림.jpg|섬네일|설[[명]]]] {| 표 |} [[분류:꽃]]"
        self.assertEqual(''.join(re.findall('[가-힣]', plain(t))), '가나는풀이다')

    def test_only_articles(self):
        p = '<page><ns>{}</ns>{}<text x="1">{}</text></page>'
        x = p.format(0, '', '하나') + p.format(1, '', '토론') + p.format(0, '<redirect title="a" />', '넘겨주기')
        self.assertEqual(list(pages(x)), ['하나'])

    def test_page_numbers(self):
        h = open('index.html', encoding='utf-8').read(); d = json.JSONDecoder().raw_decode(h[h.index('const D=') + 8:])[0]
        used = {r[0] for r in d['rows']}; b = d['body']
        self.assertEqual(sum(b['n'].values()), b['chars'])
        self.assertEqual(sum(int(i) not in used for i in b['n']), b['nonly'])
        r = open('README.md', encoding='utf-8').read()
        for n in (b['docs'], b['chars'], d['titles'], 11172 - len(used)): self.assertIn(f'{n:,}', r)
        self.assertIn(f"글자 {b['nonly']}개", r)


if __name__ == '__main__':
    unittest.main()
