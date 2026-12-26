#!/usr/bin/env python3
"""案B（シネマティック・グラスモーフィズム型）の描画部品。2026-12-26 大島さん決定。

参照: /workspace/youtube-video-uiux/plan-B.src.html
  ガラス面  background rgba(18,20,28,.42) / backdrop blur / 枠 1px rgba(255,255,255,.22)
            / 影 0 10px 30px rgba(0,0,0,.25)
  ひろゆき   「モノトーンのガラスに赤の一点。問いを細いセリフ体で静かに提示」

すりガラスは、カードの下の映像を ffmpeg でぼかしてから、半透明の板・枠・文字を
重ねて作る。ぼかす場所は cards の矩形から作ったマスクで指定する。
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

GLASS_RGB = (18, 20, 28)
GLASS_ALPHA = 118            # ≈ .46
GLASS_BORDER = (255, 255, 255, 64)
ACCENT = (226, 60, 60)       # ひろゆきの赤の一点
WHITE = (255, 255, 255)
SOFT = (226, 230, 238)
MUTED = (176, 184, 196)

SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SERIF_R = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"


def serif(size: int, regular: bool = False) -> ImageFont.FreeTypeFont:
    p = SERIF_R if regular else SERIF
    if Path(p).exists():
        return ImageFont.truetype(p, size, index=0)
    from scripts.draw import pick_font
    return pick_font(size)


def rounded_mask(size: tuple[int, int], box: tuple[int, int, int, int], radius: int) -> Image.Image:
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius=radius, fill=255)
    return m


def glass_panel(img: Image.Image, box: tuple[int, int, int, int], radius: int,
                alpha: int = GLASS_ALPHA, border: bool = True, shadow: bool = True) -> None:
    """半透明のガラス板を img（RGBA）に描く。下の映像のぼかしは ffmpeg 側で行う。"""
    x0, y0, x1, y1 = box
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 10, x1, y1 + 14), radius=radius,
                                             fill=(0, 0, 0, 90))
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        img.alpha_composite(sh)
    panel = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(panel)
    d.rounded_rectangle(box, radius=radius, fill=(*GLASS_RGB, alpha))
    if border:
        d.rounded_rectangle(box, radius=radius, outline=GLASS_BORDER, width=2)
        # 上辺の内側に細いハイライト。ガラスの縁の反射
        d.line([(x0 + radius, y0 + 2), (x1 - radius, y0 + 2)], fill=(255, 255, 255, 40), width=2)
    img.alpha_composite(panel)


def blur_mask(size: tuple[int, int], cards: list[tuple[tuple[int, int, int, int], int]]) -> Image.Image:
    """カードの下をぼかすためのマスク（L）。"""
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    for box, radius in cards:
        d.rounded_rectangle(box, radius=radius, fill=255)
    return m


def text_w(d: ImageDraw.ImageDraw, s: str, f: ImageFont.FreeTypeFont) -> int:
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]


def draw_tracked(d: ImageDraw.ImageDraw, xy: tuple[int, int], s: str, f: ImageFont.FreeTypeFont,
                 fill, tracking: float = 0.12) -> int:
    """字間を空けて描く。描いた幅を返す。"""
    x, y = xy
    gap = f.size * tracking
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill)
        x += text_w(d, ch, f) + gap
    return int(x - xy[0])
