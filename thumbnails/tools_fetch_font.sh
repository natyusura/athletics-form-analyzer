#!/usr/bin/env bash
# Google Fonts から、指定テキストに含まれる文字だけをサブセット化した
# Noto Sans JP (Black) を取得し、base64 で assets/font.css に埋め込む。
# ネットワークが無い環境ではスキップされ、テンプレートは端末のゴシック体にフォールバックする。
set -euo pipefail
cd "$(dirname "$0")"

TEXT="${1:-$(cat assets/glyphs.txt)}"
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'

fetch_one() {
  local weight="$1" out="$2"
  local css url
  css=$(curl -sSfG --data-urlencode "family=Noto Sans JP:wght@${weight}" \
              --data-urlencode "text=${TEXT}" \
              -H "User-Agent: $UA" "https://fonts.googleapis.com/css2") || return 1
  url=$(sed -n "s/.*src: url(\([^)]*\)).*/\1/p" <<<"$css" | head -1)
  [ -n "$url" ] || return 1
  curl -sSf -o "$out" "$url"
}

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
: > assets/font.css
for w in 700 900; do
  if fetch_one "$w" "$tmp/$w.woff2"; then
    {
      echo "@font-face{font-family:'Noto Sans JP';font-style:normal;font-weight:$w;font-display:block;"
      printf "src:url(data:font/woff2;base64,%s) format('woff2');}\n" "$(base64 -w0 "$tmp/$w.woff2")"
    } >> assets/font.css
    echo "embedded Noto Sans JP $w ($(stat -c%s "$tmp/$w.woff2") bytes)"
  else
    echo "warn: could not fetch weight $w — falling back to local gothic" >&2
  fi
done
