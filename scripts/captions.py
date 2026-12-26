#!/usr/bin/env python3
"""ショートに焼き込む同期字幕を作る（案B デザイン刷新、2026-12-26）。

  1. 切り出したショートの音声を faster-whisper（small・単語タイムスタンプ）で文字起こしする
     → 時刻は音声そのものから取るので、話と字幕がずれない
  2. 文言は YouTube の自動字幕 work/<動画ID>/subs.json と突き合わせる
     自動字幕は文言が比較的安定しているが時刻が粗い。whisper は時刻が正確だが
     文言が崩れることがある（実測: medium が「ワイプ」を「スプ」と書いた）。
     両者を文字単位で対応づけ、**一致した所は自動字幕の文言**、whisper にしか無い所は
     whisper の文言、自動字幕にしか無い所は落とす（音に無い文字は出さない）。
  3. 句読点・長さで読みやすい単位に区切り、[(開始, 終了, 文), ...] を返す

faster-whisper は /workspace/wvenv にある。本体の python には無いので、
別プロセスで呼ぶ。使えないときは自動字幕の時刻で代用し、それも無ければ字幕なしで続行する
（字幕が作れないことで日次のビルドを止めない）。
"""

from __future__ import annotations

import difflib
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WHISPER_PY = Path(os.environ.get("HIROYUKI_WHISPER_PY", "/workspace/wvenv/bin/python"))
WHISPER_MODEL = os.environ.get("HIROYUKI_WHISPER_MODEL", "small")

_WORKER = r'''
import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
wav, model = sys.argv[1], sys.argv[2]
m = WhisperModel(model, device="cpu", compute_type="int8")
w = wave.open(wav)
a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
segs, _ = m.transcribe(a, language="ja", word_timestamps=True, beam_size=5)
out = []
for s in segs:
    for x in (s.words or []):
        out.append({"w": x.word, "s": x.start, "e": x.end})
json.dump(out, sys.stdout, ensure_ascii=False)
'''

PUNCT = "\\s、。，．,.?？!！「」『』（）()・…：:；;"
_PUN_RE = re.compile("[" + PUNCT + "]")
BREAK_AFTER = "。？！?!、"          # ここで区切ると読みやすい
MAX_CHARS = 24                      # 1枚の字幕の最大文字数（2行×12字前後）
MIN_CHARS = 5


def transcribe_words(video: Path, start: float, length: float, out_dir: Path) -> list[dict] | None:
    wav = out_dir / "_cap.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start}", "-t", f"{length}",
                    "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
    if not WHISPER_PY.exists():
        print("  ! faster-whisper が無いので自動字幕の時刻で字幕を作る")
        wav.unlink(missing_ok=True)
        return None
    # **whisper の結果は実行ごとに揺れる。** 同じ音声でも、CPU が混んでいると
    # まれに「骨骨骨…」「and and and」のような壊れた出力や空の出力になった（2026-12-26 実測）。
    # 自動字幕と照らし合わせて一致が低いときは、もう一度だけ試して良いほうを採る。
    best: list[dict] | None = None
    try:
        for attempt in range(3):
            p = subprocess.run([str(WHISPER_PY), "-c", _WORKER, str(wav), WHISPER_MODEL],
                               capture_output=True, text=True, timeout=600)
            if p.returncode != 0:
                print(f"  ! 文字起こしに失敗: {p.stderr.strip()[-300:]}")
                continue
            words = json.loads(p.stdout)
            if best is None or len(words) > len(best):
                best = words
            if words and _looks_sane(words, length):
                return words
            print(f"  ! 文字起こしが崩れている（{attempt + 1}回目）。やり直す")
        return best or None
    except Exception as ex:  # noqa: BLE001
        print(f"  ! 文字起こしに失敗: {ex}")
        return best
    finally:
        wav.unlink(missing_ok=True)


