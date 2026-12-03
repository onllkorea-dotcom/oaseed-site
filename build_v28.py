# -*- coding: utf-8 -*-
"""OASEED 브랜드 페이지 v28 빌더 (2026-12-03 14:44 대표님: "지금까지 확보된 자산으로 브랜드 페이지 심층 업데이트 실행할 것. 서체 변경 허용").
실행: python3 build_v28.py  → index.html (자산은 assets/v28/ 파일 참조, base64 내장 없음). 실행 기기: 클라우드 컨테이너 또는 저장소를 받은 PC.
원칙: 효능·질병 표현 0 / 배도라지에 유기농 0 / 커큐민은 원료 30mg·환산 약 3.6mg 병기 / 제조원·소재지·번호 0 / 회사명·아산 0 / '착즙'은 원재료명 인용에만."""
import re, pathlib, os
THEME = os.environ.get('OASEED_THEME', '')   # '' 현행 · 'b' 컬러블록 · 'c' 레트로 (12-04 무드 검토안)
HERE = pathlib.Path(__file__).parent
U = 'https://onllkorea-dotcom.github.io/oaseed-site/'
IG, SS = 'https://www.instagram.com/oaseed.official/', 'https://naver.me/5n3aMclh'
CA, CP = 'https://link.coupang.com/a/hWvabJwOce', 'https://link.coupang.com/a/hWspvZet3Y'
B = [f'SB{i:02d}' for i in range(1, 25) if i not in (5, 24)]
C = [f'SC{i}' for i in list(range(11, 21)) + [29, 30, 31, 32, 33, 35, 36] + list(range(41, 45))]
t = lambda ko, en: f'<span class="ko">{ko}</span><span class="en">{en}</span>'
def row(ks, cls=''):
    one = ''.join(f'<button class="ps" data-p="{k}" aria-label="poster {k}"><img loading="lazy" src="assets/v28/p/{k}_s.webp" alt="OASEED poster {k}" width="540" height="675"></button>' for k in ks)
    return f'<div class="mq {cls}"><div class="mqi">{one}{one}</div></div>'

ING_A = '유기농사과착즙액(유기농사과 100%, 스페인산) 99.8%, 수용성커큐민(커큐민 12%, 인도산) 0.05%, 비타민C 0.09%, L-테아닌 0.01%, L-아르지닌, 타우린, 비타민B믹스DS(니코틴산아미드, 판토텐산칼슘, 비타민B6염산염, 비타민B1염산염, 비타민B2, 엽산, 비타민B12혼합제재), 아미노믹스(L-페닐알라닌, L-로이신, L-메티오닌, L-라이신염산염, 팔라티노스, L-이소로이신, L-히스티딘, L-발린, L-트레오닌, L-트립토판) 0.01%, 골드키위유산균배양물 0.01%'
ING_P = '배착즙액(배 100%, 국산) 99.76%, 수용성커큐민(커큐민 12%, 인도산) 0.05%, 도라지농축액(도라지 100%, 국산) 0.05%, 비타민C 0.08%, L-테아닌 0.01%, L-아르지닌, 타우린, 비타민B믹스DS(니코틴산아미드, 판토텐산칼슘, 비타민B6염산염, 비타민B1염산염, 비타민B2, 엽산, 비타민B12혼합제재), 아미노믹스(L-페닐알라닌, L-로이신, L-메티오닌, L-라이신염산염, 팔라티노스, L-이소로이신, L-히스티딘, L-발린, L-트레오닌, L-트립토판) 0.01%, 골드키위유산균배양물 0.01%'

