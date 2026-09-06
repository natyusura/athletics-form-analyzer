#!/usr/bin/env bash
# template.html を Chromium でレンダリングして 1280x720 の PNG を書き出す。
#   ./build.sh out/a.png "v=a&l1=温室効果&l2=の正体"
set -euo pipefail
cd "$(dirname "$0")"

CHROME="${CHROME:-/opt/pw-browsers/chromium-1194/chrome-linux/chrome}"
[ -x "$CHROME" ] || CHROME="$(command -v chromium || command -v chromium-browser || command -v google-chrome)"

OUT="${1:?出力先の png を指定してください}"
QUERY="${2:-}"
W=1280; H=720

TMP="$(mktemp -d "$PWD/.build-XXXXXX")"; trap 'rm -rf "$TMP"' EXIT

run_chrome() { "$CHROME" --headless --disable-gpu --no-sandbox --hide-scrollbars \
                 --force-device-scale-factor=1 --virtual-time-budget=5000 "$@" 2>/dev/null; }

# ヘッドレスのビューポートはウィンドウ指定より小さくなる（Chrome のバージョン依存）。
# 実測して差分を足し、狙いどおり 1280x720 で撮れるようにする。
cat > "$TMP/probe.html" <<'HTML'
<body><i id=o></i><script>o.textContent='H='+innerHeight</script></body>
HTML
probe=$(run_chrome --window-size="$W,900" --dump-dom "file://$TMP/probe.html" | grep -o 'H=[0-9][0-9]*' | head -1 || true)
delta=$(( 900 - ${probe#H=} ))
[ "$delta" -ge 0 ] 2>/dev/null || delta=0

run_chrome --window-size="$W,$((H + delta))" --screenshot="$TMP/shot.png" \
           "file://$PWD/template.html?${QUERY}" >/dev/null

mkdir -p "$(dirname "$OUT")"
python3 tools_crop.py "$TMP/shot.png" "$OUT" "$W" "$H" >/dev/null
echo "$OUT"
