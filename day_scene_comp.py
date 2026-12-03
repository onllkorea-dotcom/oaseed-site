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
def scene(name,box,bx,bbase,bw,pouch,px,pbase,crop,extra=None,d='',pre='day'):
    bg=Image.open(d+name+'.png').convert('RGBA'); b=cut(G%box); bh=put(bg,b,bx,bbase,w=bw)
    ph=bh*.80
    if extra: put(bg,cut(P%extra[0]),extra[1],extra[2],h=ph*extra[3])
    put(bg,cut(P%pouch),px,pbase,h=ph*1.06)
    out=bg.convert('RGB').crop(crop).resize((1080,1350),Image.LANCZOS); out.save(f'/home/claude/oaseed-site/assets/v28/{pre}_{name}.webp',quality=86,method=6); return out
o=[scene('bag','hero_apple',1160,1960,760,'apple_Q20L',730,2050,(60,479,1520,2304)),
   scene('door','hero_pear',640,1960,760,'pear_Q20R',1090,2050,(150,479,1610,2304)),
   scene('play','hero_apple',1200,1800,680,'apple_Q20R',800,1960,(180,479,1640,2304),extra=('pear_Q20L',1560,1960,1.0)),
   scene('table','hero_pear',600,1720,520,'pear_Q20L',300,1790,(0,304,1600,2304))]
K=dict(d='b/',pre='dayb')
o+=[scene('bag','hero_apple',1250,2000,760,'apple_Q20L',830,2090,(180,479,1640,2304),**K),
    scene('door','hero_pear',620,2060,760,'pear_Q20R',1070,2150,(60,479,1520,2304),**K),
    scene('play','hero_apple',1280,1960,700,'apple_Q20R',880,2070,(200,479,1660,2304),extra=('pear_Q20L',1560,2110,1.0),**K),
    scene('table','hero_pear',620,1900,620,'pear_Q20L',290,1990,(0,304,1600,2304),**K)]
S=Image.new('RGB',(4*545,1360),'#fff')
for i,im in enumerate(o): S.paste(im.resize((540,675)),((i%4)*545,(i//4)*680))
S.save('/tmp/claude-0/-home-claude/e7527494-abf1-5934-866f-fc04bae11c7b/scratchpad/day2.jpg',quality=86)
