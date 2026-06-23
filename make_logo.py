#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Japanese Furigana / Kana Converter API のロゴ(500x500 PNG)を生成。
コンセプト: 漢字「漢字」+ その上に小さくふりがな「かんじ」= ふりがな変換を直球で表す。"""
import os
from PIL import Image, ImageDraw, ImageFont

W = 500
VIOLET = (124, 58, 237, 255)    # #7C3AED 背景
WHITE = (255, 255, 255, 255)

# Windows の日本語フォントを順に試す
FONT_CANDIDATES = [
    "C:/Windows/Fonts/meiryob.ttc", "C:/Windows/Fonts/meiryo.ttc",
    "C:/Windows/Fonts/YuGothB.ttc", "C:/Windows/Fonts/yugothb.ttc",
    "C:/Windows/Fonts/msgothic.ttc", "C:/Windows/Fonts/msmincho.ttc",
]


def _font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle([0, 0, W - 1, W - 1], radius=112, fill=VIOLET)


def _centered(text, font, cy):
    bbox = d.textbbox((0, 0), text, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((W - w) / 2 - bbox[0], cy - h / 2 - bbox[1]), text, font=font, fill=WHITE)


_centered("かんじ", _font(96), 175)     # ふりがな(ルビ)
_centered("漢字", _font(190), 320)      # 漢字(本文)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "furigana_logo.png")
img.save(out)
print("saved:", out, img.size)
