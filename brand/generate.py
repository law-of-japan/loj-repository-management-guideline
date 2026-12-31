"""LoJ（Law of Japan）のアイコンとヘッダー画像を生成する。

    python brand/generate.py

Pillow 9.1 以降が要る。出力先は、このスクリプトと同じディレクトリ（brand/）。
"""

from __future__ import annotations

import math
import re
from pathlib import Path
from PIL import Image, ImageDraw

from tagline_path import TAGLINE, TAGLINE_PATH

OUT = Path(__file__).resolve().parent

# DADS（デジタル庁デザインシステム）のトークンに合わせた配色
NAVY = "#00428c"    # --color-primitive-light-blue-1000（主色：地色・縦線）
SKY = "#97d3ff"     # --color-primitive-light-blue-300（補助色：過去の版・版の鎖）
WHITE = "#ffffff"   # --color-neutral-white（前景：今の版・現在ノード）


def blend(hex1: str, hex2: str, t: float) -> str:
    c1 = tuple(int(hex1[i:i + 2], 16) for i in (1, 3, 5))
    c2 = tuple(int(hex2[i:i + 2], 16) for i in (1, 3, 5))
    c = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    return f"#{c[0]:02x}{c[1]:02x}{c[2]:02x}"


# アイコンの共通ジオメトリ（512×512 基準座標）
ICON_SIZE = 512
ICON_SCALE = 4      # 2048×2048 で描画して縮小する
ICON_RADIUS = 64    # favicon 用の角丸半径
ICON_RECTS = (
    # (x, y, w, h, rx, fill)
    (98, 84, 14, 344, 7, SKY),          # 版の鎖の縦線
    (192, 84, 224, 302, 19, SKY),       # 過去の版（背面の頁）
    (148, 126, 225, 302, 19, WHITE),    # 今の版（前面の頁）
)
ICON_CIRCLES = (
    # (cx, cy, r, fill)
    (105, 171, 18, SKY),                # 過去の版のノード
    (105, 341, 18, WHITE),              # 今の版のノード
)
ICON_BARS = (
    # 縦書きの縦線3本（上揃え・左端のみ短め）
    (201.25, 177, 13.5, 153, 6.75, NAVY),
    (253.75, 177, 13.5, 200, 6.75, NAVY),
    (306.25, 177, 13.5, 200, 6.75, NAVY),
)
ICO_SIZES = [(16, 16), (24, 24), (32, 32), (48, 48)]

# ヘッダーの共通色・ジオメトリ（1500×500 基準座標）
# 左上にタグライン、右に版の鎖と頁を置く。左下は X の丸アイコンが重なるので空ける。
# 装飾線・背面頁の中間色は、主色（NAVY）と補助色（SKY）等を混色して作る
HEADER_W, HEADER_H = 1500, 500
HEADER_SCALE = 2    # 3000×1000 で描画して縮小する
HEADER_GRID_STEP = 150
HEADER_GRID_COLOR = blend(NAVY, "#0a57ad", 0.32)
HEADER_RAIL = (790, 245.5, 660, 9, 4.5, blend(NAVY, SKY, 0.58))
HEADER_PAST_NODES = (
    (815, 250, 11, blend(NAVY, SKY, 0.50)),
    (855, 250, 11, blend(NAVY, SKY, 0.75)),
    (892, 250, 11, SKY),
)
HEADER_PAGE_W, HEADER_PAGE_H, HEADER_PAGE_R = 185, 252, 17
HEADER_PAGES = (
    (925, 100, blend(NAVY, "#1d6bc2", 0.55)),
    (1012, 111, blend(NAVY, SKY, 0.48)),
    (1099, 122, SKY),
    (1186, 133, WHITE),
)
HEADER_BARS = (
    (1230, 175.5, 11, 126, 5.5, NAVY),
    (1273, 175.5, 11, 166.5, 5.5, NAVY),
    (1315.5, 175.5, 11, 166.5, 5.5, NAVY),
)
HEADER_END_NODES = (
    (1412, 250, 23, blend(NAVY, SKY, 0.42)),
    (1412, 250, 14, WHITE),
)


def _fmt(n: int | float) -> str:
    return str(int(n)) if float(n).is_integer() else f"{n:g}"


def _draw_rect(d: ImageDraw.ImageDraw, rect: tuple[float, float, float, float, float, str], scale: int) -> None:
    x, y, w, h, r, fill = rect
    x0, y0 = round(x * scale), round(y * scale)
    x1, y1 = round((x + w) * scale), round((y + h) * scale)
    d.rounded_rectangle([x0, y0, x1, y1], radius=round(r * scale), fill=fill)


