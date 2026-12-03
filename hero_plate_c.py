# -*- coding: utf-8 -*-
"""레트로 히어로 배경 재합성 (2026-12-04 08:43 대표님: "벽면 포스터가 비어있음" → 08:50 "레트로 포스터 벽면에는 사과, 배가 들어갔었음").
원래 KV(8_wallart_AC_현행)의 사과·배 크레용 그림 종이 2장을 그대로 가져와, 제품 없는 판의 화면 안쪽 자리에 붙인다. AI 미사용(잘라 붙이기 + 벽색 보간). 실행 기기: 클라우드 컨테이너."""
from PIL import Image, ImageFilter, ImageDraw
import numpy as np
Image.MAX_IMAGE_PIXELS = None
SRC = '/mnt/user-data/uploads/05_성수팝업_SKSC/KV_v3_20261119/6_vivid_BCD_4k/OASEED_KV3_C_retro_plate_6336x2688.jpg'
ART = '/mnt/user-data/uploads/05_성수팝업_SKSC/KV_v3_20261119/8_wallart_AC_현행/OASEED_KV3_C_retro_wallart_6336x2688.jpg'
art = Image.open(ART).convert('RGB')
im = Image.open(SRC).convert('RGB'); W, H = im.size
PAPERS = [((823, 376, 1466, 1283), +2227, '029'), ((4998, 268, 5648, 1178), -500, '030')]   # 08:51 '중앙 텍스트 금지' → 글은 왼쪽 끝, 그림 두 장은 벽 오른쪽으로   # (종이 bbox, 옮길 거리, 붙일 포스터)
M = 110   # 테이프·그림자 여유
out = im.copy(); a = np.asarray(out).astype(np.float32).copy()
cuts = []
for (x0, y0, x1, y1), dx, k in PAPERS:
    X0, Y0, X1, Y1 = x0 - M, y0 - M, x1 + M, y1 + M
    cuts.append((art.crop((X0, Y0, X1, Y1)), X0 + dx, Y0, (x0 + dx, y0, x1 + dx, y1), k))
    L = a[Y0:Y1, X0 - 40:X0 - 4].mean(1); R = a[Y0:Y1, X1 + 4:X1 + 40].mean(1)   # 가로 보간으로 원래 자리 메우기
    t = np.linspace(0, 1, X1 - X0)[None, :, None]; a[Y0:Y1, X0:X1] = L[:, None, :] * (1 - t) + R[:, None, :] * t
out = Image.fromarray(a.clip(0, 255).astype(np.uint8))
bare = out.copy()   # 종이를 지운 판: 모바일은 글과 겹치지 않게 이 판에서 자른다
for patch, px, py, (x0, y0, x1, y1), k in cuts:
    m = Image.new('L', patch.size, 0); ImageDraw.Draw(m).rectangle((46, 46, patch.width - 46, patch.height - 46), fill=255); m = m.filter(ImageFilter.GaussianBlur(22))
    out.paste(patch, (px, py), m)
out.save('/home/claude/hero_c_full.png')
out.resize((2560, 1086), Image.LANCZOS).save('assets/v28/plate_c2.webp', quality=86, method=6)
bare.crop((2000, 0, 4150, 2688)).resize((1080, 1350), Image.LANCZOS).save('assets/v28/plate_c2_m.webp', quality=84, method=6)
out.resize((1584, 672), Image.LANCZOS).save('/tmp/claude-0/-home-claude/e7527494-abf1-5934-866f-fc04bae11c7b/scratchpad/plate_c2.jpg', quality=88)
out.crop((1100, 150, 2300, 1500)).resize((800, 900), Image.LANCZOS).save('/tmp/claude-0/-home-claude/e7527494-abf1-5934-866f-fc04bae11c7b/scratchpad/plate_c2_zoom.jpg', quality=90)
