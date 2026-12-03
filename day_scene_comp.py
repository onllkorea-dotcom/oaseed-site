# -*- coding: utf-8 -*-
"""'한 포가 놓이는 자리' 장면 합성 (2026-12-04). 배경 = Runway 생성 세트(제품 없음), 제품 = 영양판 3D 렌더·파우치 스틸. 실행 기기: 클라우드 컨테이너."""
from PIL import Image, ImageFilter, ImageDraw
G='/home/claude/kvab_v2/stack3d_graded/stack_%s_g14f.png'; P='/mnt/user-data/outputs/share_pack/02_고정자산/pouch_stills_v5b_nosh/%s.png'
def cut(p):
    im=Image.open(p).convert('RGBA'); return im.crop(im.getchannel('A').point(lambda a:255 if a>8 else 0).getbbox())
def put(bg,im,cx,base,w=None,h=None,sh=True):
    if w: im=im.resize((int(w),int(im.height*w/im.width)),Image.LANCZOS)
    else: im=im.resize((int(im.width*h/im.height),int(h)),Image.LANCZOS)
    x,y=int(cx-im.width/2),int(base-im.height)
    if sh:
        s=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(s); d.ellipse((x+im.width*.04,base-im.height*.05,x+im.width*1.12,base+im.height*.06),fill=(60,15,5,120)); s=s.filter(ImageFilter.GaussianBlur(26)); bg.alpha_composite(s)
    bg.alpha_composite(im,(x,y)); return im.height
import sys; sys.path.insert(0, '/home/claude/oaseed-site')
from unit import unit
U = {'apple': unit('apple'), 'pear': unit('pear')}
def scene(name, fl, cx, base, w, crop, d='', pre='day'):
    bg = Image.open('/home/claude/day_bg/' + d + name + '.png').convert('RGBA'); u = U[fl]; u = u.resize((int(w), int(u.height * w / u.width)), Image.LANCZOS)
    x, y = int(cx - u.width / 2), int(base - u.height)
    s = Image.new('RGBA', bg.size, (0, 0, 0, 0)); ImageDraw.Draw(s).ellipse((x + u.width * .03, base - u.height * .10, x + u.width * .98, base + u.height * .03), fill=(60, 15, 5, 110)); bg.alpha_composite(s.filter(ImageFilter.GaussianBlur(28)))
    bg.alpha_composite(u, (x, y)); out = bg.convert('RGB').crop(crop).resize((1080, 1350), Image.LANCZOS); out.save(f'/home/claude/oaseed-site/assets/v28/{pre}_{name}.webp', quality=86, method=6); return out
o = [scene('bag', 'apple', 1130, 2050, 840, (60, 479, 1520, 2304)), scene('door', 'pear', 700, 2050, 840, (150, 479, 1610, 2304)),
     scene('play', 'apple', 1230, 1990, 820, (180, 479, 1640, 2304)), scene('table', 'pear', 520, 1790, 640, (0, 304, 1600, 2304))]
K = dict(d='b/', pre='dayb')
o += [scene('bag', 'apple', 1230, 2100, 840, (180, 479, 1640, 2304), **K), scene('door', 'pear', 680, 2150, 840, (60, 479, 1520, 2304), **K),
      scene('play', 'apple', 1250, 2080, 820, (200, 479, 1660, 2304), **K), scene('table', 'pear', 520, 1990, 700, (0, 304, 1600, 2304), **K)]
S = Image.new('RGB', (4 * 545, 1360), '#fff')
for i, im in enumerate(o): S.paste(im.resize((540, 675)), ((i % 4) * 545, (i // 4) * 680))
S.save('/tmp/claude-0/-home-claude/e7527494-abf1-5934-866f-fc04bae11c7b/scratchpad/day3.jpg', quality=86)
