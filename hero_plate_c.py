# -*- coding: utf-8 -*-
"""레트로 히어로 배경 재합성 (2026-12-04 08:43 대표님: "벽면 포스터가 비어있음").
원본 가로 판의 빈 벽 종이 2장을 안쪽으로 옮기고, 그 위에 OASEED 포스터(영양판 3D 포스터)를 붙인다. AI 미사용(잘라 붙이기 + 벽색 보간). 실행 기기: 클라우드 컨테이너."""
from PIL import Image, ImageFilter, ImageDraw
import numpy as np
Image.MAX_IMAGE_PIXELS = None
SRC = '/mnt/user-data/uploads/05_성수팝업_SKSC/KV_v3_20261119/6_vivid_BCD_4k/OASEED_KV3_C_retro_plate_6336x2688.jpg'
HUB = '/mnt/user-data/outputs/hub_v2/OASEED_FEED_poster_%s.png'
im = Image.open(SRC).convert('RGB'); W, H = im.size
PAPERS = [((823, 376, 1466, 1283), +500, '029'), ((4998, 268, 5648, 1178), -500, '030')]   # (종이 bbox, 옮길 거리, 붙일 포스터)
M = 110   # 테이프·그림자 여유
out = im.copy(); a = np.asarray(out).astype(np.float32).copy()
cuts = []
for (x0, y0, x1, y1), dx, k in PAPERS:
    X0, Y0, X1, Y1 = x0 - M, y0 - M, x1 + M, y1 + M
    cuts.append((im.crop((X0, Y0, X1, Y1)), X0 + dx, Y0, (x0 + dx, y0, x1 + dx, y1), k))
    L = a[Y0:Y1, X0 - 40:X0 - 4].mean(1); R = a[Y0:Y1, X1 + 4:X1 + 40].mean(1)   # 가로 보간으로 원래 자리 메우기
    t = np.linspace(0, 1, X1 - X0)[None, :, None]; a[Y0:Y1, X0:X1] = L[:, None, :] * (1 - t) + R[:, None, :] * t
out = Image.fromarray(a.clip(0, 255).astype(np.uint8))
for patch, px, py, (x0, y0, x1, y1), k in cuts:
    m = Image.new('L', patch.size, 0); ImageDraw.Draw(m).rectangle((46, 46, patch.width - 46, patch.height - 46), fill=255); m = m.filter(ImageFilter.GaussianBlur(22))
    out.paste(patch, (px, py), m)
    pw = (x1 - x0) - 84; ph = int(pw * 1.25); p = Image.open(HUB % k).convert('RGB').resize((pw, ph), Image.LANCZOS)
    ox, oy = x0 + 42, y0 + ((y1 - y0) - ph) // 2
    paper = np.asarray(out.crop((ox, oy, ox + pw, oy + ph)).convert('L')).astype(np.float32); sh = (paper / max(paper.max(), 1))[:, :, None] ** 1.0   # 종이 음영을 포스터에 입힘
    out.paste(Image.fromarray((np.asarray(p).astype(np.float32) * (0.82 + 0.18 * sh)).clip(0, 255).astype(np.uint8)), (ox, oy))
out.save('/home/claude/hero_c_full.png')
out.resize((2560, 1086), Image.LANCZOS).save('assets/v28/plate_c2.webp', quality=86, method=6)
out.crop((2000, 0, 4150, 2688)).resize((1080, 1350), Image.LANCZOS).save('assets/v28/plate_c2_m.webp', quality=84, method=6)
out.resize((1584, 672), Image.LANCZOS).save('/tmp/claude-0/-home-claude/e7527494-abf1-5934-866f-fc04bae11c7b/scratchpad/plate_c2.jpg', quality=88)
out.crop((1100, 150, 2300, 1500)).resize((800, 900), Image.LANCZOS).save('/tmp/claude-0/-home-claude/e7527494-abf1-5934-866f-fc04bae11c7b/scratchpad/plate_c2_zoom.jpg', quality=90)