def _draw_circle(d: ImageDraw.ImageDraw, circle: tuple[float, float, float, str], scale: int) -> None:
    cx, cy, r, fill = circle
    cx_s, cy_s, r_s = round(cx * scale), round(cy * scale), round(r * scale)
    d.ellipse([cx_s - r_s, cy_s - r_s, cx_s + r_s, cy_s + r_s], fill=fill)


def _path_contours(path: str, steps: int = 12) -> list[list[tuple[float, float]]]:
    """SVG のパス（M・L・H・V・Q・Z の絶対座標）を、輪郭ごとの折れ線にする。"""
    contours: list[list[tuple[float, float]]] = []
    for cmd, args in re.findall(r"([A-Z])([^A-Z]*)", path):
        n = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", args)]
        if cmd == "M":
            contours.append(list(zip(n[::2], n[1::2])))    # 二つ目からの座標は、L の省略
        elif cmd == "L":
            contours[-1] += zip(n[::2], n[1::2])
        elif cmd == "H":
            contours[-1].append((n[-1], contours[-1][-1][1]))
        elif cmd == "V":
            contours[-1].append((contours[-1][-1][0], n[-1]))
        elif cmd == "Q":
            for cx, cy, x, y in zip(*(n[i::4] for i in range(4))):
                x0, y0 = contours[-1][-1]
                contours[-1] += [
                    ((1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x,
                     (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y)
                    for t in (i / steps for i in range(1, steps + 1))
                ]
        elif cmd != "Z":
            raise ValueError(f"対応していないパスの命令: {cmd}")
    return contours


def _path_mask(path: str, size: tuple[int, int], scale: int = 8) -> Image.Image:
    """パスを塗った濃淡のマスクを作る。

    可変フォントの輪郭は自分自身と交わるので、SVG の既定と同じ nonzero の規則で、走査線ごとに塗る。
    （Pillow の polygon は交わった所が抜ける）
    """
    mask = Image.new("L", (size[0] * scale, size[1] * scale), 0)
    d = ImageDraw.Draw(mask)
    crossings: dict[int, list[tuple[float, int]]] = {}
    for c in _path_contours(path):
        for (x0, y0), (x1, y1) in zip(c, c[1:] + c[:1]):
            if y0 == y1:
                continue
            turn = 1 if y0 < y1 else -1
            top, bottom = sorted((y0 * scale, y1 * scale))
            for row in range(math.ceil(top - 0.5), math.ceil(bottom - 0.5)):
                t = ((row + 0.5) / scale - y0) / (y1 - y0)
                crossings.setdefault(row, []).append(((x0 + (x1 - x0) * t) * scale, turn))
    for row, points in crossings.items():
        points.sort()
        winding = 0
        for (x, turn), (next_x, _) in zip(points, points[1:]):
            winding += turn
            first, last = math.ceil(x - 0.5), math.ceil(next_x - 0.5) - 1
            if winding and first <= last:
                d.line([first, row, last, row], fill=255)
    return mask.resize(size, Image.Resampling.BOX)


def _svg_rect(rect: tuple[float, float, float, float, float, str]) -> str:
    x, y, w, h, r, fill = rect
    return (f'  <rect x="{_fmt(x)}" y="{_fmt(y)}" width="{_fmt(w)}" '
            f'height="{_fmt(h)}" rx="{_fmt(r)}" fill="{fill}"/>')


def _svg_circle(circle: tuple[float, float, float, str]) -> str:
    cx, cy, r, fill = circle
    return f'  <circle cx="{_fmt(cx)}" cy="{_fmt(cy)}" r="{_fmt(r)}" fill="{fill}"/>'


def icon_svg(rounded: bool) -> str:
    rx_attr = f' rx="{ICON_RADIUS}"' if rounded else ""
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ICON_SIZE} {ICON_SIZE}" '
        f'width="{ICON_SIZE}" height="{ICON_SIZE}">',
        f'  <rect width="{ICON_SIZE}" height="{ICON_SIZE}"{rx_attr} fill="{NAVY}"/>',
        *(_svg_rect(r) for r in ICON_RECTS),
        *(_svg_circle(c) for c in ICON_CIRCLES),
        *(_svg_rect(r) for r in ICON_BARS),
        "</svg>",
    ]
    return "\n".join(lines) + "\n"