def _looks_sane(words: list[dict], length: float) -> bool:
    text = "".join(w["w"] for w in words).replace(" ", "")
    if len(text) < max(6, length * 1.2):       # 日本語は1秒あたり4〜7文字ほど
        return False
    # 同じ文字の繰り返しが多い
    runs = sum(1 for a, b in zip(text, text[1:]) if a == b)
    if runs > len(text) * 0.25:
        return False
    ascii_letters = sum(1 for ch in text if ch.isascii() and ch.isalpha())
    if ascii_letters > len(text) * 0.3:
        return False
    return True


def _norm_chars(chars: list) -> tuple[str, list[int]]:
    s, idx = [], []
    for i, ch in enumerate(chars):
        if _PUN_RE.match(ch):
            continue
        s.append(ch)
        idx.append(i)
    return "".join(s), idx


def _yt_chars(subs: list[dict], a0: float, a1: float) -> list[tuple[str, float]]:
    out = []
    for i, c in enumerate(subs):
        t0 = float(c["t"])
        t1 = float(subs[i + 1]["t"]) if i + 1 < len(subs) else t0 + 4.0
        if t1 < a0 - 8 or t0 > a1 + 8:
            continue
        line = c["line"]
        n = max(1, len(line))
        for k, ch in enumerate(line):
            out.append((ch, t0 + (t1 - t0) * k / n))
    return out


def agreement(words: list[dict], subs: list[dict], a0: float, a1: float) -> float:
    """文字起こしと自動字幕の一致度。自動字幕は窓の前後も含むので、文字起こし側の被覆で見る。"""
    wc = [ch for x in words for ch in x["w"].strip()]
    yc = [c for c, _ in _yt_chars(subs, a0, a1)]
    wn, _ = _norm_chars(wc)
    yn, _ = _norm_chars(yc)
    if not wn or not yn:
        return 0.0
    sm = difflib.SequenceMatcher(None, wn, yn, autojunk=False)
    same = sum(b.size for b in sm.get_matching_blocks())
    return same / len(wn)


def merge_text(words: list[dict], subs: list[dict] | None, a0: float, a1: float) -> list[tuple[str, float, float]]:
    """whisper の単語列を文字単位 (文字, 開始, 終了) にし、自動字幕の文言と句読点で置き換える。

    自動字幕の句読点（「。」「？」）は区切り位置として使うので、一致した文字の直後の
    句読点も一緒に持ってくる。
    """
    wc: list[tuple[str, float, float]] = []
    for x in words:
        t = x["w"].strip()
        n = max(1, len(t))
        for k, ch in enumerate(t):
            wc.append((ch, x["s"] + (x["e"] - x["s"]) * k / n, x["s"] + (x["e"] - x["s"]) * (k + 1) / n))
    wc = [c for c in wc if c[0] not in ",.?!、。?？!！"]
    if not subs or not wc:
        return wc
    yc = [c for c, _ in _yt_chars(subs, a0, a1)]
    wn, wi = _norm_chars([c for c, _, _ in wc])
    yn, yi = _norm_chars(yc)
    sm = difflib.SequenceMatcher(None, wn, yn, autojunk=False)
    if sm.ratio() < 0.45:
        print(f"  ! 自動字幕と文字起こしがあまり一致しない（{sm.ratio():.2f}）。文字起こしの文言を使う")
        return wc

    def trailing_punct(j: int) -> str:
        k = yi[j] + 1
        out = ""
        while k < len(yc) and _PUN_RE.match(yc[k]):
            if yc[k] in "。？！?!、":
                out += yc[k]
            k += 1
        return out

    repl: dict[int, str] = {}
    matched_y: dict[int, int] = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                matched_y[i1 + k] = j1 + k
        elif tag == "replace":
            lw, ly = i2 - i1, j2 - j1
            if 0.5 <= ly / max(1, lw) <= 2.0 and lw <= 6:
                repl[i1] = yn[j1:j2]
                for k in range(i1 + 1, i2):
                    repl[k] = ""
                matched_y[i2 - 1] = j2 - 1
    insert_before: dict[int, str] = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "insert" and 0 < i1 < len(wn) and (j2 - j1) <= 8:
            insert_before[i1] = yn[j1:j2]
    out: list[tuple[str, float, float]] = []
    npos = 0
    for i, (ch, s_, e) in enumerate(wc):
        if _PUN_RE.match(ch):
            out.append((ch, s_, e))
            continue
        if npos in insert_before:
            out.append((insert_before[npos], s_, s_))
        txt = repl.get(npos, ch)
        if npos in matched_y and npos not in repl:
            txt = yn[matched_y[npos]]
        if npos in matched_y:
            txt += trailing_punct(matched_y[npos])
        out.append((txt, s_, e))
        npos += 1
    flat: list[tuple[str, float, float]] = []
    for txt, s_, e in out:
        n = max(1, len(txt))
        for k, ch in enumerate(txt):
            flat.append((ch, s_ + (e - s_) * k / n, s_ + (e - s_) * (k + 1) / n))
    return flat


