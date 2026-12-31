"""タグラインの文字を輪郭（SVG のパス）にして、tagline_path.py に書き出す。

    python brand/outline_tagline.py <NotoSansJP-VF.ttf のパス>

fontTools と、Noto Sans JP の可変フォント（TrueType）が要る。文言・書体・大きさを変えるときだけ使う。
generate.py は書き出した輪郭を読むので、フォントも fontTools も要らない。
"""

from __future__ import annotations

import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

LINES = ("その条文、", "いつから？ なぜ？")
WEIGHT = 700
SIZE = 76                   # 1500×500 基準座標での文字の大きさ
X = 100                     # 左端
BASELINES = (165, 275)      # 各行のベースライン


def main() -> None:
    font = TTFont(sys.argv[1])
    glyphs, cmap = font.getGlyphSet(location={"wght": WEIGHT}), font.getBestCmap()
    scale = SIZE / font["head"].unitsPerEm
    pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.1f}".removesuffix(".0"))
    for line, baseline in zip(LINES, BASELINES, strict=True):
        x = X
        for ch in line:
            glyph = glyphs[cmap[ord(ch)]]
            glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, baseline)))
            x += glyph.width * scale
        print(f"{line}: x={X}〜{x:.0f}")
    (Path(__file__).resolve().parent / "tagline_path.py").write_text(
        '"""タグラインの輪郭。outline_tagline.py が書き出す（手で直さない）。"""\n\n'
        f"TAGLINE = {''.join(LINES)!r}\n"
        "TAGLINE_PATH = (\n"
        + "".join(f'    "M{part}"\n' for part in pen.getCommands().split("M")[1:])
        + ")\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
