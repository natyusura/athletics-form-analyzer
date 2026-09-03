# 学びたい大人のための大学 — 動画制作パイプライン

台本（Python）から、スライド・ナレーション・字幕・サムネイルまでを1コマンドで生成し、
YouTube にアップロードできる mp4 を書き出す。

第1回の題材は **「平均」にだまされない ― 数字を読むための3つの視点**（8分41秒）。

---

## 何ができているか

| 出力 | 中身 |
|---|---|
| `out/video.mp4` | 本編 1920×1080 / 30fps / 音声つき |
| `out/thumbnail.png` | サムネイル 1280×720 |
| `out/subtitles.srt` | 字幕（YouTube にそのまま読み込める） |
| `out/chapters.txt` | 概要欄に貼るチャプター（YouTube の目次になる） |
| `out/description.txt` | タイトル＋概要欄の本文 |
| `out/tags.txt` | タグ（カンマ区切り） |
| `out/narration.wav` | 音声のみ（差し替え作業用・リポジトリには入れていない） |

## 演出の方針

依頼どおり、**章の頭にだけ演出を置き、その先には何も足していない。**

- 章タイトルカード（オープニング / 第一〜三講 / まとめ / エンディング）
  … フェードイン、わずかなせり上がり、金色の罫線が中央から伸びる。3秒前後。
- スライドの切り替わり … 背景色を経由したフェード（アウト0.30秒 → イン0.40秒）。
- **効果音・BGM・スワイプ・ズーム・パーティクルの類は一切なし。** 無音のまま静止する。

## 動かし方

```bash
pip install playwright pyopenjtalk numpy scipy imageio-ffmpeg
python3 src/render.py           # スライドを PNG に描画（全シーン）
python3 src/render.py 16_why    # シーンIDを渡すと、そのシーンだけ描き直す
python3 src/build.py            # 音声合成 → 動画組み立て（mp4 / srt / chapters）
python3 src/make_thumbnail.py   # サムネイル
python3 src/make_description.py # タイトル・概要欄・タグ
```

`src/render.py` は Chromium を Playwright 経由で使う。ブラウザのパスは
`src/render.py` 冒頭の `CHROME` で指定している（環境に合わせて変える）。

## ファイルの役割

```
src/content.py          台本そのもの。ナレーション・スライドHTML・尺の指定
src/theme.css           スライド共通のデザイン（色・書体・レイアウト）
src/render.py           HTML → PNG（章タイトルは連番フレームで書き出す）
src/tts.py              音声合成。差し替えるならこのファイルだけ
src/build.py            音声と映像を並べて mp4 にする。字幕・チャプターもここ
src/make_thumbnail.py   サムネイル
src/make_description.py 概要欄テキスト（チャプターの実時間を差し込む）
assets/fonts/           Noto Sans JP / Noto Serif JP（SIL Open Font License 1.1）
```

## 台本を書き換えるとき

`src/content.py` の `SCENES` を編集する。1シーン = 1スライド。

```python
dict(
    id="11_def",            # 出力ファイル名。他とかぶらなければ何でもよい
    kind="still",           # "still"（静止）か "anim"（章タイトルの演出つき）
    narration="…",          # 読み上げ文。数字は読み間違いを防ぐため漢数字で書く
    html="…",               # <div class="stage"> の中身
    hold=1.2,               # 読み終わってから次に行くまでの静止時間（秒）
    chapter="第一講｜…",     # 付けるとチャプターの区切りになる
)
```

ナレーションを漢数字で書いているのは音声合成のため。**字幕は算用数字に戻して出す**
（`src/build.py` の `SUB_REWRITE`）。表示用のスライド側は最初から算用数字で書く。

## 声について

いまの音声は **Open JTalk（pyopenjtalk）** の合成音声。ネットワークもAPIキーも不要で
完全にオフラインで動くかわりに、声は機械的で抑揚が硬い。

より自然な声にしたい場合は `src/tts.py` の `synth_sentence()` だけを差し替える。
戻り値は「48kHz・float32・-1.0〜1.0 の 1次元配列」で、他のコードは触らなくてよい。

- VOICEVOX（ローカル、無料、商用可・クレジット表記が必要）
- Azure Speech / Google Cloud TTS（有料、自然さは高い）
- 自分で録音した音声（`out/narration.wav` を差し替えて `build.py` の音声生成を飛ばす）

## 公開の手順（ここは手作業）

このパイプラインは**アップロードまでは行わない**。YouTube への投稿には
チャンネルの認証情報が必要で、それはこのリポジトリにも実行環境にも置いていない。

1. YouTube Studio →「作成」→「動画をアップロード」で `out/video.mp4` を選ぶ
2. タイトルと説明 … `out/description.txt` の1行目がタイトル、空行以降が概要欄
3. サムネイル … `out/thumbnail.png`
4. 字幕 … 「字幕」タブから `out/subtitles.srt` をアップロード（言語: 日本語）
5. タグ … `out/tags.txt`
6. チャプターは概要欄の本文に含まれているので、別途の設定は要らない
   （0:00 から始まる3つ以上の目次があれば YouTube が自動で章に変換する）
7. 「子ども向けではない」を選択して公開

自動化したい場合は YouTube Data API v3 の `videos.insert` を使う。OAuth クライアントと
リフレッシュトークンをこの環境に置ければ、`src/upload.py` を足して最後まで自動化できる。

## 素材のライセンス

- フォント: Noto Sans JP / Noto Serif JP（SIL Open Font License 1.1）
- 図版: すべてこのリポジトリ内の SVG で描いている。外部素材は使っていない
- BGM・効果音: なし
