#!/usr/bin/env bash
# 「温室効果の正体」回のサムネイル 3 案をまとめて書き出す。
set -euo pipefail
cd "$(dirname "$0")"
BASE="l1=温室効果&l2=の正体&kicker=イメージだけで語られがち&sub=光は通す。熱は<em>返す</em>。"
./build.sh out/onshitsu-kouka-no-shoutai-a.png "v=a&$BASE"   # 紺：の正体＝黄
./build.sh out/onshitsu-kouka-no-shoutai-b.png "v=b&$BASE"   # 紺：左右反転／の正体＝朱
./build.sh out/onshitsu-kouka-no-shoutai-c.png "v=c&$BASE"   # 暖色：の正体＝赤
