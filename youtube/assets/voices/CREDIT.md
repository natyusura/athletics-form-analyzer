# 音声データの出典と表示義務

## tohoku-f01-neutral.htsvoice

HTS voice "tohoku-f01"
Copyright (c) 2015 Intelligent Communication Network (Ito-Nose) Laboratory,
Tohoku University.

ライセンス: Creative Commons Attribution 4.0 International (CC BY 4.0)
https://creativecommons.org/licenses/by/4.0/
出典: https://github.com/icn-lab/htsvoice-tohoku-f01

**この音声を使った動画を公開する場合、概要欄などにクレジット表記が必要です。**
表記例:

    音声合成: Open JTalk / HTS voice "tohoku-f01"
    (c) 2015 Intelligent Communication Network Laboratory, Tohoku University
    CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

## もう一つの声（nitech）

pyopenjtalk に同梱されている `nitech_jp_atr503_m001.htsvoice`。
Copyright (c) 2003-2015 Nagoya Institute of Technology / HTS Working Group。
研究・商用ともに利用可（修正BSD系のライセンス）。詳細は pyopenjtalk のライセンス表記を参照。

声の切り替えは `src/tts.py` の `VOICE` を "tohoku" / "nitech" で行う。
