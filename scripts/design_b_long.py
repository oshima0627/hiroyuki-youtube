#!/usr/bin/env python3
"""長尺（16:9）の案B（シネマティック・グラスモーフィズム型）描画。2026-12-26。

  上のバー     半透明ガラス。左に赤い点とチャンネル表記、右に極細のチャプター進捗
               （1.5px 相当の線と点。いまの場面の点だけ赤く大きい）
  見出しカード 冒頭6秒は場面の見出しをガラスカードで大きく、その後は細いガラスバー
  解説板       直前の本編フレームをぼかして暗く敷き、中央にガラスの解説カード
  問いかけ     セリフ体で静かに出す（案Bのひろゆき方針）
"""

from __future__ import annotations

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from scripts.draw import pick_font, wrap
from scripts.engagement import split_question
from scripts.glass import (ACCENT, GLASS_RGB, MUTED, SOFT, WHITE, draw_tracked,
                           glass_panel, serif, text_w)
from scripts.telop import layout_question

W, H = 1920, 1080
M = 48                      # 外周の余白
BAR_Y, BAR_H = 36, 92
CHANNEL = "ひろゆき解説ch【切り抜き】"


def chapter_labels(n: int) -> list[str]:
    return ["導入"] + [f"場面 {i}" for i in range(2, n + 1)] if n > 1 else ["本編"]


