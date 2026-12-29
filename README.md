# 안 쓰는 글자 지도

한글로 만들 수 있는 글자 11,172개가 한국어 위키백과와 위키낱말사전 제목에 몇 번 나오는지 보여 줍니다.

**바로 보기: https://iamtalker.github.io/unused-hangul-map/**

제목 1,632,018개를 세어 보니 8,879자(79%)는 한 번도 나오지 않았습니다. 827자만 알면 제목에 쓰인 글자의 99%를 읽을 수 있습니다. 이름을 넣으면 그중 가장 드문 글자를 찾아 줍니다.

## 조심할 점

- 제목만 셌습니다. '했', '겠'처럼 문장에서 흔한 글자는 실제보다 적게 나옵니다.
- 한 제목에 같은 글자가 여러 번 나와도 한 번으로 셌고, 한글이 한 글자뿐인 제목은 뺐습니다.
- AI(Claude)가 만들었고 국어 전문가의 검토를 받지 않았습니다.

## 다시 만들기

다시 만들려면 [위키미디어 덤프](https://dumps.wikimedia.org/)에서 kowiki와 kowiktionary의 `latest-all-titles-in-ns0.gz`를 받아 `work/kowiki.gz`, `work/kowiktionary.gz`로 두고 `python build.py`를 실행합니다. 받은 날짜에 따라 숫자가 조금 달라집니다.

## 라이선스

코드는 MIT입니다. `index.html`에 들어 있는 제목은 한국어 위키백과와 위키낱말사전 기여자들의 것이며 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)을 따릅니다.
