# -*- coding: utf-8 -*-
"""상자+파우치 한 묶음(unit) 합성 (2026-12-04 08:50 대표님: "파우치의 구도가 전부 이상하고 자연스럽지 않음 / 단상자와 파우치가 각각 따로노는 느낌 / 색상 대비나 기울기도 클로즈업 수정").
원래 KV(8_wallart)의 구도를 따른다: 파우치가 상자 앞 오른쪽에 겹쳐 선다. 기울기 = 상자와 같은 방향으로 돌린 스틸(Q20R), 색 = 상자 인쇄면의 같은 색(사과 초록·배도라지 보라)에 채도·밝기를 맞춘다.
파우치 높이 = 상자 앞면 높이 × 0.87(실측 135:155) × 1.06(앞에 놓인 만큼). 실행 기기: 클라우드 컨테이너."""
from PIL import Image, ImageFilter, ImageDraw
import numpy as np, colorsys
G = '/home/claude/kvab_v2/stack3d_graded/stack_%s_g14f.png'; P = '/mnt/user-data/outputs/share_pack/02_고정자산/pouch_stills_v5b_nosh/%s.png'
def cut(p):
    im = Image.open(p).convert('RGBA'); return im.crop(im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox())
def hsv_stats(im, hue_lo, hue_hi):
    a = np.asarray(im.convert('RGBA')).astype(np.float32) / 255; m = a[..., 3] > .9
    import matplotlib.colors as mc
    h = mc.rgb_to_hsv(a[..., :3]); k = m & (h[..., 0] >= hue_lo) & (h[..., 0] <= hue_hi) & (h[..., 1] > .35)
    return float(np.median(h[..., 1][k])), float(np.median(h[..., 2][k])), int(k.sum())
def match(pouch, box, hue):
    import matplotlib.colors as mc
    sb, vb, nb = hsv_stats(box, *hue); sp, vp, npx = hsv_stats(pouch, *hue)
    ks, kv = np.clip(sb / sp, .8, 1.15), np.clip(vb / vp, .8, 1.1)
    a = np.asarray(pouch).astype(np.float32) / 255; h = mc.rgb_to_hsv(a[..., :3]); h[..., 1] = np.clip(h[..., 1] * ks, 0, 1); h[..., 2] = np.clip(h[..., 2] * kv, 0, 1)
    rgb = mc.hsv_to_rgb(h); out = np.dstack([rgb, a[..., 3:]]); print('  색 맞춤', hue, 'box S,V=%.2f,%.2f pouch S,V=%.2f,%.2f → ×%.2f, ×%.2f' % (sb, vb, sp, vp, ks, kv))
    return Image.fromarray((out * 255).astype(np.uint8), 'RGBA')
FRONT_H = 0.90   # 정면 렌더에서 상자 앞면이 차지하는 높이 비율(윗면·그림자 제외)
HUE = {'apple': (0.20, 0.42), 'pear': (0.72, 0.90)}
def unit(fl, W=1300):
    # 12-04 11:05 '파우치가 계속 비스듬히 놓여지는 원인 파악' → 상자는 정면 렌더(front_*, 회전 0도), 파우치는 정면 스틸(F00)만. 추가 회전 0.
    b = cut(G % f'front_{fl}'); b = b.resize((W, int(b.height * W / b.width)), Image.LANCZOS)
    p = match(cut(P % f'{fl}_F00'), b, HUE[fl]); ph = int(b.height * FRONT_H * 0.87 * 1.06); p = p.resize((int(p.width * ph / p.height), ph), Image.LANCZOS)
    C = Image.new('RGBA', (W + 260, b.height + 90), (0, 0, 0, 0)); C.alpha_composite(b, (0, 0))
    px, base = int(W * 0.66), b.height + 46
    s = Image.new('RGBA', C.size, (0, 0, 0, 0)); d = ImageDraw.Draw(s); d.ellipse((px + 20, base - 34, px + p.width * 1.55, base + 20), fill=(45, 12, 4, 165)); C.alpha_composite(s.filter(ImageFilter.GaussianBlur(15)))
    s = Image.new('RGBA', C.size, (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((px + 30, base - ph * .55, px + p.width + 50, base - 30), fill=(30, 8, 0, 70)); m = Image.new('L', C.size, 0); m.paste(b.getchannel('A'), (0, 0)); s.putalpha(Image.composite(s.getchannel('A'), Image.new('L', C.size, 0), m)); C.alpha_composite(s.filter(ImageFilter.GaussianBlur(22)))   # 파우치가 상자에 드리우는 옅은 그림자
    C.alpha_composite(p, (px, base - ph)); return C.crop(C.getbbox())
if __name__ == '__main__':
    ua, up = unit('apple'), unit('pear')
    for n, u in (('apple', ua), ('pear', up)): u.save(f'assets/v28/r/unit_{n}.webp', quality=92, method=6); print(n, u.size)
    # 히어로: 사과 묶음 앞, 배도라지 묶음 뒤 오른쪽(조금 작게)
    k = .93; up2 = up.resize((int(up.width * k), int(up.height * k)), Image.LANCZOS)
    off = int(ua.width * .60); Hh = Image.new('RGBA', (off + up2.width + 10, ua.height + 80), (0, 0, 0, 0)); Hh.alpha_composite(up2, (off, ua.height - up2.height - 40)); Hh.alpha_composite(ua, (0, 70))
    Hh = Hh.crop(Hh.getbbox()); Hh.save('assets/v28/r/hero_group.webp', quality=92, method=6); print('hero', Hh.size)
    T = Image.new('RGB', (Hh.width + 40, Hh.height + 40), '#F7DFA8'); T.paste(Hh, (20, 20), Hh); T.save('/tmp/claude-0/-home-claude/e7527494-abf1-5934-866f-fc04bae11c7b/scratchpad/unit.jpg', quality=90)