SOFT_AFTER = ("という", "っていう", "ので", "から", "けど", "けれど", "ですけど", "ですが")
PARTICLE_AFTER = "はがをにでとへもねよ"
NO_START_CHARS = "、。？！?!ーっゃゅょぁぃぅぇぉッャュョてでんのをにはがも"
MAX_CHARS = 22                      # 1枚の字幕の最大文字数（2行まで）
TARGET = 15                         # これ以上なら区切り候補で切る


def _clean(chars):
    # 「??」「?。」のような重なった記号を1つにする
    out = []
    for c in chars:
        if out and c[0] in "?？" and out[-1][0] in "?？":
            continue
        if out and c[0] in "。、" and out[-1][0] in "?？!！":
            continue
        out.append(c)
    return out


def segment(chars: list[tuple[str, float, float]], length: float) -> list[tuple[float, float, str]]:
    """文字単位の列を字幕の単位に区切る。

    優先順: 文末（。？！）→ 読点 → 「という」「ので」などの切れ目 → 助詞の直後。
    語の途中（「できるっ／ていう」「なんですよ／なので」）では切らない。
    """
    chars = _clean([c for c in chars])
    text = "".join(c for c, _, _ in chars)
    n = len(chars)

    def kind_at(i: int) -> int:
        """位置 i（i 文字目の後ろ）で切るときの良さ。大きいほど良い。0 は切れ目でない。"""
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if nxt and nxt in NO_START_CHARS and ch not in "。？！?!":
            return 0
        if ch in "。？！?!":
            return 4
        if ch == "、":
            return 3
        for w in SOFT_AFTER:
            if text[:i + 1].endswith(w):
                return 2
        if ch in PARTICLE_AFTER and nxt and not _PUN_RE.match(nxt):
            # 「のは」「とは」など助詞の連続は後ろで切る
            if nxt in PARTICLE_AFTER:
                return 0
            # **次がひらがななら助詞とは限らない。** 「できる」「いらない」「でしょう」の
            # 「で」で切ると「安心で／きる」になる（2026-12-26 実測）
            if "ぁ" <= nxt <= "ゟ":
                return 0
            return 1
        return 0

    pieces: list[tuple[int, int]] = []
    start = 0
    while start < n:
        while start < n and (not text[start].strip() or text[start] in "、"):
            start += 1
        if start >= n:
            break
        if n - start <= MAX_CHARS:
            pieces.append((start, n))
            break
        best = None
        # 範囲内の切れ目から、TARGET 以上で最も良い種類、同じなら遅い位置
        for i in range(start + MIN_CHARS - 1, min(n - 1, start + MAX_CHARS - 1) + 1):
            k = kind_at(i)
            if k == 0:
                continue
            if i + 1 - start < 8 and k < 4:
                continue
            score = (k, i)
            if best is None or score > best:
                best = score
        if best is not None:
            end = best[1] + 1
        else:
            # 良い切れ目が無いときは MAX_CHARS を少し超えてでも次の切れ目まで伸ばす
            end = None
            for i in range(min(n - 1, start + MAX_CHARS - 1) + 1, min(n - 1, start + MAX_CHARS + 5) + 1):
                if kind_at(i) > 0:
                    end = i + 1
                    break
            if end is None:
                end = min(n, start + MAX_CHARS)
                back = end
                while back > start + MIN_CHARS and not (
                        text[back] not in NO_START_CHARS and _is_boundary(text, back)):
                    back -= 1
                if back > start + MIN_CHARS:
                    end = back
                while end < n and text[end] in NO_START_CHARS:
                    end += 1
        pieces.append((start, end))
        start = end

    # 「いいの?」「っていう…」のように、文末記号の直後に続く「って」は前の字幕へ寄せる
    fixed: list[tuple[int, int]] = []
    for s_, e in pieces:
        if fixed and text[s_:s_ + 1] == "っ":
            k = s_
            while k < e and text[k] in "っていう":
                k += 1
            if k > s_ and (k - fixed[-1][0]) <= MAX_CHARS + 6:
                fixed[-1] = (fixed[-1][0], k)
                s_ = k
            if s_ >= e:
                continue
        fixed.append((s_, e))
    pieces = fixed
    cues = []
    for s_, e in pieces:
        t = text[s_:e].strip().strip("、 　")
        if not t or not _PUN_RE.sub("", t):
            continue
        cues.append([chars[s_][1], chars[e - 1][2], t])
    # 短すぎる字幕は前か後ろにくっつける
    merged: list[list] = []
    for c in cues:
        if merged and len(_PUN_RE.sub("", c[2])) <= 4 and len(merged[-1][2] + c[2]) <= MAX_CHARS + 6 \
                and merged[-1][2][-1] not in "。？！?!":
            merged[-1][1] = c[1]
            merged[-1][2] += c[2]
        else:
            merged.append(c)
    # 短い字幕の前が文末で繋がらないときは、次の字幕へ回す
    out2: list[list] = []
    i = 0
    while i < len(merged):
        c = merged[i]
        if len(_PUN_RE.sub("", c[2])) <= 4 and i + 1 < len(merged) \
                and len(c[2] + merged[i + 1][2]) <= MAX_CHARS + 6:
            merged[i + 1][0] = c[0]
            merged[i + 1][2] = c[2] + merged[i + 1][2]
        else:
            out2.append(c)
        i += 1
    merged = out2
    for i, c in enumerate(merged):
        c[0] = max(0.0, c[0] - 0.08)
        if i + 1 < len(merged):
            nxt = max(0.0, merged[i + 1][0] - 0.08)
            if nxt - c[1] < 0.8:
                c[1] = nxt
            else:
                c[1] = min(c[1] + 0.4, nxt)
        else:
            c[1] = min(length, c[1] + 0.5)
        c[1] = max(c[1], c[0] + 0.5)
    return [(round(a, 3), round(b, 3), t) for a, b, t in merged]