def product(cls, img, pouch, name_ko, name_en, sub, main_ko, main_en, kcal, carb, sugar, ing, coupang):
    return f'''<article class="pd {cls}">
 <div class="pdv"><img class="bx" src="assets/v28/r/{img}.webp" alt="{name_en} box" loading="lazy"><img class="pc" src="assets/v28/r/{pouch}.webp" alt="{name_en} pouch" loading="lazy"></div>
 <div class="pdt"><p class="kick">{sub}</p><h3>{t(name_ko, name_en)}</h3>
 <dl><div><dt>{t('과일','Fruit')}</dt><dd>{t(main_ko, main_en)}</dd></div>
 <div><dt>{t('커큐민','Curcumin')}</dt><dd>{t('수용성커큐민(원료) 30mg/포 · 커큐민 환산 약 3.6mg','Water-soluble curcumin (ingredient) 30mg per pouch · about 3.6mg as curcumin')}</dd></div>
 <div><dt>{t('한 포','Per pouch')}</dt><dd>60mL · {kcal}kcal · {t(f'탄수화물 {carb}g · 당류 {sugar}g · 나트륨 5mg', f'carbohydrate {carb}g · sugars {sugar}g · sodium 5mg')}</dd></div>
 <div><dt>{t('한 상자','Per box')}</dt><dd>{t('14포 · 840mL','14 pouches · 840mL')}</dd></div></dl>
 <details><summary>{t('원재료명 전체 보기','Full ingredient list')}</summary><p class="ing">{ing}</p></details>
 <div class="btns"><a class="btn" href="{coupang}" target="_blank" rel="noopener">{t('쿠팡에서 보기','View on Coupang')}</a><a class="btn ghost" href="{SS}" target="_blank" rel="noopener">{t('스마트스토어','Smart Store')}</a></div></div>
</article>'''

