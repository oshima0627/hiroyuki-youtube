#!/usr/bin/env python3
"""ショート（縦型）をビルドする。長尺と同じレシピから作る。

  python scripts/build_short.py recipes/<id>.json --dry-run
  python scripts/build_short.py recipes/<id>.json

出力は work/<id>-short/ に video.mp4 / description.txt / meta.json。

レシピの short ブロックを見る。

  "short": {
    "clip": 7,                      どのクリップを使うか（長尺の clips の添字）
    "start": 12.0, "end": 74.0,     そのクリップの中での秒。省略すると全体
    "hook": "その給料、転職先では出ません",
    "footer": "本編では仕事の相談9件に答えています"
  }

## tora-kirinuki の実測をそのまま持ち込む

  尺は60〜70秒。伸びている競合は22〜73秒で、103秒・132秒のものは0〜2再生だった
  hook は必須。縦型は冒頭2秒で離脱が決まる
  縦にトリミングして顔を大きくする。映像の占有率は伸びない原因ではなかったが、
  小さい顔で見せる理由も無い

## ひろゆき固有の事情

**画面下のスパチャのカードは切り落とす。** カードには質問文が載っているが、
縦型の小さい画面では読めないし、上下に文字を置く場所を取られる。
hook で何の話かを示すほうが速い。
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from PIL import Image, ImageDraw  # noqa: E402
from scripts.glass import blur_mask  # noqa: E402

from scripts.build_episode import resolve_source  # noqa: E402
from scripts.draw import GOLD, INK, RED, WHITE, fit_font, pick_font, wrap  # noqa: E402
from scripts.glass import ACCENT, SOFT, draw_tracked, glass_panel, serif  # noqa: E402
from scripts.engagement import CTA  # noqa: E402
from scripts.engagement import short_question  # noqa: E402
from scripts.telop import layout_question  # noqa: E402
from scripts.recipe import CREDIT, validate_short  # noqa: E402
from scripts.thumbnail import head_box  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
import os
WORK = Path(os.environ.get("HIROYUKI_WORK", ROOT / "work"))

W, H, FPS = 1080, 1920, 30
VIDEO_H = 1080           # 中央に置く映像の高さ（正方形に切る）
VIDEO_Y = (H - VIDEO_H) // 2
PAD = 56


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, capture_output=True)


def probe_duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


# ── 案B（シネマティック・グラスモーフィズム型）2026-12-26 ─────────────────
# 上下の黒帯をやめ、映像を画面いっぱいに使う。上は元の切り出しのまま鮮明に置き、
# 下は同じ映像をぼかして暗く敷く。文字は半透明のガラスカードに載せる。
#
# YouTube Shorts の UI セーフゾーン（参照モックの点線: 356x632 の画面で
# 左14・右66・上50・下110）を 1080x1920 に直した値。文字はすべてこの内側に置く。
SAFE_L, SAFE_R, SAFE_T, SAFE_B = 48, 876, 156, 1584
CARD_L, CARD_R = 56, 868
PROGRESS_Y = 160
HOOK_Y = 186
CAP_BOTTOM = 1330          # 同期字幕カードの下端
FOOT_TOP = 1356            # 長尺誘導・問いかけカードの上端
RADIUS = 36
FG_MAX_Y = 420          # 鮮明部を下げる上限


def _hook_lines(d: ImageDraw.ImageDraw, hook: str, max_w: int):
    # 1行に収まればそのまま。収まらなければ2行まで許し、それでも無理なら縮める
    for size in range(72, 43, -2):
        f = pick_font(size)
        if d.textbbox((0, 0), hook, font=f)[2] <= max_w:
            return f, [hook]
    for size in range(64, 39, -2):
        f = pick_font(size)
        lines = wrap(d, hook, f, max_w)
        if len(lines) <= 2:
            return f, lines
    f = pick_font(40)
    return f, wrap(d, hook, f, max_w)[:2]


def render_frame(hook: str, footer: str, cover: int = 0) -> tuple[Image.Image, list]:
    """常時出す重ね画（進捗バーの下地・フックのガラスカード・下の誘導カード）。

    戻り値は (透過PNG, ぼかすカードの一覧)。cover は互換のため受け取るだけで使わない
    （カードの写り込みは切り出しの下端で外す）。
    """
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cards = []

    # 進捗バーの下地（3分割の極細バー）。進み具合は ffmpeg の drawbox で描く
    for i in range(3):
        x0, x1 = _seg_bounds(i)
        d.rounded_rectangle([x0, PROGRESS_Y, x1, PROGRESS_Y + 6], radius=3,
                            fill=(255, 255, 255, 90))

    # フックのガラスカード
    inner_w = CARD_R - CARD_L - 44 * 2
    fh, lines = _hook_lines(d, hook, inner_w)
    lh = int(fh.size * 1.32)
    label_h = 44
    card_h = 30 + label_h + len(lines) * lh + 26
    box = (CARD_L, HOOK_Y, CARD_R, HOOK_Y + card_h)
    glass_panel(img, box, RADIUS)
    cards.append((box, RADIUS))
    d = ImageDraw.Draw(img)
    # ラベル: 赤の点＋チャンネル表記
    ly = HOOK_Y + 30
    d.ellipse([CARD_L + 44, ly + 10, CARD_L + 44 + 16, ly + 26], fill=(*ACCENT, 255))
    fl = pick_font(30)
    draw_tracked(d, (CARD_L + 74, ly), "ひろゆき切り抜き＋解説", fl, (*SOFT, 235), 0.10)
    y = ly + label_h
    for ln in lines:
        d.text((CARD_L + 44, y), ln, font=fh, fill=(*WHITE, 255))
        y += lh

    # 下の誘導カード（長尺の解説動画は概要欄から）
    if footer:
        ff = pick_font(42)
        fb = (CARD_L, FOOT_TOP, CARD_R, FOOT_TOP + 104)
        glass_panel(img, fb, 30)
        cards.append((fb, 30))
        d = ImageDraw.Draw(img)
        tw = d.textbbox((0, 0), footer, font=ff)[2]
        tx = (CARD_L + CARD_R) // 2 - tw // 2 + 16
        d.text((tx, FOOT_TOP + 26), footer, font=ff, fill=(*WHITE, 255))
        # 赤の小さな三角（再生の印）
        cx = tx - 40
        cy = FOOT_TOP + 52
        d.polygon([(cx - 12, cy - 16), (cx - 12, cy + 16), (cx + 14, cy)], fill=(*ACCENT, 255))

    fn = pick_font(26)
    note = "本人のチャンネルではありません"
    nw = d.textbbox((0, 0), note, font=fn)[2]
    d.text(((CARD_L + CARD_R) // 2 - nw // 2, SAFE_B - 44), note, font=fn, fill=(214, 220, 230, 210))
    return img, cards


def _seg_bounds(i: int) -> tuple[int, int]:
    gap = 10
    total = CARD_R - CARD_L
    w = (total - gap * 2) / 3
    x0 = CARD_L + i * (w + gap)
    return int(x0), int(x0 + w)


END_SEC = 3.5            # 最後の一言テロップを出す秒数
SERIES_LINE = ""  # 施策F（12/7〜12/28）。12/28 週次で「やめる」判定のため空文字にして無効化（元の文言: ひろゆきの一問一答を毎日投稿しています）


def render_end_line(question: str, cover: int = 0, end_cover: int = 0) -> tuple[Image.Image, list]:
    """最後の数秒だけ、下の誘導カードを問いかけのガラスカードに差し替える透過PNG。

    問いかけは案Bの方針どおりセリフ体で静かに出す。
    """
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    inner_w = CARD_R - CARD_L - 44 * 2
    # **全文を出す。** 2行で切ったら「イエス？ノー？」の「ノー？」が落ちた（2026-10-15）
    fq, lines = layout_question(d, question, inner_w, 56, 3, 36)
    # layout_question はゴシックで幅を測る。セリフ体は幅が少し違うので測り直す
    fq = serif(fq.size)
    while fq.size > 32 and any(d.textbbox((0, 0), ln, font=fq)[2] > inner_w for ln in lines):
        fq = serif(fq.size - 2)
    lh = int(fq.size * 1.3)
    fc = pick_font(38)
    fs = pick_font(32)
    extra = 12 + 48 + ((10 + 42) if SERIES_LINE else 0)
    card_h = 30 + len(lines) * lh + extra + 26
    top = min(FOOT_TOP, CAP_BOTTOM + 26)
    box = (CARD_L, top, CARD_R, top + card_h)
    if box[3] > SAFE_B - 56:
        box = (CARD_L, SAFE_B - 56 - card_h, CARD_R, SAFE_B - 56)
    # 下の誘導カードを隠すため、同じ場所を少し濃いガラスで置き換える
    glass_panel(img, box, 32, alpha=250)
    d = ImageDraw.Draw(img)
    y = box[1] + 30
    for ln in lines:
        tw = d.textbbox((0, 0), ln, font=fq)[2]
        d.text(((CARD_L + CARD_R) // 2 - tw // 2, y), ln, font=fq, fill=(*WHITE, 255))
        y += lh
    y += 12
    cta = f"▶ {CTA}"
    tw = d.textbbox((0, 0), cta, font=fc)[2]
    d.text(((CARD_L + CARD_R) // 2 - tw // 2, y), cta, font=fc, fill=(*SOFT, 255))
    # 施策F（2026-12-07 週次）: チャンネルの中身を1行だけ添える。登録のお願いはしない
    if SERIES_LINE:
        y += 48 + 10
        tw = d.textbbox((0, 0), SERIES_LINE, font=fs)[2]
        d.text(((CARD_L + CARD_R) // 2 - tw // 2, y), SERIES_LINE, font=fs, fill=(*SOFT, 235))
    return img, [(box, 32)]


def render_caption(text: str) -> tuple[Image.Image, tuple[int, int, int, int]]:
    """同期字幕1枚ぶんのガラスカード。下端 CAP_BOTTOM に揃える。"""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    inner_w = CARD_R - CARD_L - 36 * 2
    size = 58
    while True:
        f = pick_font(size)
        lines = wrap(d, text, f, inner_w)
        if len(lines) <= 2 or size <= 40:
            break
        size -= 2
    lines = lines[:3]
    # 2行目が1〜2文字だけになるときは、フォントを少し縮めて1行にするか、行を均す
    if len(lines) >= 2 and len(lines[-1].strip("。、？！?! ")) <= 2:
        for s2 in range(f.size - 2, 39, -2):
            f2 = pick_font(s2)
            l2 = wrap(d, text, f2, inner_w)
            if len(l2) == 1 or (len(l2) <= 2 and len(l2[-1].strip("。、？！?! ")) > 2):
                f, lines = f2, l2
                break
        else:
            if len(lines) == 2:
                t = lines[0] + lines[1]
                h = len(t) // 2
                lines = [t[:h], t[h:]]
    lh = int(f.size * 1.34)
    tw = max(d.textbbox((0, 0), ln, font=f)[2] for ln in lines)
    bw = min(CARD_R - CARD_L, tw + 72)
    bh = len(lines) * lh + 36
    x0 = (CARD_L + CARD_R) // 2 - bw // 2
    box = (x0, CAP_BOTTOM - bh, x0 + bw, CAP_BOTTOM)
    glass_panel(img, box, 28, alpha=150)
    d = ImageDraw.Draw(img)
    y = box[1] + 18
    for ln in lines:
        lw = d.textbbox((0, 0), ln, font=f)[2]
        d.text(((CARD_L + CARD_R) // 2 - lw // 2, y), ln, font=f, fill=(*WHITE, 255),
               stroke_width=1, stroke_fill=(0, 0, 0, 120))
        y += lh
    return img, box


# **1フレームで決めてはいけない。** 当初は開始3秒地点の1枚だけを測って
# クロップを固定していた。ひろゆきは前後にかなり動くので、測った瞬間は
# 顔が中央でも2秒後には枠から外れる。14本作って3本（08-20-am / 08-23-pm /
# 08-25-pm）で顔が左端で切れた（2026-08-19、コンタクトシートで確認）。
# 窓の全体を密に見て、頭部の外接矩形の**合併**を取る。
#
# **等間隔の数点では足りない。** 7点にしたらカードの写り込みが1本残った
# （08-22-pm）。この窓のカード上端を21点で測ると 650〜794px を行き来していて、
# 7点はいちばん高い 650 を踏み外していた。スパチャは短時間で差し替わるので、
# 跳ねを取りこぼすと必ずカードが入る。**1回の ffmpeg で SCAN_FPS 刻みに
# 全フレームを出して、全部見る。**
SCAN_FPS = 0.5                  # 2秒に1枚。38〜66秒の窓で19〜33枚
CARD_PAD = 8                    # カード上端からさらに空ける保険

# **縦は合併（最小・最大）で取ってはいけない。** 合併にしたら、頭がいちばん
# 下がったフレームの顎（y=671）とカードがいちばん高いフレームの上端（y=626）が
# 両立せず、14本中7本で口から下が切れた（2026-08-19、コンタクトシートで確認）。
# 一瞬の外れ値まで含めるとどちらも満たせないので、縦だけ分位点で妥協する。
# 横は合併のまま。**顔が左右にはみ出すほうが目立つ。**
P_TOP, P_CHIN, P_CARD = 0.20, 0.80, 0.20

# 分位点で外したぶんは黒帯で潰す。ただし潰しすぎると顔が隠れるので上限を置く
MAX_COVER = int(VIDEO_H * 0.14)


def _pct(values: list[int], q: float) -> int:
    v = sorted(values)
    return v[min(len(v) - 1, max(0, int(round(q * (len(v) - 1)))))]


def scan_head(src: Path, at: float, length: float,
              out: Path) -> tuple[int, int, tuple[int, int, int, int], int, int]:
    """窓全体を測り、(幅, 高さ, 頭部の合併矩形, カード上端) を返す。

    カードの上端はフレームごとに変わる（文面の長さで高さが変わる）ので、
    **一番高い位置**を採る。低いほうに合わせるとカードが写り込む。
    """
    scan = out / "_scan"
    if scan.exists():
        for old in scan.glob("*.png"):
            old.unlink()
    scan.mkdir(parents=True, exist_ok=True)
    _run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{at}", "-t", f"{length}",
          "-i", str(src), "-vf", f"fps={SCAN_FPS}", str(scan / "f%03d.png")])

    xs0, xs1, ys0, ys1, cards = [], [], [], [], []
    size = (0, 0)
    for png in sorted(scan.glob("*.png")):
        frame = Image.open(png).convert("RGB")
        size = frame.size
        hx0, hx1, hy0, hy1, card = head_box(frame)
        xs0.append(hx0), xs1.append(hx1), ys0.append(hy0), ys1.append(hy1)
        cards.append(card)
        png.unlink()
    scan.rmdir()
    if not xs0:
        raise SystemExit(f"! {src.name} からフレームを取れなかった")
    print(f"  走査 {len(cards)}枚 / カード上端 {min(cards)}〜{max(cards)}"
          f"（{int(P_CARD * 100)}%点 {_pct(cards, P_CARD)}）")
    return (size[0], size[1],
            (min(xs0), max(xs1), _pct(ys0, P_TOP), _pct(ys1, P_CHIN)),
            max(0, _pct(cards, P_CARD) - CARD_PAD), min(cards))



def dark_card_top(src: Path, at: float, length: float, out: Path) -> int | None:
    """暗いスパチャカードの上端。無ければ None。

    thumbnail.card_top は画面全体の彩度で見るので、左端にしか色が無い暗いカードを
    見落とす（2026-12-25 am は上端 816 なのに 994 と判定され、従来の黒帯の上に
    カードの左端が少し出ていた）。カード左の水色の縦線は x=20〜45 付近にあり、
    彩度が高く縦に長く続くので、その上端を探す。
    """
    scan = out / "_cardscan"
    scan.mkdir(parents=True, exist_ok=True)
    _run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{at}", "-t", f"{length}",
          "-i", str(src), "-vf", "fps=0.5", str(scan / "f%03d.png")])
    tops = []
    for png in sorted(scan.glob("*.png")):
        hsv = Image.open(png).convert("HSV")
        w, h = hsv.size
        px = hsv.load()
        rows = []
        for y in range(int(h * 0.35), h):
            cnt = 0
            for x in range(0, int(w * 0.06)):
                hh, ss, vv = px[x, y]
                if ss > 110 and vv > 110 and 120 <= hh <= 150:   # 水色〜青
                    cnt += 1
            rows.append(cnt >= 4)
        # 縦に 60px 以上続く最初の位置
        run = 0
        top = None
        for i, v in enumerate(rows):
            run = run + 1 if v else 0
            if run >= 8:
                top = int(h * 0.35) + i - run + 1
                break
        if top is not None:
            tops.append(top)
        png.unlink()
    scan.rmdir()
    return min(tops) if tops else None


def resolve_recipe(recipe: dict) -> tuple[dict, dict, str, str | None, Path]:
    """(クリップ, short, 出力ID, 親の長尺ID, 出力先) を返す。

    形式が2つある。

    1. **単体**（`plan_shorts.py` の出力）。`clip` にクリップが直接入っていて、
       1ファイル＝1本。毎日出すぶんはこちら。
    2. **埋め込み**（従来）。長尺レシピの `short.clip` が `clips` の添字。
       1レシピ1本しか出せない。EP002 がこれで出ているので読めるまま残す。
    """
    short = recipe.get("short") or {}
    if isinstance(recipe.get("clip"), dict):
        rid = recipe["id"]
        return recipe["clip"], short, rid, recipe.get("parent"), WORK / "shorts" / rid
    idx = short.get("clip", 0)
    rid = f"{recipe['id']}-short"
    return recipe["clips"][idx], short, rid, recipe["id"], WORK / rid


def build(recipe_path: Path, dry_run: bool = False, pad: float = 2.0) -> Path:
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    clip, short, rid, parent, out = resolve_recipe(recipe)
    standalone_title = recipe["title"] if isinstance(recipe.get("clip"), dict) else ""

    length_all = clip["end"] - clip["start"]
    s = float(short.get("start", 0.0))
    e = float(short.get("end", length_all))
    # validate_short は絶対時刻を見るので、切り出し後の尺で渡す
    warnings = validate_short({"short": {"start": 0.0, "end": e - s,
                                         "hook": short.get("hook", "")}})
    for w in warnings:
        print(f"! {w}")

    resolved = resolve_source(clip, pad)
    if resolved is None:
        raise SystemExit(f"! {rid} の素材が無い。fetch_clips.py を先に")
    src, offset = resolved

    if dry_run:
        print(f"[dry-run] {rid}")
        print(f"  「{clip['title']}」の {s:.0f}〜{e:.0f}秒")
        print(f"  尺 {e - s:.0f}秒 / フック「{short.get('hook')}」")
        if short_question(recipe):
            print(f"  最後の{END_SEC}秒に「{short_question(recipe)}」")
        return out

    out.mkdir(parents=True, exist_ok=True)

    fw, fh_, (hx0, hx1, hy0, hy1), card, card_min = scan_head(
        src, offset + s, e - s, out)
    # 頭が収まる正方形を作る。
    # **幅も見る。** 高さだけを1.6倍していたころ、横を向いて頭が横長になった
    # フレームで正方形が頭より狭くなった。長い方の辺に合わせる
    side = int(max(hx1 - hx0, hy1 - hy0) * 1.15)
    # **顎の少し下に下端を置く。** カードの上端に下揃えしていたころ、顎と
    # カードの間が空いているフレームで正方形が上へ伸び、白い天井が
    # 200px 入った（2026-08-19）。カードは越えない
    bottom = min(card, hy1 + int(side * 0.10))
    # **下端が足りないときは正方形を縮める。** y0 を 0 で丸めていたら、
    # 正方形が下へはみ出してカードに食い込んだ（08-22-pm、2026-08-19）。
    # 位置を丸めるのではなく辺を詰めれば、カードを越えないことが構造で決まる
    side = min(side, bottom, fw, fh_)
    # カードがいちばん高く出るフレームでの侵入ぶんを、黒帯で潰す量に直す。
    # **潰す量が大きすぎるときは諦めてクロップを詰める。** 顔の半分を黒で
    # 隠すくらいなら、寄りが強くなるほうがまだ見られる
    over = max(0, bottom - card_min)
    cover = -(-over * VIDEO_H // side)
    if cover > MAX_COVER:
        bottom = card_min
        side = min(side, bottom, fw, fh_)
        cover = 0
    cx = (hx0 + hx1) // 2
    x0 = max(0, min(fw - side, cx - side // 2))
    y0 = max(0, bottom - side)
    # 手動の切り出し指定（short.crop = [x0, y0, side]）。頭が大きく左右に動く回で、
    # 自動の正方形が狭すぎて顔が外れたとき用（2026-10-30 追加）
    if short.get("crop"):
        x0, y0, side = (int(v) for v in short["crop"])
        side = min(side, fw - x0, fh_ - y0)
        bottom = y0 + side
        over = max(0, bottom - card_min)
        cover = min(MAX_COVER, -(-over * VIDEO_H // side))
        if "cover" in short:  # カード検出が白い服を拾って誤るとき用
            cover = int(short["cover"])
    cw = ch = side
    print(f"  頭部（合併） x{hx0}-{hx1} y{hy0}-{hy1} / 下端 {bottom}"
          f" / 切り出し {side}x{side} @ ({x0},{y0}) / 拡大 {VIDEO_H / side:.2f}倍"
          f" / 黒帯 {cover}px")

    png = out / "frame.png"
    frame_img, cards = render_frame(short.get("hook", ""), short.get("footer", ""))
    frame_img.save(png)

    # ── 切り出し（案B）────────────────────────────────────────────
    # 横は従来の正方形の切り出し（顔が左右に切れない範囲）をそのまま使う。
    # 縦は上端 0 から、従来の正方形の下端まで。従来の下端はスパチャのカードを
    # 外すように決めてあるので、それを越えなければカードは入らない。
    safe_bottom = bottom
    if cover:
        safe_bottom = min(safe_bottom, bottom - int(round(cover * side / VIDEO_H)))
    end_cover = int(short.get("end_cover", 0))
    if end_cover > cover:
        safe_bottom = min(safe_bottom, bottom - int(round(end_cover * side / VIDEO_H)))
    # カード検出が効いている回は、カードの最小上端も越えない
    if card_min and "cover" not in short:
        safe_bottom = min(safe_bottom, max(card_min, int(fh_ * 0.45)))
    dark = dark_card_top(src, offset + s, e - s, out)
    if dark:
        print(f"  暗いスパチャカードの上端 {dark}")
        safe_bottom = min(safe_bottom, dark - CARD_PAD)
    src_bottom = max(int(fh_ * 0.45), min(fh_, safe_bottom))
    fg_h = int(round(src_bottom * W / side))
    fg_h -= fg_h % 2
    # 鮮明部を少し下げる。上のフックのガラスカードが頭にかぶらないように、
    # 走査で得た頭の上端がフックカードの下に来る位置まで下げる（最大 FG_MAX_Y）
    hook_bottom = HOOK_Y + 30 + 44 + 2 * int(72 * 1.32) + 26
    head_top_px = max(0, hy0) * W / side
    fg_y = int(max(0, min(FG_MAX_Y, hook_bottom + 24 - head_top_px)))
    fg_y -= fg_y % 2
    print(f"  案B 鮮明部の上端 {fg_y}px（頭の上端 {head_top_px:.0f}px / フック下端 {hook_bottom}px）")
    print(f"  案B 切り出し x{x0}+{side} / 下端 {src_bottom} → 鮮明部の高さ {fg_h}px")

    # 鮮明部の下端をぼかし背景へ溶かすマスク
    mask = Image.new("L", (W, fg_h), 255)
    md = ImageDraw.Draw(mask)
    fade = min(240, fg_h // 3)
    for i in range(fade):
        v = int(255 * (1 - (i / fade) ** 1.4))
        md.line([(0, fg_h - fade + i), (W, fg_h - fade + i)], fill=v)
    if fg_y > 0:
        # 上端も少しだけ溶かす
        tf = min(120, fg_y)
        for i in range(tf):
            md.line([(0, i), (W, i)], fill=int(255 * (i / tf) ** 1.2))
    mask_png = out / "fade_mask.png"
    mask.save(mask_png)

    # 上下のビネット（上はフック、下は字幕を読みやすくする）
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    for yy in range(H):
        if yy < 620:
            al = int(140 * (1 - yy / 620))
        elif yy > 1040:
            al = int(175 * min(1.0, (yy - 1040) / 640))
        else:
            al = 0
        vd.line([(0, yy), (W, yy)], fill=(8, 10, 16, al))
    vig_png = out / "vignette.png"
    vig.save(vig_png)

    dur = e - s
    question = short_question(recipe)
    has_end = bool(question and dur > END_SEC * 2)
    end_t = dur - END_SEC

    # 同期字幕
    from scripts.captions import build_captions
    from scripts.fetch_source import source_dir
    caps = []
    manual = (recipe.get("short") or {}).get("captions")
    if manual:
        # 自動字幕は窓の先頭の文字が落ちたり誤変換が混ざることがある。
        # レシピの short.captions（[[開始, 終了, 文], ...]、秒は short.start 基準）を優先する
        caps = [(float(a), min(float(b), dur), str(x)) for a, b, x in manual if float(a) < dur]
        print(f"  字幕 {len(caps)}枚（レシピ指定）")
    elif os.environ.get("HIROYUKI_NO_CAPTIONS") != "1":
        try:
            caps = build_captions(src, offset + s, dur, out,
                                  source_dir(clip["video_id"]) / "subs.json",
                                  float(clip["start"]) + s)
        except Exception as ex:  # noqa: BLE001
            print(f"  ! 字幕を作れなかったので字幕なしで続行: {ex}")
            caps = []

    inputs = ["-ss", f"{offset + s}", "-i", str(src),
              "-loop", "1", "-i", str(mask_png),
              "-loop", "1", "-i", str(vig_png),
              "-loop", "1", "-i", str(png)]
    n_in = 4
    fc = [
        f"[0:v]fps={FPS},split=2[bgs][fgs]",
        f"[bgs]crop={side}:{src_bottom}:{x0}:0,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=36,"
        f"eq=brightness=-0.16:saturation=0.85[bg]",
        f"[fgs]crop={side}:{src_bottom}:{x0}:0,scale={W}:{fg_h}[fg]",
        f"[fg][1:v]alphamerge[fga]",
        f"[bg][fga]overlay=0:{fg_y}:shortest=1[base0]",
        f"[base0][2:v]overlay=0:0:shortest=1[base1]",
    ]
    # ガラスの下をすりガラスにする。
    # **字幕ごとにぼかしてはいけない。** 字幕1枚ごとに split＋gblur＋maskedmerge を
    # 足したら、1080x1920 のフレームを何枚も抱えてメモリ不足で ffmpeg が落ちた
    # （2026-12-26 実測）。ぼかしは1回だけにし、カードになりうる場所を全部
    # 1枚のマスクにまとめる。字幕の無い間もその場所は少しぼけているが、
    # 下のほうの暗い背景なので目立たない。
    blur_cards = list(cards)
    cap_dir = out / "captions"
    cap_dir.mkdir(exist_ok=True)
    for old in cap_dir.glob("*.png"):
        old.unlink()
    cap_items = []
    for ci, (cs, ce, ct) in enumerate(caps):
        if has_end and cs >= end_t:
            continue
        if has_end:
            ce = min(ce, end_t)
        cimg, cbox = render_caption(ct)
        cp = cap_dir / f"cap_{ci:02d}.png"
        cimg.save(cp)
        cap_items.append((cs, ce, cp))
        blur_cards.append((cbox, 28))
    end_cards = []
    if has_end:
        endpng = out / "endline.png"
        end_img, end_cards = render_end_line(question)
        end_img.save(endpng)
        blur_cards += end_cards
    # 字幕が出る範囲（最大幅）も入れておく
    m = blur_mask((W, H), blur_cards)
    mp = out / "glass_mask.png"
    m.save(mp)
    inputs += ["-loop", "1", "-i", str(mp)]
    idx_mask = n_in
    n_in += 1
    last = "base1"
    fc.append(f"[{last}]split[g0][g1]")
    fc.append(f"[g1]gblur=sigma=22[g1b]")
    fc.append(f"[g0][g1b][{idx_mask}:v]maskedmerge[gl]")
    fc.append(f"[gl][3:v]overlay=0:0:shortest=1[txt]")
    last = "txt"

    # 進捗バー（極細・3分割）。赤の一点で再生位置を示す
    prog = []
    for i in range(3):
        x0s, x1s = _seg_bounds(i)
        t0 = dur * i / 3
        t1 = dur * (i + 1) / 3
        prog.append(
            f"drawbox=x={x0s}:y={PROGRESS_Y}:w='{x1s - x0s}*min(1,max(0,(t-{t0:.3f})/{(t1 - t0):.3f}))'"
            f":h=6:color=0xE23C3C@1:t=fill:enable='gte(t,{t0:.3f})'")
    fc.append(f"[{last}]" + ",".join(prog) + "[pg]")
    last = "pg"

    for ci, (cs, ce, cp) in enumerate(cap_items):
        inputs += ["-loop", "1", "-i", str(cp)]
        fc.append(f"[{last}][{n_in}:v]overlay=0:0:enable='between(t,{cs:.3f},{ce:.3f})':shortest=1[c{ci}]")
        n_in += 1
        last = f"c{ci}"

    if has_end:
        inputs += ["-loop", "1", "-i", str(endpng)]
        fc.append(f"[{last}][{n_in}:v]overlay=0:0:enable='gte(t,{end_t:.2f})':shortest=1[eo]")
        n_in += 1
        last = "eo"

    fc.append(f"[{last}]format=yuv420p[o]")
    video = out / "video.mp4"
    import time as _time
    t_start = _time.time()
    _run(["ffmpeg", "-y", "-loglevel", "error", *inputs,
          "-t", f"{dur}",
          "-filter_complex", ";".join(fc),
          "-map", "[o]", "-map", "0:a",
          "-c:v", "libx264", "-preset", "medium", "-crf", "20",
          "-pix_fmt", "yuv420p",
          "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
          "-shortest",
          str(video)])
    print(f"  レンダリング {_time.time() - t_start:.0f}秒")

    actual = probe_duration(video)
    # plan_shorts.py は既に Shorts を付けて出す。順序を保ったまま重複だけ落とす
    tags = list(dict.fromkeys(list(recipe.get("tags") or []) + ["Shorts"]))
    desc = "\n".join([
        short.get("hook", ""), "",
        "▼この回をフルで見る",
        "（長尺のURLはアップロード時に差し込まれます）", "",
        f"【元動画】{clip.get('video_title', '')}",
        clip.get("video_url", ""), "",
        CREDIT, "",
        " ".join(f"#{t}" for t in tags),
    ]).strip() + "\n"
    (out / "description.txt").write_text(desc, encoding="utf-8")
    (out / "meta.json").write_text(json.dumps({
        "id": rid,
        # **parent を必ず残す。** 概要欄の「▼この回をフルで見る」に長尺のURLを
        # 差し込むのに要る。1つの長尺から複数本出すので、id のサフィックスから
        # 逆算する従来のやり方では親を特定できない
        "parent": parent,
        "publish_at": recipe.get("publish_at"),
        # 埋め込み形式の recipe["title"] は**長尺のタイトル**なので使わない
        "title": (short.get("title") or standalone_title
                  or short.get("hook", ""))[:100],
        "tags": tags,
        "category_id": recipe.get("category_id", "22"),
        "privacy_status": "private",
        "expected_channel_id": recipe["expected_channel_id"],
        "sources": [clip["video_id"]],
        "engagement_question": question,
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"✓ {video}  {actual:.0f}秒  {W}x{H}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("recipe", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--pad", type=float, default=2.0)
    a = ap.parse_args()
    build(a.recipe, a.dry_run, a.pad)


if __name__ == "__main__":
    main()