def render_icon_master(rounded: bool = False) -> Image.Image:
    s = ICON_SIZE * ICON_SCALE
    if rounded:
        img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, s - 1, s - 1], radius=ICON_RADIUS * ICON_SCALE, fill=NAVY)
    else:
        img = Image.new("RGB", (s, s), NAVY)
        d = ImageDraw.Draw(img)

    for rect in ICON_RECTS:
        _draw_rect(d, rect, ICON_SCALE)
    for circle in ICON_CIRCLES:
        _draw_circle(d, circle, ICON_SCALE)
    for bar in ICON_BARS:
        _draw_rect(d, bar, ICON_SCALE)
    return img


def header_svg() -> str:
    grid_lines = [
        f'  <line x1="{gx}" y1="0" x2="{gx}" y2="{HEADER_H}" stroke="{HEADER_GRID_COLOR}" stroke-width="1"/>'
        for gx in range(HEADER_GRID_STEP, HEADER_W, HEADER_GRID_STEP)
    ]
    page_rects = [
        _svg_rect((x, y, HEADER_PAGE_W, HEADER_PAGE_H, HEADER_PAGE_R, fill))
        for x, y, fill in HEADER_PAGES
    ]
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {HEADER_W} {HEADER_H}" '
        f'width="{HEADER_W}" height="{HEADER_H}" role="img">',
        f'  <title>LoJ（Law of Japan） {TAGLINE}</title>',
        f'  <rect width="{HEADER_W}" height="{HEADER_H}" fill="{NAVY}"/>',
        *grid_lines,
        _svg_rect(HEADER_RAIL),
        *(_svg_circle(c) for c in HEADER_PAST_NODES),
        *page_rects,
        *(_svg_rect(b) for b in HEADER_BARS),
        *(_svg_circle(c) for c in HEADER_END_NODES),
        f'  <path d="{TAGLINE_PATH}" fill="{WHITE}"/>',
        "</svg>",
    ]
    return "\n".join(lines) + "\n"


def render_header() -> Image.Image:
    w, h = HEADER_W * HEADER_SCALE, HEADER_H * HEADER_SCALE
    img = Image.new("RGB", (w, h), NAVY)
    d = ImageDraw.Draw(img)

    for gx in range(HEADER_GRID_STEP * HEADER_SCALE, w, HEADER_GRID_STEP * HEADER_SCALE):
        d.line([gx, 0, gx, h], fill=HEADER_GRID_COLOR, width=HEADER_SCALE)

    _draw_rect(d, HEADER_RAIL, HEADER_SCALE)
    for circle in HEADER_PAST_NODES:
        _draw_circle(d, circle, HEADER_SCALE)
    for x, y, fill in HEADER_PAGES:
        _draw_rect(d, (x, y, HEADER_PAGE_W, HEADER_PAGE_H, HEADER_PAGE_R, fill), HEADER_SCALE)
    for bar in HEADER_BARS:
        _draw_rect(d, bar, HEADER_SCALE)
    for circle in HEADER_END_NODES:
        _draw_circle(d, circle, HEADER_SCALE)

    img = img.resize((HEADER_W, HEADER_H), Image.Resampling.LANCZOS)
    img.paste(WHITE, (0, 0, HEADER_W, HEADER_H), _path_mask(TAGLINE_PATH, img.size))
    return img


def main() -> None:
    (OUT / "icon.svg").write_text(icon_svg(rounded=False), encoding="utf-8", newline="\n")
    (OUT / "favicon.svg").write_text(icon_svg(rounded=True), encoding="utf-8", newline="\n")

    master_sq = render_icon_master(rounded=False)
    for fname, size in (
        ("github-org-icon-1024.png", 1024),
        ("icon-512.png", 512),
        ("icon-192.png", 192),
        ("apple-touch-icon.png", 180),
    ):
        master_sq.resize((size, size), Image.Resampling.LANCZOS).save(OUT / fname, optimize=True)

    master_rd = render_icon_master(rounded=True)
    master_rd.resize((32, 32), Image.Resampling.LANCZOS).save(OUT / "favicon-32x32.png", optimize=True)
    master_rd.resize((16, 16), Image.Resampling.LANCZOS).save(OUT / "favicon-16x16.png", optimize=True)
    master_rd.save(OUT / "favicon.ico", format="ICO", sizes=ICO_SIZES)

    (OUT / "twitter-header.svg").write_text(header_svg(), encoding="utf-8", newline="\n")
    render_header().save(OUT / "twitter-header-1500x500.png", optimize=True)


if __name__ == "__main__":
    main()
