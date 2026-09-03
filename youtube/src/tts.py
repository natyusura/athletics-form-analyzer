# -*- coding: utf-8 -*-
"""
ナレーションの音声合成。

既定は Open JTalk（pyopenjtalk）。ネットワークもAPIキーも要らず、完全にオフラインで動く。
声を差し替えたいときは synth_sentence() だけを別エンジン（VOICEVOX / Azure / ElevenLabs 等）に
置き換えれば、他のコードは一切変更しなくてよい。
"""

import hashlib
import pathlib

import numpy as np
import pyopenjtalk

SR = 48000          # Open JTalk の出力サンプリングレート
SPEED = 1.0         # 1.0 より小さいとゆっくり
HALF_TONE = 0.0     # 声の高さ（半音）

HERE = pathlib.Path(__file__).resolve().parent
CACHE = HERE.parent / "out" / "_voice"

# 文の切れ目と、そこに入れる無音の長さ（秒）
PAUSE_AFTER = {"。": 0.34, "？": 0.42, "！": 0.36, "、": 0.0}


def split_sentences(text):
    """句点で区切る。読点では切らない（字幕が細切れになるため）。"""
    out, buf = [], ""
    for ch in text:
        buf += ch
        if ch in "。？！":
            out.append(buf)
            buf = ""
    if buf.strip():
        out.append(buf)
    return out


def synth_sentence(sentence):
    """1文を合成して float32 の波形（-1.0〜1.0）を返す。"""
    CACHE.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(f"{sentence}|{SPEED}|{HALF_TONE}".encode()).hexdigest()[:16]
    cached = CACHE / f"{key}.npy"
    if cached.exists():
        return np.load(cached)

    x, sr = pyopenjtalk.tts(sentence, speed=SPEED, half_tone=HALF_TONE)
    assert sr == SR, f"想定外のサンプリングレート: {sr}"
    x = x.astype(np.float32) / 32768.0
    x = trim_silence(x)
    np.save(cached, x)
    return x


def trim_silence(x, thresh=2e-3, keep=0.04):
    """前後の無音を落とす。文と文の間はこちらで一定に置き直す。"""
    if x.size == 0:
        return x
    loud = np.abs(x) > thresh
    if not loud.any():
        return x[:0]
    a, b = int(loud.argmax()), int(len(loud) - loud[::-1].argmax())
    pad = int(keep * SR)
    return x[max(0, a - pad):min(len(x), b + pad)]


def silence(seconds):
    return np.zeros(int(round(seconds * SR)), dtype=np.float32)


def synth_narration(text):
    """
    ナレーション全体を合成する。
    戻り値: (波形, [(開始秒, 終了秒, 文), ...])  ← 字幕はこのタイムスタンプから作る
    """
    parts, marks, t = [], [], 0.0
    sentences = split_sentences(text)
    for i, sentence in enumerate(sentences):
        wav = synth_sentence(sentence)
        dur = len(wav) / SR
        marks.append((t, t + dur, sentence))
        parts.append(wav)
        t += dur
        if i < len(sentences) - 1:
            gap = PAUSE_AFTER.get(sentence[-1], 0.30)
            parts.append(silence(gap))
            t += gap
    if not parts:
        return np.zeros(0, dtype=np.float32), []
    return np.concatenate(parts), marks


def normalize(x, target_peak=0.89):
    """全体のピークを揃える。コンプレッサ等はかけない（素直な講義音声のまま）。"""
    peak = float(np.max(np.abs(x))) if x.size else 0.0
    return x * (target_peak / peak) if peak > 0 else x
