"""LoJ（Law of Japan）のアイコンとヘッダー画像を生成する。

    python brand/generate.py

Pillow が要る。出力先は、このスクリプトと同じディレクトリ（brand/）。
"""

from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw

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


def icon_svg(rounded: bool) -> str:
    rx_attr = ' rx="64"' if rounded else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">\n'
        f'  <rect width="512" height="512"{rx_attr} fill="{NAVY}"/>\n'
        f'  <rect x="98" y="84" width="14" height="344" rx="7" fill="{SKY}"/>\n'
        f'  <rect x="192" y="84" width="224" height="302" rx="19" fill="{SKY}"/>\n'
        f'  <rect x="148" y="126" width="225" height="302" rx="19" fill="{WHITE}"/>\n'
        f'  <circle cx="105" cy="171" r="18" fill="{SKY}"/>\n'
        f'  <circle cx="105" cy="341" r="18" fill="{WHITE}"/>\n'
        f'  <rect x="201.25" y="177" width="13.5" height="153" rx="6.75" fill="{NAVY}"/>\n'
        f'  <rect x="253.75" y="177" width="13.5" height="200" rx="6.75" fill="{NAVY}"/>\n'
        f'  <rect x="306.25" y="177" width="13.5" height="200" rx="6.75" fill="{NAVY}"/>\n'
        f'</svg>\n'
    )


def render_icon_master(rounded: bool = False) -> Image.Image:
    # 512 viewBox の 4 倍（2048×2048）で描いてから縮小し、輪郭を滑らかにする
    S = 2048
    if rounded:
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=256, fill=NAVY)
    else:
        img = Image.new("RGB", (S, S), NAVY)
        d = ImageDraw.Draw(img)

    d.rounded_rectangle([392, 336, 448, 1712], radius=28, fill=SKY)
    d.rounded_rectangle([768, 336, 1664, 1544], radius=76, fill=SKY)
    d.rounded_rectangle([592, 504, 1492, 1712], radius=76, fill=WHITE)
    d.ellipse([420 - 72, 684 - 72, 420 + 72, 684 + 72], fill=SKY)
    d.ellipse([420 - 72, 1364 - 72, 420 + 72, 1364 + 72], fill=WHITE)
    d.rounded_rectangle([805, 708, 859, 1320], radius=27, fill=NAVY)
    d.rounded_rectangle([1015, 708, 1069, 1508], radius=27, fill=NAVY)
    d.rounded_rectangle([1225, 708, 1279, 1508], radius=27, fill=NAVY)
    return img


def header_svg() -> str:
    grid_c = blend(NAVY, "#0a57ad", 0.32)
    rail_c = blend(NAVY, SKY, 0.58)
    node0_c = blend(NAVY, SKY, 0.50)
    node1_c = blend(NAVY, SKY, 0.75)
    page0_c = blend(NAVY, "#1d6bc2", 0.55)
    page1_c = blend(NAVY, SKY, 0.48)
    ring_c = blend(NAVY, SKY, 0.42)

    grid_lines = "\n".join(
        f'  <line x1="{gx}" y1="0" x2="{gx}" y2="500" stroke="{grid_c}" stroke-width="1"/>'
        for gx in range(150, 1500, 150)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 500" width="1500" height="500">\n'
        f'  <rect width="1500" height="500" fill="{NAVY}"/>\n'
        f'{grid_lines}\n'
        f'  <rect x="130" y="245.5" width="1240" height="9" rx="4.5" fill="{rail_c}"/>\n'
        f'  <circle cx="210" cy="250" r="11" fill="{node0_c}"/>\n'
        f'  <circle cx="370" cy="250" r="11" fill="{node1_c}"/>\n'
        f'  <circle cx="480" cy="250" r="11" fill="{SKY}"/>\n'
        f'  <rect x="540" y="87" width="185" height="252" rx="17" fill="{page0_c}"/>\n'
        f'  <rect x="710" y="103" width="185" height="252" rx="17" fill="{page1_c}"/>\n'
        f'  <rect x="880" y="119" width="185" height="252" rx="17" fill="{SKY}"/>\n'
        f'  <rect x="1050" y="135" width="185" height="252" rx="17" fill="{WHITE}"/>\n'
        f'  <rect x="1094" y="177.5" width="11" height="126" rx="5.5" fill="{NAVY}"/>\n'
        f'  <rect x="1137" y="177.5" width="11" height="166.5" rx="5.5" fill="{NAVY}"/>\n'
        f'  <rect x="1179.5" y="177.5" width="11" height="166.5" rx="5.5" fill="{NAVY}"/>\n'
        f'  <circle cx="1320" cy="250" r="23" fill="{ring_c}"/>\n'
        f'  <circle cx="1320" cy="250" r="14" fill="{WHITE}"/>\n'
        f'</svg>\n'
    )