def _is_boundary(text: str, i: int) -> bool:
    """ひらがな → 漢字・カタカナ の変わり目。"""
    if i <= 0 or i >= len(text):
        return False
    hira = lambda ch: "ぁ" <= ch <= "ゟ"
    kata = lambda ch: "ァ" <= ch <= "ヿ"
    kanji = lambda ch: "一" <= ch <= "鿿"
    return hira(text[i - 1]) and (kata(text[i]) or kanji(text[i]))


def fallback_from_subs(subs: list[dict], a0: float, a1: float) -> list[tuple[float, float, str]]:
    chars = []
    yc = _yt_chars(subs, a0, a1)
    for i, (ch, t) in enumerate(yc):
        t2 = yc[i + 1][1] if i + 1 < len(yc) else t + 0.2
        if a0 - 0.3 <= t <= a1:
            chars.append((ch, max(0.0, t - a0), max(0.0, min(a1, t2) - a0)))
    return segment(chars, a1 - a0)


def _whisper_chars(words: list[dict]) -> list[tuple[str, float, float]]:
    wc: list[tuple[str, float, float]] = []
    for x in words:
        t = x["w"].strip()
        n = max(1, len(t))
        for k, ch in enumerate(t):
            wc.append((ch, x["s"] + (x["e"] - x["s"]) * k / n, x["s"] + (x["e"] - x["s"]) * (k + 1) / n))
    return wc