HERO_OLD = f'''<section id="top" class="hero"><div class="wall"></div><div class="floor"></div><div class="sun"></div>
 <div class="ht"><p class="kick">OASEED · OASIS + SEED</p>
 <h1>{t('하루에 하나씩,<br>작은 씨앗을<br>심는 일.','One small<br>seed a day.<br>Slowly.')}</h1>
 <p class="tag">{t('아빠가 설계한 우리 아이 영양 레시피','A recipe a dad designed for his own kid')}</p>
 <div class="btns"><a class="btn" href="#products">{t('두 가지 제품 보기','See the two juices')}</a><a class="btn ghost" href="#story">{t('만든 이야기','How it started')}</a></div></div>
 <div class="hv"><img class="h-box" src="assets/v28/r/duo_fronts.webp" alt="{'OASEED 사과주스 상자와 배도라지주스 상자'}" width="1400" height="474"><img class="h-p1" src="assets/v28/r/apple_Q20R.webp" alt="" width="520" height="1062"><img class="h-p2" src="assets/v28/r/pear_Q20L.webp" alt="" width="520" height="1062"></div>
</section>'''
HERO_NEW = f'''<section id="top" class="hero2"><picture><source media="(max-width:900px)" srcset="assets/v28/plate_{THEME}_m.webp"><img class="pl" src="assets/v28/plate_{THEME}.webp" alt="" width="2560" height="1086"></picture>
 <div class="h2t"><p class="kick">OASEED · OASIS + SEED</p>
 <h1>{t('하루에 하나씩,<br>작은 씨앗을 심는 일.','One small seed a day.<br>Slowly.')}</h1>
 <p class="tag">{t('아빠가 설계한 우리 아이 영양 레시피','A recipe a dad designed for his own kid')}</p>
 <div class="btns"><a class="btn" href="#products">{t('두 가지 제품 보기','See the two juices')}</a><a class="btn ghost" href="#story">{t('만든 이야기','How it started')}</a></div></div>
 <div class="h2v"><img class="h-box" src="assets/v28/r/duo_fronts.webp" alt="OASEED 사과주스 상자와 배도라지주스 상자" width="1400" height="474"><img class="h-p1" src="assets/v28/r/apple_Q20R.webp" alt="" width="520" height="1062"><img class="h-p2" src="assets/v28/r/pear_Q20L.webp" alt="" width="520" height="1062"></div>
</section>'''
HERO = HERO_NEW if THEME else HERO_OLD
CSS = open(HERE / 'v28.css', encoding='utf-8').read() + (open(HERE / 'v28_mood.css', encoding='utf-8').read() if THEME else '')
JS = open(HERE / 'v28.js', encoding='utf-8').read()
DESC = 'OASEED 오아시드. 하루에 하나씩, 작은 씨앗을 심는 일. 골든 커큐민 유기농 사과주스와 배도라지주스, 60mL 14포.'
html = f'''<!doctype html><html lang="ko" data-lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>OASEED 오아시드</title><meta name="description" content="{DESC}">
<meta property="og:type" content="website"><meta property="og:title" content="OASEED 오아시드"><meta property="og:description" content="{DESC}">
<meta property="og:image" content="{U}assets/og.jpg"><meta property="og:url" content="{U}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{U}assets/og.jpg"><meta name="theme-color" content="#FFC93A">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,900&family=Black+Han+Sans&family=Gowun+Batang:wght@400;700&family=Inter:wght@500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>{CSS}</style></head><body class="t-{THEME}">
<header class="nav"><a class="wm" href="#top" aria-label="OASEED"><img src="assets/v28/wordmark.svg" alt="OASEED" width="104" height="36"></a>
<nav><a href="#story">{t('이야기','Story')}</a><a href="#products">{t('제품','Products')}</a><a href="#inside">{t('한 포 안에','Inside')}</a><a href="#gallery">{t('포스터','Posters')}</a><a href="#faq">{t('질문','FAQ')}</a><a class="cta" href="#shop">{t('구매','Shop')}</a></nav>
<button id="lang" aria-label="language">EN</button></header>

{HERO}

<div class="tick" aria-hidden="true"><div>{'<span>60mL</span><span>✳</span><span>14 POUCHES</span><span>✳</span><span>ORGANIC APPLE</span><span>✳</span><span>PEAR &amp; DORAJI</span><span>✳</span><span>5 ZERO</span><span>✳</span><span>2-WEEKS PLAN</span><span>✳</span>'*4}</div></div>

<section id="story" class="story"><div class="wrap">
 <p class="kick">{t('아빠의 기록','A dad’s notes')}</p>
 <h2>{t('정작 모든 것을 배제하면<br>먹일 수 있는 것이 없었습니다.','Take everything out,<br>and there was nothing left to give.')}</h2>
 <div class="cols">
  <article class="note n1"><span class="no">01</span><h3>{t('시작','Where it began')}</h3>
   <p>{t('아이들 음료는 달고 자극적이면 끝이다. 복잡하게 설계하면 손해다. 주변 모두가 그렇게 말했습니다.','Kids’ drinks just need to be sweet and loud. Design anything more and you lose money. Everyone around me said so.')}</p>
   <p>{t('저희 아이는 땀이 많아 자주 마십니다. 차를 내려 먹이기도 했는데 카페인이 걸렸고, 시중 주스는 원재료명과 성분표를 확인하고 골랐지만 고를 수 있는 것이 많지 않았습니다.','My kid sweats a lot and drinks often. I used to brew tea, but the caffeine bothered me. I read the ingredient list on every juice at the store, and there was not much left to pick.')}</p>
   <p>{t('그래서 과일은 허용했습니다. 대부분 아이들이 그렇듯 과일을 좋아하니까요. 잘 먹던 사과와 배로 정했습니다.','So fruit stayed. Most kids like fruit, and mine does too. I went with the apple and the pear already on our table.')}</p></article>
  <article class="note n2"><span class="no">02</span><h3>{t('요구르트 한 병만큼','About one small yogurt drink')}</h3>
   <p>{t('용량은 60mL입니다. 요구르트 한 병 정도입니다.','A pouch holds 60mL. About the size of a small yogurt drink.')}</p>
   <p>{t('먹다 남기면 보관할 수 없어 버리게 됩니다. 그래서 남기지 않을 양으로 줄였습니다.','Half-finished juice cannot be kept, so it gets thrown out. I made the pouch small enough to finish.')}</p>
   <p>{t('양이 적다는 말은 안에서도 밖에서도 들었습니다. 작게 나누면 파우치가 더 듭니다. 그래도 이 크기로 정했습니다.','I heard “too small” from my own team and from customers. Smaller pouches mean more pouches. I kept the size anyway.')}</p></article>
  <article class="note n3"><span class="no">03</span><h3>{t('6월, 호치민','June, Ho Chi Minh City')}</h3>
   <p>{t('6월에 호치민에 방문했습니다. 파우치 동판도 못 떠서, 디지털 인쇄로 급하게 만든 시제품이 전부였습니다.','In June I went to Ho Chi Minh City. The printing plates were not ready, so all I had were samples rushed out on a digital press.')}</p>
   <p>{t('여행 온 가족 방문객이 부스에 들렀습니다. 아이가 목이 마르다고 하더군요. 부모님은 걱정부터 하셨습니다. 우리 아이가 예민해서 거부가 심하다고.','A family on holiday stopped at the booth. Their kid was thirsty. The parents worried first: our child is picky and refuses most things.')}</p>
   <p>{t('그래서 구매를 권유하지 않고, 맛만 볼 수 있도록 시음을 하게 하였습니다. 아이는 사과 맛을 다 마시고, 배도라지도 먹고 싶다고 이야기했습니다.','So I did not ask them to buy. I only offered a taste. The kid finished the apple and asked for the pear &amp; doraji.')}</p>
   <p>{t('그 가족은 다음 날 다시 부스를 찾아왔습니다.','The family came back to the booth the next day.')}</p></article>
 </div>
 <p class="sign">{t('자극은 잠시뿐, 유행도 잠깐입니다. 일반적이지만 조금은 특별한 주스로 천천히 가겠습니다.','Loud flavors fade and trends pass. An ordinary juice, made a little differently, taking its time.')}</p>
</div></section>

<section id="products" class="products"><div class="wrap">
 <p class="kick">{t('제품','Products')}</p><h2>{t('초록 상자는 사과,<br>보라 상자는 배도라지.','Green box, apple.<br>Purple box, pear &amp; doraji.')}</h2>
 <p class="lead">{t('아래 숫자는 제품 표기사항 그대로입니다. 한 포 60mL, 한 상자 14포.','The figures below are taken from the product label. 60mL per pouch, 14 pouches per box.')}</p>
 <div class="pds">
 {product('ap','hero_apple','apple_F00','골든 커큐민 유기농 사과주스','Golden Curcumin Organic Apple','OASEED GOLDEN CURCUMIN APPLE','유기농 사과 99.8% (스페인산)','Organic apple 99.8% (Spain)',32,7,7,ING_A,CA)}
 {product('pr','hero_pear','pear_F00','골든 커큐민 배도라지주스','Golden Curcumin Pear &amp; Doraji','OASEED GOLDEN CURCUMIN PEAR &amp; DORAJI','배 99.76% (국산) · 도라지농축액 0.05% (국산)','Pear 99.76% (Korea) · doraji concentrate 0.05% (Korea)',33,8,5,ING_P,CP)}
 </div>
 <p class="fine">{t('마시는 법: 1일 1~2회, 1회 1포. 뚜껑을 돌려 열고 그대로 드세요. 전자레인지에 넣지 마세요. 개봉 후에는 바로 드세요.','How to drink: once or twice a day, one pouch each time. Twist the cap and drink as is. Do not microwave. Finish soon after opening.')}</p>
</div></section>

<section id="zero" class="zero"><div class="wrap">
 <p class="kick">5 ZERO</p><h2>{t('넣지 않은 다섯 가지.','Five things we left out.')}</h2>
 <ul class="z5"><li><b>01</b>{t('색소','Colorings')}</li><li><b>02</b>{t('향료','Flavorings')}</li><li><b>03</b>{t('카페인','Caffeine')}</li><li><b>04</b>{t('방부제','Preservatives')}</li><li><b>05</b>{t('합성감미료','Artificial sweeteners')}</li></ul>
 <p class="lead">{t('사과주스도 배도라지주스도 다섯 가지는 똑같이 비웠습니다.','Apple or pear &amp; doraji, the same five are left out.')}</p>
</div></section>

<section id="inside" class="inside"><div class="wrap">
 <p class="kick">{t('한 포 안에','Inside one pouch')}</p><h2>{t('맛은 사과와 배도라지.<br>다른 것은 원재료명입니다.','It tastes like apple and pear.<br>The difference is on the label.')}</h2>
 <div class="grid6">
  <div class="cd c1"><h3>{t('사과 · 스페인','Apple · Spain')}</h3><p>{t('사과주스의 99.8%. 유기농 사과로 만든 원액입니다. 유기농 표기는 사과주스에만 해당합니다.','99.8% of the apple juice. Juice from organic apples. The organic claim applies to the apple juice only.')}</p></div>
  <div class="cd c2"><h3>{t('배와 도라지 · 국산','Pear and doraji · Korea')}</h3><p>{t('배도라지주스의 99.76%가 국산 배입니다. 도라지는 농축액으로 0.05% 들어갑니다. 한국에서 오래 써 온 익숙한 조합입니다.','99.76% of the pear &amp; doraji juice is Korean pear. Doraji concentrate is 0.05%. A pairing Korean kitchens have used for a long time.')}</p></div>
  <div class="cd c3"><h3>{t('강황 · 인도','Turmeric · India')}</h3><p>{t('두 주스가 같은 금빛인 이유입니다. 강황에서 얻은 커큐민을 물에 섞이도록 만든 원료를 씁니다. 수용성커큐민(원료) 30mg/포 · 커큐민 환산 약 3.6mg.','Why both juices share the same gold. We use a curcumin ingredient made to mix into water. Water-soluble curcumin (ingredient) 30mg per pouch · about 3.6mg as curcumin.')}</p></div>
  <div class="cd c4"><h3>{t('비타민','Vitamins')}</h3><p>{t('비타민 C와 비타민 B군을 함께 넣었습니다. 종류는 원재료명에 전부 적혀 있습니다.','Vitamin C and B vitamins. Each one is named in the ingredient list.')}</p></div>
  <div class="cd c5"><h3>{t('아미노산','Amino acids')}</h3><p>{t('L-테아닌, L-아르지닌, 타우린과 아미노산 혼합 원료가 들어갑니다. 양은 많지 않습니다. 많이 넣는 것이 좋은 것은 아니라서 조금만 넣었고, 얼마인지는 적어 두었습니다.','L-theanine, L-arginine, taurine and an amino acid blend. Not much of each. More is not better, so we added a little and wrote down how much.')}</p></div>
  <div class="cd c6"><h3>{t('골드키위유산균배양물','Gold kiwi culture')}</h3><p>{t('골드키위에서 찾은 유산균을 키워 만든 원료입니다. 한 포에 0.01% 들어갑니다.','An ingredient made by culturing lactic acid bacteria found in gold kiwi. 0.01% per pouch.')}</p></div>
 </div>
</div></section>

<section id="gallery" class="gallery">
 <div class="wrap"><p class="kick">{t('포스터','Posters')}</p><h2>{t('색으로 먼저 인사합니다.','We say hello in color first.')}</h2>
 <p class="lead">{t('인스타그램에 올리는 포스터입니다. 눌러서 크게 보세요.','Posters from our Instagram. Tap one to see it larger.')}</p></div>
 {row(B)}{row(C,'rev')}
 <div class="wrap c"><a class="btn" href="{IG}" target="_blank" rel="noopener">@oaseed.official</a></div>
</section>

<section id="day" class="day"><div class="wrap">
 <p class="kick">{t('하루의 장면','In a day')}</p><h2>{t('한 포가 놓이는 자리.','Where one pouch goes.')}</h2>
 <div class="g4">
  <div class="sc"><img src="assets/v28/r/apple_Q20L.webp" alt="" loading="lazy"><h3>{t('학교 가는 가방에','In the school bag')}</h3><p>{t('간식으로 하나 챙겨 주면 중간에 마십니다.','Packed as a snack and finished somewhere in the day.')}</p></div>
  <div class="sc"><img src="assets/v28/r/pear_Q20R.webp" alt="" loading="lazy"><h3>{t('학원 가기 전','Before after-school class')}</h3><p>{t('현관에서 한 포. 60mL는 금방 비웁니다.','One pouch at the door. 60mL does not take long.')}</p></div>
  <div class="sc"><img src="assets/v28/r/apple_F00.webp" alt="" loading="lazy"><h3>{t('땀 흘리고 난 뒤','After running around')}</h3><p>{t('놀이터에서 돌아온 오후에 꺼내 줍니다.','Handed over on the way back from the playground.')}</p></div>
  <div class="sc"><img src="assets/v28/r/pear_F00.webp" alt="" loading="lazy"><h3>{t('아침을 못 먹고 나가는 날','On a rushed morning')}</h3><p>{t('밥을 대신하지는 않습니다. 그래도 하나는 들려 보냅니다.','It does not replace breakfast. I still send one along.')}</p></div>
 </div>
</div></section>

<section id="faq" class="faq"><div class="wrap">
 <p class="kick">{t('자주 묻는 질문','FAQ')}</p><h2>{t('부모님들이 물어보셨습니다.','Parents asked.')}</h2>
 <details><summary>{t('사과주스와 배도라지주스, 무엇이 다른가요?','How are the two juices different?')}</summary><p>{t('과일이 다릅니다. 사과주스는 스페인산 유기농 사과, 배도라지주스는 국산 배에 국산 도라지농축액이 0.05% 들어갑니다. 커큐민·비타민·아미노산 등 나머지 배합은 같습니다. 유기농 표기는 사과주스에만 해당합니다.','The fruit. The apple juice uses organic apples from Spain; the pear &amp; doraji juice uses Korean pear with 0.05% Korean doraji concentrate. The rest of the recipe is the same. Only the apple juice is organic.')}</p></details>
 <details><summary>{t('양이 왜 60mL인가요?','Why only 60mL?')}</summary><p>{t('먹다 남기면 보관할 수 없어 버리게 되기 때문입니다. 요구르트 한 병 정도로, 한 번에 비울 수 있는 양으로 정했습니다. 라벨의 권장 음용법은 1일 1~2회, 1회 1포입니다.','Because leftover juice cannot be kept. We chose an amount that can be finished in one go, about a small yogurt drink. The label suggests once or twice a day, one pouch each time.')}</p></details>
 <details><summary>{t('색이 왜 금빛인가요?','Why is it golden?')}</summary><p>{t('강황에서 온 커큐민의 색입니다. 색소는 넣지 않았습니다. 옷에 묻으면 잘 지워지지 않으니 조심해 주세요.','It is the color of curcumin from turmeric. No colorings are added. It can stain clothes, so take care.')}</p></details>
 <details><summary>{t('당류는 얼마나 되나요?','How much sugar is in it?')}</summary><p>{t('영양정보 기준으로 한 포(60mL)에 사과주스 7g, 배도라지주스 5g입니다. 원재료명에 설탕과 합성감미료는 적혀 있지 않습니다.','Per pouch (60mL), 7g in the apple juice and 5g in the pear &amp; doraji juice, as stated on the nutrition panel. Sugar and artificial sweeteners are not on the ingredient list.')}</p></details>
 <details><summary>{t('알레르기가 있는데 괜찮을까요?','What about allergies?')}</summary><p>{t('알류, 우유, 메밀, 땅콩, 대두, 밀, 복숭아, 토마토, 아황산류, 잣, 호두를 쓰는 제품과 같은 시설에서 만듭니다. 알레르기 체질이시면 원재료명을 먼저 확인해 주세요.','Made in a facility that also handles egg, milk, buckwheat, peanut, soy, wheat, peach, tomato, sulfites, pine nut and walnut. If you have allergies, please read the ingredient list first.')}</p></details>
 <details><summary>{t('소비기한과 보관은요?','Shelf life and storage?')}</summary><p>{t('소비기한은 포장에 따로 표기되어 있습니다. 직사광선과 고온다습한 곳을 피해 서늘한 곳에 두시고, 포장이 부풀거나 손상되었으면 드시지 마세요.','The use-by date is printed on the pack. Keep it somewhere cool, away from direct sunlight. Do not drink if the pouch is swollen or damaged.')}</p></details>
 <details><summary>{t('교환·환불은 어떻게 하나요?','Exchanges and refunds?')}</summary><p>{t('구입처에서 받습니다. 유통 중 이상이 있는 제품은 구입처에서 교환해 드리며, 소비자분쟁해결기준을 따릅니다.','Through the store you bought from, in line with the consumer dispute resolution standards.')}</p></details>
</div></section>

<section id="news" class="news"><div class="wrap">
 <p class="kick">{t('소식','News')}</p><h2>{t('요즘 오아시드는.','Lately.')}</h2>
 <ul><li><time>2026.11</time><div><b>{t('성수 키즈 소셜 클럽','Seongsu Kids Social Club')}</b><p>{t('11월 27일부터 29일까지 서울 성수에서 부스를 열었습니다.','A three-day booth in Seongsu, Seoul, November 27 to 29.')}</p></div></li>
 <li><time>2026.10</time><div><b>VIETBABY · {t('하노이','Hanoi')}</b><p>{t('두 가지 제품을 베트남 바이어와 방문객에게 소개했습니다.','Both juices shown to buyers and visitors in Vietnam.')}</p></div></li>
 <li><time>2026.06</time><div><b>VIETBABY · {t('호치민','Ho Chi Minh City')}</b><p>{t('베트남에서 처음 두 가지 제품을 선보인 자리입니다.','The first time we showed the two juices in Vietnam.')}</p></div></li></ul>
</div></section>

<section id="shop" class="shop"><div class="wrap">
 <div class="sv"><img src="assets/v28/r/pyramid6.webp" alt="{'OASEED 상자 여섯 개'}" loading="lazy" width="1100" height="811"></div>
 <div class="st"><p class="kick">{t('구매','Shop')}</p><h2>{t('여기서 만납니다.','Find us here.')}</h2>
 <div class="links"><a href="{CA}" target="_blank" rel="noopener">{t('쿠팡 · 사과주스','Coupang · Apple')}<i>→</i></a><a href="{CP}" target="_blank" rel="noopener">{t('쿠팡 · 배도라지주스','Coupang · Pear &amp; Doraji')}<i>→</i></a><a href="{SS}" target="_blank" rel="noopener">{t('네이버 스마트스토어','Naver Smart Store')}<i>→</i></a><a href="{IG}" target="_blank" rel="noopener">{t('인스타그램 @oaseed.official','Instagram @oaseed.official')}<i>→</i></a></div>
 <div class="qr"><img src="assets/v28/qr_site.png" alt="QR" width="120" height="120" loading="lazy"><span>{t('이 페이지로 오는 QR입니다.','A QR code back to this page.')}</span></div></div>
</div></section>

<footer><div class="wrap"><img src="assets/v28/wordmark.svg" alt="OASEED" width="120" height="42">
 <p>{t('본 제품은 과·채주스(일반식품)입니다. 표시된 수치는 제품 표기사항을 옮긴 것입니다.','These products are fruit and vegetable juices (general food). Figures are taken from the product label.')}</p>
 <p>{t('포스터의 배경은 연출한 이미지이며, 제품은 3D 렌더입니다.','Poster backgrounds are staged images. Products are 3D renders.')}</p>
 <p>{t('소비자상담실','Customer service')} 070-7808-8808 · <a href="{IG}">Instagram</a></p><p class="cp">© OASEED</p></div></footer>
<div id="lb" hidden><button id="lbx" aria-label="close">×</button><img alt=""></div>
<script>{JS}</script></body></html>'''
vis = re.sub(r'<style.*?</style>|<script.*?</script>', ' ', html, flags=re.S); vis = re.sub(r'<[^>]+>', ' ', vis)
bad = re.findall(r'면역|건강|효능|효과|예방|치료|개선|회복|흡수|튼튼|성장|어린이|프리미엄|맛있|도움|케어|착즙|물 한 방울|나노|오엔엘|아산|거창|채움|품목보고|인증 제|특허|제\d+호|immun|health|boost|absor', vis, flags=re.I)
ok_quote = [b for b in bad if b == '착즙']   # 원재료명 인용 2건만 허용
assert len(bad) == len(ok_quote) == 2, bad
assert not re.search(r'\bONL\b', vis), 'ONL'
assert not re.search(r'유기농\s?배|organic pear', vis, flags=re.I), 'pear organic'
for m in re.finditer(r'30mg', vis): assert '3.6mg' in vis[m.start():m.start()+60], 'curcumin pair'
if THEME:   # 검토용: mood-b/ · mood-c/ 에 따로 내고 검색 노출을 막는다. 현행 index.html 은 건드리지 않는다.
    html = html.replace('assets/', '../assets/').replace(U + '../assets/', U + 'assets/').replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,nofollow">')
    out = HERE / f'mood-{THEME}'; out.mkdir(exist_ok=True); (out / 'index.html').write_text(html, encoding='utf-8'); print(out, len(html), 'gate ok')
else:
    (HERE / 'index.html').write_text(html, encoding='utf-8'); print('index.html', len(html), 'gate ok')