def render_header() -> Image.Image:
    # 1500×500 の 2 倍（3000×1000）で描いてから縮小する
    W, H = 3000, 1000
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    grid_c = blend(NAVY, "#0a57ad", 0.32)
    for gx in range(300, W, 300):
        d.line([gx, 0, gx, H], fill=grid_c, width=2)

    ty = 500
    rail_c = blend(NAVY, SKY, 0.58)
    d.rounded_rectangle([260, ty - 9, 2740, ty + 9], radius=9, fill=rail_c)

    for i, nx in enumerate((420, 740)):
        nc = blend(NAVY, SKY, 0.5 + 0.25 * i)
        d.ellipse([nx - 22, ty - 22, nx + 22, ty + 22], fill=nc)
    d.ellipse([960 - 22, ty - 22, 960 + 22, ty + 22], fill=SKY)

    pw, ph, pr = 370, 504, 34
    pages = (
        (1080, 174, blend(NAVY, "#1d6bc2", 0.55), None),
        (1420, 206, blend(NAVY, SKY, 0.48), None),
        (1760, 238, SKY, None),
        (2100, 270, WHITE, NAVY),
    )
    for px, py, pfill, pbar in pages:
        d.rounded_rectangle([px, py, px + pw, py + ph], radius=pr, fill=pfill)
        if pbar:
            bw = int(pw * 0.062)
            br = bw // 2
            top = py + int(ph * 0.17)
            bot_long = py + int(ph * 0.83)
            bot_short = py + int(ph * 0.67)
            xs = (px + int(pw * 0.27), px + int(pw * 0.50), px + int(pw * 0.73))
            for i, bx in enumerate(xs):
                bot = bot_short if i == 0 else bot_long
                d.rounded_rectangle([bx - bw // 2, top, bx + bw // 2, bot], radius=br, fill=pbar)

    nx_end = 2640
    ring_c = blend(NAVY, SKY, 0.42)
    d.ellipse([nx_end - 46, ty - 46, nx_end + 46, ty + 46], fill=ring_c)
    d.ellipse([nx_end - 28, ty - 28, nx_end + 28, ty + 28], fill=WHITE)

    return img.resize((1500, 500), Image.Resampling.LANCZOS)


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
    im48 = master_rd.resize((48, 48), Image.Resampling.LANCZOS)
    im32 = master_rd.resize((32, 32), Image.Resampling.LANCZOS)
    im16 = master_rd.resize((16, 16), Image.Resampling.LANCZOS)
    im32.save(OUT / "favicon-32x32.png", optimize=True)
    im16.save(OUT / "favicon-16x16.png", optimize=True)
    im48.save(OUT / "favicon.ico", format="ICO", append_images=[im32, im16])

    (OUT / "twitter-header.svg").write_text(header_svg(), encoding="utf-8", newline="\n")
    render_header().save(OUT / "twitter-header-1500x500.png", optimize=True)


if __name__ == "__main__":
    main()