def yt_window_chars(subs: list[dict], a0: float, a1: float) -> list[tuple[str, float, float]]:
    """窓 [a0, a1] にかかる自動字幕の文字。(文字, 元動画での開始, 終了)。"""
    out = []
    for i, c in enumerate(subs):
        t0 = float(c["t"])
        t1 = float(subs[i + 1]["t"]) if i + 1 < len(subs) else t0 + 4.0
        if t1 <= a0 - 3 or t0 >= a1 + 3:
            continue
        line = c["line"]
        n = max(1, len(line))
        for k, ch in enumerate(line):
            out.append((ch, t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n))
    return out


def timed_youtube_text(subs: list[dict], words: list[dict] | None, a0: float, a1: float,
                       length: float) -> tuple[list[tuple[str, float, float]], str]:
    """自動字幕の文言に、whisper の単語時刻（合わなければ自動字幕の時刻）を付ける。

    窓の先頭・末尾は whisper が聞き取れた範囲で決める。whisper が無いときは
    自動字幕の時刻で窓の外の文字を落とす。
    """
    yc = yt_window_chars(subs, a0, a1)
    if not yc:
        return [], "なし"
    yn, yi = _norm_chars([c for c, _, _ in yc])
    use_whisper = False
    if words:
        wc = _whisper_chars(words)
        wn, wi = _norm_chars([c for c, _, _ in wc])
        sm = difflib.SequenceMatcher(None, yn, wn, autojunk=False)
        blocks = [b for b in sm.get_matching_blocks() if b.size >= 2]
        matched = sum(b.size for b in blocks)
        if wn and blocks and matched / len(wn) >= 0.7:
            use_whisper = True
    # 正規化位置ごとの時刻
    times: list[tuple[float, float] | None] = [None] * len(yn)
    use_whisper = False
    if use_whisper:
        for b in blocks:
            for k in range(b.size):
                _, s_, e_ = wc[wi[b.b + k]]
                times[b.a + k] = (s_, e_)
        first, last = blocks[0].a, blocks[-1].a + blocks[-1].size - 1
        src = "自動字幕＋whisper時刻"
    else:
        for j in range(len(yn)):
            _, s_, e_ = yc[yi[j]]
            times[j] = (s_ - a0, e_ - a0)
        inside = [j for j in range(len(yn)) if times[j][1] > 0.15 and times[j][0] < length - 0.15]
        if not inside:
            return [], "なし"
        first, last = inside[0], inside[-1]
        src = "自動字幕"
    # **表示時刻は自動字幕の時刻を基本にする。** whisper の単語時刻は一致の取り方で
    
    known = [j for j in range(len(yn)) if times[j] is not None]
    for j in range(len(yn)):
        if times[j] is None:
            prev = max([k for k in known if k < j], default=None)
            nxt = min([k for k in known if k > j], default=None)
            if prev is not None and nxt is not None:
                t = (times[prev][1] + times[nxt][0]) / 2
            elif prev is not None:
                t = times[prev][1]
            elif nxt is not None:
                t = times[nxt][0]
            else:
                t = 0.0
            times[j] = (t, t)
    # **窓の端は自動字幕の時刻で決める。** whisper の一致範囲で決めると、whisper が
    # 冒頭や末尾を聞き落とした回に字幕の文字まで落ちた（2026-12-26 実測）。
    yt_t = [yc[yi[j]][1] - a0 for j in range(len(yn))]
    # 窓より前に始まる字幕行の文字は入れない（行の中の時刻は補間なので当てにしない）
    cue_start = {}
    for i, c in enumerate(subs):
        cue_start[i] = float(c["t"])
    starts = sorted(cue_start.values())
    import bisect
    def cue_of(t_abs: float) -> float:
        k = bisect.bisect_right(starts, t_abs + 1e-6) - 1
        return starts[k] if k >= 0 else -1e9
    inside = [j for j in range(len(yn))
              if cue_of(yc[yi[j]][1]) >= a0 - 0.35 and yt_t[j] < length - 0.1]
    if not inside:
        return [], "なし"
    f_yt, l_yt = inside[0], inside[-1]
    lo = yi[f_yt]
    hi = yi[l_yt]
    # 末尾: 文の途中で窓が終わるなら、その文の終わり（句点）まで出す。ただし窓の終わりから
    # 1.2 秒以上あとの文字は入れない
    j = l_yt
    while j + 1 < len(yn) and yt_t[j + 1] < length + 1.2 and yc[yi[j]][0] not in "。？！?!":
        # 直後の原文に句点があれば文末
        k = yi[j] + 1
        stop = False
        while k < yi[j + 1]:
            if yc[k][0] in "。？！?!":
                stop = True
            k += 1
        if stop:
            break
        j += 1
    hi = yi[j]
    while hi + 1 < len(yc) and yc[hi + 1][0] in "。？！?!":
        hi += 1
    first = f_yt
    out = []
    norm_of = {yi[j]: j for j in range(len(yn))}
    last_t = times[first]
    for k in range(lo, hi + 1):
        j = norm_of.get(k)
        if j is not None:
            last_t = times[j]
        elif k < yi[first]:
            last_t = times[first]
        out.append((yc[k][0], max(0.0, last_t[0]), min(length, max(last_t[1], last_t[0]))))
    # 先頭文字の開始が少し遅れていても 0 付近ならそのまま
    return out, src