def draw_top_bar(img: Image.Image, chapters: int, current: int, progress: float = 0.0) -> None:
    """上のガラスバー。current は 0 始まりの場面番号。progress はその場面内の進み（0〜1）。"""
    box = (M, BAR_Y, W - M, BAR_Y + BAR_H)
    glass_panel(img, box, 24, alpha=120)
    d = ImageDraw.Draw(img)
    cy = BAR_Y + BAR_H // 2
    d.ellipse([M + 34, cy - 9, M + 52, cy + 9], fill=(*ACCENT, 255))
    f = pick_font(32)
    draw_tracked(d, (M + 68, cy - 22), CHANNEL, f, (*WHITE, 245), 0.06)

    if chapters <= 0:
        return
    labels = chapter_labels(chapters)
    fl = pick_font(24)
    # 右側にチャプター。点の間隔は 150px、ラベルは点の下
    span = min(170, 900 // max(1, chapters))
    right = W - M - 60
    xs = [right - span * (chapters - 1 - i) for i in range(chapters)]
    ly = cy - 16
    if chapters > 1:
        d.line([(xs[0], ly), (xs[-1], ly)], fill=(255, 255, 255, 90), width=3)
        # 済んだところまで赤の細線
        done_x = xs[min(current, chapters - 1)]
        if current < chapters - 1:
            done_x += span * max(0.0, min(1.0, progress))
        if done_x > xs[0]:
            d.line([(xs[0], ly), (done_x, ly)], fill=(*ACCENT, 255), width=3)
    for i, x in enumerate(xs):
        if i == current:
            d.ellipse([x - 15, ly - 15, x + 15, ly + 15], fill=(*ACCENT, 70))
            d.ellipse([x - 9, ly - 9, x + 9, ly + 9], fill=(*ACCENT, 255), outline=(*WHITE, 255), width=2)
        elif i < current:
            d.ellipse([x - 6, ly - 6, x + 6, ly + 6], fill=(*ACCENT, 230))
        else:
            d.ellipse([x - 6, ly - 6, x + 6, ly + 6], fill=(255, 255, 255, 120),
                      outline=(255, 255, 255, 200), width=2)
        lab = labels[i]
        lw = text_w(d, lab, fl)
        col = (*WHITE, 245) if i == current else (255, 255, 255, 170)
        d.text((x - lw // 2, ly + 18), lab, font=fl, fill=col)


def render_lower_third(title: str, index: int, chapters: int) -> Image.Image:
    """場面の冒頭6秒に出す見出しのガラスカード。"""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_top_bar(img, chapters, index)
    d = ImageDraw.Draw(img)
    max_w = 1180
    size = 60
    while size > 36:
        ft = pick_font(size)
        if text_w(d, title, ft) <= max_w:
            break
        size -= 2
    ft = pick_font(size)
    lines = [title] if text_w(d, title, ft) <= max_w else wrap(d, title, ft, max_w)[:2]
    lh = int(ft.size * 1.3)
    tw = max(text_w(d, ln, ft) for ln in lines)
    x0, y0 = M, BAR_Y + BAR_H + 22
    box = (x0, y0, x0 + max(520, tw + 64), y0 + 26 + 40 + len(lines) * lh + 22)
    glass_panel(img, box, 26, alpha=128)
    d = ImageDraw.Draw(img)
    fs = pick_font(26)
    lab = f"場面 {index + 1:02d}"
    d.text((x0 + 32, y0 + 24), lab, font=fs, fill=(*ACCENT, 255))
    y = y0 + 26 + 40
    for ln in lines:
        d.text((x0 + 32, y), ln, font=ft, fill=(*WHITE, 255))
        y += lh
    img.info["card"] = box
    return img


def render_top_bar_slim(title: str, index: int, chapters: int) -> Image.Image:
    """場面の途中ずっと出す細い見出し。どのフレームがサムネイル候補になっても質問文が読める。"""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_top_bar(img, chapters, index)
    d = ImageDraw.Draw(img)
    fs = pick_font(26)
    ft = pick_font(38)
    lab = f"場面 {index + 1:02d}"
    lw = text_w(d, lab, fs)
    max_w = 1100
    while ft.size > 26 and text_w(d, title, ft) > max_w:
        ft = pick_font(ft.size - 2)
    tw = text_w(d, title, ft)
    x0, y0 = M, BAR_Y + BAR_H + 18
    box = (x0, y0, x0 + 28 + lw + 22 + tw + 32, y0 + 70)
    glass_panel(img, box, 20, alpha=120)
    d = ImageDraw.Draw(img)
    d.text((x0 + 28, y0 + 20), lab, font=fs, fill=(*ACCENT, 255))
    d.text((x0 + 28 + lw + 22, y0 + 12), title, font=ft, fill=(*WHITE, 255))
    return img


def blurred_backdrop(still: Image.Image | None) -> Image.Image:
    if still is None:
        bg = Image.new("RGB", (W, H), (14, 17, 22))
    else:
        bg = still.convert("RGB")
        sc = max(W / bg.width, H / bg.height)
        bg = bg.resize((int(bg.width * sc) + 1, int(bg.height * sc) + 1))
        l = (bg.width - W) // 2
        t = (bg.height - H) // 2
        bg = bg.crop((l, t, l + W, t + H)).filter(ImageFilter.GaussianBlur(34))
        bg = ImageEnhance.Brightness(bg).enhance(0.42)
        bg = ImageEnhance.Color(bg).enhance(0.8)
    # 周辺を少し暗く
    ov = Image.new("RGBA", (W, H), (8, 10, 16, 0))
    od = ImageDraw.Draw(ov)
    for y in range(H):
        a = int(90 * abs(y - H / 2) / (H / 2))
        od.line([(0, y), (W, y)], fill=(8, 10, 16, a))
    return Image.alpha_composite(bg.convert("RGBA"), ov)


def render_note(note: str, still: Image.Image | None, chapters: int, current: int,
                label: str = "解説", bottom: int | None = None) -> Image.Image:
    """解説板。ぼかした本編の上に、ガラスの解説カードを置く。全文を出す。"""
    img = blurred_backdrop(still)
    draw_top_bar(img, chapters, current, progress=1.0)
    d = ImageDraw.Draw(img)
    area_bottom = H - 60 if bottom is None else bottom
    top_limit = BAR_Y + BAR_H + 36
    card_w = 1560
    pad_x, pad_y = 72, 48
    inner_w = card_w - pad_x * 2 - 28
    avail = area_bottom - top_limit
    size = 52
    while True:
        f = pick_font(size)
        lines = wrap(d, note, f, inner_w)
        lh = int(size * 1.46)
        need = pad_y * 2 + 52 + len(lines) * lh + 50
        if need <= avail or size <= 28:
            break
        size -= 2
    card_h = min(avail, need)
    x0 = (W - card_w) // 2
    y0 = top_limit + max(0, (avail - card_h) // 2)
    box = (x0, y0, x0 + card_w, y0 + card_h)
    glass_panel(img, box, 32, alpha=150)
    d = ImageDraw.Draw(img)
    fs = pick_font(28)
    draw_tracked(d, (x0 + pad_x + 28, y0 + pad_y - 4), label, fs, (*ACCENT, 255), 0.14)
    y = y0 + pad_y + 52
    block_top = y
    block_h = len(lines) * lh
    # 赤い細い縦線（赤の一点）
    d.rounded_rectangle([x0 + pad_x, block_top + 6, x0 + pad_x + 6, block_top + block_h - 10],
                        radius=3, fill=(*ACCENT, 255))
    for ln in lines:
        d.text((x0 + pad_x + 28, y), ln, font=f, fill=(*WHITE, 255))
        y += lh
    fn = pick_font(26)
    d.text((x0 + pad_x + 28, min(y + 12, box[3] - 40)), "※この解説は編集側による補足です",
           font=fn, fill=(*MUTED, 255))
    return img.convert("RGB")


def render_question_band(question: str, cta: str = "あなたの反論をコメントで") -> Image.Image:
    """冒頭カードや最初の解説板に重ねる問いかけのガラス帯。"""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fq = serif(60)
    while fq.size > 36 and text_w(d, question, fq) > 1500:
        fq = serif(fq.size - 2)
    lines = [question] if text_w(d, question, fq) <= 1500 else wrap(d, question, fq, 1500)[:2]
    lh = int(fq.size * 1.3)
    tw = max(text_w(d, ln, fq) for ln in lines)
    card_w = min(1760, max(900, tw + 120))
    card_h = 36 + len(lines) * lh + 58
    x0 = (W - card_w) // 2
    y0 = 800
    box = (x0, y0, x0 + card_w, y0 + card_h)
    glass_panel(img, box, 30, alpha=170)
    d = ImageDraw.Draw(img)
    y = y0 + 30
    for ln in lines:
        lw = text_w(d, ln, fq)
        d.text(((W - lw) // 2, y), ln, font=fq, fill=(*WHITE, 255))
        y += lh
    fc = pick_font(36)
    cta_t = f"▶ {cta}"
    cw = text_w(d, cta_t, fc)
    d.text(((W - cw) // 2, y + 8), cta_t, font=fc, fill=(*SOFT, 255))
    return img


OUTRO_TEXT_BOTTOM = 400


def render_outro(question: str, still: Image.Image | None = None,
                 cta: str = "あなたの反論をコメントで") -> Image.Image:
    """最後の終了画面用。上に問いかけのガラスカード、下は終了画面の要素用に空ける。"""
    img = blurred_backdrop(still)
    d = ImageDraw.Draw(img)
    fq, lines = layout_question(d, question, 1560, 72, 2)
    fq = serif(fq.size)
    while fq.size > 36 and any(text_w(d, ln, fq) > 1560 for ln in lines):
        fq = serif(fq.size - 2)
    lh = int(fq.size * 1.32)
    tw = max(text_w(d, ln, fq) for ln in lines)
    card_w = min(1800, max(1000, tw + 140))
    card_h = 40 + 46 + len(lines) * lh + 66
    x0 = (W - card_w) // 2
    y0 = 44
    box = (x0, y0, x0 + card_w, min(y0 + card_h, OUTRO_TEXT_BOTTOM + 40))
    glass_panel(img, box, 32, alpha=160)
    d = ImageDraw.Draw(img)
    fl = pick_font(32)
    lab = "最後にひとつ質問です"
    lw = text_w(d, lab, fl)
    d.ellipse([W // 2 - lw // 2 - 30, y0 + 36, W // 2 - lw // 2 - 14, y0 + 52], fill=(*ACCENT, 255))
    d.text((W // 2 - lw // 2, y0 + 26), lab, font=fl, fill=(*SOFT, 255))
    y = y0 + 40 + 46
    for ln in lines:
        lw = text_w(d, ln, fq)
        d.text(((W - lw) // 2, y), ln, font=fq, fill=(*WHITE, 255))
        y += lh
    fc = pick_font(38)
    cta_t = f"▶ {cta}"
    cw = text_w(d, cta_t, fc)
    d.text(((W - cw) // 2, y + 10), cta_t, font=fc, fill=(*SOFT, 255))
    fn = pick_font(26)
    note = "ひろゆき解説ch【切り抜き】 運営者より ／ 公式チャンネルではありません"
    nw = text_w(d, note, fn)
    d.text(((W - nw) // 2, H - 56), note, font=fn, fill=(*MUTED, 230))
    return img.convert("RGB")
