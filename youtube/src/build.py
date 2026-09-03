# -*- coding: utf-8 -*-
"""
スライド(PNG) + ナレーション(Open JTalk) を1本の mp4 に組み立てる。

つなぎの演出は3つだけに絞ってある:
  1. 章の頭のタイトルカード（フェード＋わずかなせり上がり＋罫線が伸びる）
  2. スライド間は背景色を経由したフェード（切り替わりが目に刺さらない）
  3. それ以外は静止。効果音・BGM・スワイプ等は一切入れない。

出力:
  out/video.mp4        本編
  out/narration.wav    音声のみ
  out/subtitles.srt    字幕（YouTubeにそのまま上げられる）
  out/chapters.txt     概要欄に貼るチャプター
"""

import pathlib
import subprocess
import sys

import numpy as np
from scipy.io import wavfile

import content
import tts

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "out"
FRAMES = OUT / "frames"
SEGS = OUT / "_segments"

FFMPEG = __import__("imageio_ffmpeg").get_ffmpeg_exe()

FPS = 30
BG = "0x0F141B"          # theme.css の --bg と同じ値にしておくこと
FADE_IN = 0.40
FADE_OUT = 0.30
MIN_HOLD = 0.55          # フェードアウトが言い終わりに食い込まないための下限
DEFAULT_LEAD = 0.25


def run(args):
    p = subprocess.run(args, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write(p.stderr[-4000:])
        raise SystemExit(f"ffmpeg 失敗: {' '.join(args[:6])} ...")


def q(x):
    """ffmpeg のフィルタ引数用に秒を丸める。"""
    return f"{x:.3f}"


def encode_still(png, dur, out, fade_in=True, fade_out=True):
    vf = [f"fps={FPS}", "format=yuv420p"]
    if fade_in:
        vf.insert(1, f"fade=t=in:st=0:d={q(FADE_IN)}:c={BG}")
    if fade_out:
        vf.insert(len(vf) - 1, f"fade=t=out:st={q(max(0, dur - FADE_OUT))}:d={q(FADE_OUT)}:c={BG}")
    run([FFMPEG, "-y", "-loop", "1", "-framerate", str(FPS), "-i", str(png),
         "-t", q(dur), "-vf", ",".join(vf),
         "-c:v", "libx264", "-preset", "medium", "-crf", "20",
         "-pix_fmt", "yuv420p", "-r", str(FPS), str(out)])


def encode_anim(framedir, out):
    run([FFMPEG, "-y", "-framerate", str(FPS), "-i", str(framedir / "%04d.png"),
         "-vf", "format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20",
         "-pix_fmt", "yuv420p", "-r", str(FPS), str(out)])


# ナレーションは読み間違いを防ぐため漢数字で書いてある。
# 字幕は目で読むものなので、算用数字に戻してから出す。（長い語から順に置換する）
SUB_REWRITE = [
    ("千三百万円台", "1,300万円台"), ("一千万円", "1,000万円"),
    ("八百万円", "800万円"), ("三百万円", "300万円"), ("五億円", "5億円"),
    ("九十九人", "99人"), ("二百人", "200人"), ("八百人", "800人"),
    ("千人", "1,000人"), ("百人", "100人"),
    ("五十五点", "55点"), ("六十五点", "65点"), ("九十点台", "90点台"),
    ("三十点台", "30点台"), ("六十点", "60点"),
    ("エークラス", "Aクラス"), ("ビークラス", "Bクラス"),
    ("三つ", "3つ"), ("二つ", "2つ"),
]


def for_subtitle(text):
    for a, b in SUB_REWRITE:
        text = text.replace(a, b)
    return text


def srt_time(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"


def mmss(t):
    m, s = divmod(int(t), 60)
    return f"{m}:{s:02d}"


def main():
    SEGS.mkdir(parents=True, exist_ok=True)
    for f in SEGS.glob("*.mp4"):
        f.unlink()

    audio_parts = []
    concat_lines = []
    subs = []
    chapters = []
    clock = 0.0

    for scene in content.SCENES:
        sid = scene["id"]
        lead = scene.get("lead", DEFAULT_LEAD)
        hold = max(MIN_HOLD, scene.get("hold", MIN_HOLD))
        anim = scene.get("anim", 0.0) if scene["kind"] == "anim" else 0.0

        speech, marks = tts.synth_narration(scene["narration"])
        speech_dur = len(speech) / tts.SR

        scene_dur = anim + lead + speech_dur + hold
        speech_start = clock + anim + lead

        if scene.get("chapter"):
            chapters.append((clock, scene["chapter"]))

        # ── 音声を並べる ────────────────────────────────
        audio_parts.append(tts.silence(anim + lead))
        if speech.size:
            audio_parts.append(speech)
        audio_parts.append(tts.silence(hold))

        for a, b, text in marks:
            subs.append((speech_start + a, speech_start + b, text))

        # ── 映像を並べる ────────────────────────────────
        if anim:
            seg_a = SEGS / f"{sid}_a.mp4"
            encode_anim(FRAMES / sid, seg_a)
            concat_lines.append(f"file '{seg_a}'")

            last = sorted((FRAMES / sid).glob("*.png"))[-1]
            seg_b = SEGS / f"{sid}_b.mp4"
            encode_still(last, scene_dur - anim, seg_b, fade_in=False, fade_out=True)
            concat_lines.append(f"file '{seg_b}'")
        else:
            seg = SEGS / f"{sid}.mp4"
            encode_still(FRAMES / f"{sid}.png", scene_dur, seg)
            concat_lines.append(f"file '{seg}'")

        print(f"  {sid:<16} {scene_dur:6.2f}s   (累計 {clock + scene_dur:7.2f}s)")
        clock += scene_dur

    # ── 音声を書き出す ──────────────────────────────────
    audio = tts.normalize(np.concatenate(audio_parts))
    wav_path = OUT / "narration.wav"
    wavfile.write(wav_path, tts.SR, (audio * 32767).astype(np.int16))

    # ── 字幕とチャプター ────────────────────────────────
    srt = []
    for i, (a, b, text) in enumerate(subs, 1):
        srt.append(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{for_subtitle(text.strip())}\n")
    (OUT / "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")

    (OUT / "chapters.txt").write_text(
        "\n".join(f"{mmss(t)} {name}" for t, name in chapters) + "\n", encoding="utf-8")

    # ── 連結して mp4 に ────────────────────────────────
    listfile = SEGS / "concat.txt"
    listfile.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")
    run([FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(listfile),
         "-i", str(wav_path),
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
         "-movflags", "+faststart", "-shortest", str(OUT / "video.mp4")])

    print(f"\n完成: {OUT / 'video.mp4'}  総尺 {mmss(clock)} ({clock:.1f}s)")
    print("チャプター:")
    for t, name in chapters:
        print(f"  {mmss(t)} {name}")


if __name__ == "__main__":
    main()