def build_captions(video: Path, start: float, length: float, out_dir: Path,
                   subs_path: Path | None, abs_start: float) -> list[tuple[float, float, str]]:
    cache = out_dir / "captions.json"
    key = {"video": str(video), "start": round(start, 3), "length": round(length, 3),
           "model": WHISPER_MODEL, "v": 11}
    if cache.exists():
        try:
            d = json.loads(cache.read_text(encoding="utf-8"))
            if d.get("key") == key:
                return [tuple(c) for c in d["cues"]]
        except Exception:  # noqa: BLE001
            pass
    subs = None
    if subs_path and subs_path.exists():
        subs = json.loads(subs_path.read_text(encoding="utf-8"))
    # whisper は文言にも時刻にも使わなくなったので呼ばない（HIROYUKI_CAPTIONS_WHISPER=1 で有効）
    words = transcribe_words(video, start, length, out_dir) if os.environ.get("HIROYUKI_CAPTIONS_WHISPER") else None
    if subs:
        # **文言は自動字幕を正とする。** whisper は CPU が混んでいると実行ごとに結果が揺れ、
        # 途中で切れたり英語混じりになったりした（2026-12-26 実測）。自動字幕は毎回同じ。
        # whisper は単語ごとの時刻にだけ使う
        chars, src = timed_youtube_text(subs, words, abs_start, abs_start + length, length)
        cues = segment(chars, length) if chars else []
    elif words:
        cues = segment(_whisper_chars(words), length)
        src = "whisper"
    else:
        cues, src = [], "なし"
    cache.write_text(json.dumps({"key": key, "source": src, "cues": cues},
                                ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  字幕 {len(cues)}枚（{src}）")
    return cues
