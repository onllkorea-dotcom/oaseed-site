# -*- coding: utf-8 -*-
"""히어로 제품 묶음 합성 (2026-12-04 08:43 대표님: "레트로 파우치 구도 어색하고 이상함. 시인성 확대").
상자 3개(3D 렌더) 옆 같은 바닥선에 파우치 2포를 세우고 접지 그림자를 넣어 한 장의 투명 이미지로 만든다. 파우치 높이 = 상자 높이의 0.87(실측 135mm:155mm). 실행 기기: 클라우드 컨테이너."""
from PIL import Image, ImageFilter, ImageDraw
G = '/home/claude/kvab_v2/stack3d_graded/stack_%s_g14f.png'; P = '/mnt/user-data/outputs/share_pack/02_고정자산/pouch_stills_v5b_nosh/%s.png'
def cut(p):
    im = Image.open(p).convert('RGBA'); return im.crop(im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox())
t = cut(G % 'trio'); t = t.resize((1300, int(t.height * 1300 / t.width)), Image.LANCZOS)
BOXH = 0.455 * t.height; ph = int(BOXH * 0.87 * 1.07)
C = Image.new('RGBA', (1300 + 560, t.height + 70), (0, 0, 0, 0)); C.alpha_composite(t, (0, 0))
def pouch(n, x, base, h):
    p = cut(P % n); p = p.resize((int(p.width * h / p.height), h), Image.LANCZOS)
    s = Image.new('RGBA', C.size, (0, 0, 0, 0)); ImageDraw.Draw(s).ellipse((x - 10, base - 26, x + p.width * 1.25, base + 22), fill=(50, 14, 4, 150)); C.alpha_composite(s.filter(ImageFilter.GaussianBlur(16)))
    C.alpha_composite(p, (x, base - p.height))
pouch('apple_F00', 1310, t.height + 6, ph); pouch('pear_Q20L', 1560, t.height + 44, int(ph * 1.05))
C = C.crop(C.getbbox()); C.save('assets/v28/r/hero_group.webp', quality=92, method=6); print(C.size)
