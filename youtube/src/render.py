# -*- coding: utf-8 -*-
"""
スライドを 1920x1080 の PNG に描画する。

- kind="still" → 1枚だけ書き出す            out/frames/<id>.png
- kind="anim"  → 連番で書き出す（章タイトルの演出）out/frames/<id>/0000.png ...

演出は data-a 属性でパーツを指定し、進行度 p(0→1) から
不透明度・せり上がり・罫線の伸びを計算している。効果音は一切なし、
動きも「フェード」「わずかなせり上がり」「罫線が伸びる」の3つだけに絞っている。
"""

import os
import pathlib
import shutil

from playwright.sync_api import sync_playwright

import content

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "out"
FRAMES = OUT / "frames"
WORK = OUT / "_work"

CHROME = "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"
FPS = 30

PAGE = """<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<link rel="stylesheet" href="{css}">
</head><body>
<div class="stage">{body}</div>
<script>
function clamp01(x){{ return x < 0 ? 0 : (x > 1 ? 1 : x); }}
function seg(p, a, b){{ return clamp01((p - a) / (b - a)); }}
function ease(t){{ return 1 - Math.pow(1 - t, 3); }}   // easeOutCubic

// パーツごとの登場タイミング [開始, 終了]
const WINDOW = {{ kicker:[0.00,0.40], rule:[0.14,0.62], title:[0.30,0.78], sub:[0.58,1.00] }};
const RULE_W = {{ opening:620, ending:360, chapter:440 }};

function apply(p){{
  document.querySelectorAll('[data-a]').forEach(function(el){{
    const key = el.dataset.a;
    const w = WINDOW[key] || [0, 1];
    const t = ease(seg(p, w[0], w[1]));
    if (key === 'rule') {{
      const host = el.parentElement.className.split(' ')[0];
      el.style.width = (RULE_W[host] || 440) * t + 'px';
      el.style.opacity = t;
    }} else {{
      el.style.opacity = t;
      el.style.transform = 'translateY(' + ((1 - t) * 18).toFixed(2) + 'px)';
    }}
  }});
}}
window.__apply = apply;
const params = new URLSearchParams(location.search);
apply(params.has('p') ? parseFloat(params.get('p')) : 1);
</script>
</body></html>
"""


def build_page(scene):
    css = os.path.relpath(HERE / "theme.css", WORK)
    return PAGE.format(css=css, body=scene["html"])


def render_all(only=None):
    WORK.mkdir(parents=True, exist_ok=True)
    FRAMES.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=CHROME, args=["--force-device-scale-factor=1"])
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)

        for scene in content.SCENES:
            sid = scene["id"]
            if only and sid not in only:
                continue

            html_path = WORK / f"{sid}.html"
            html_path.write_text(build_page(scene), encoding="utf-8")
            page.goto(html_path.as_uri())
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(120)

            if scene["kind"] == "anim":
                outdir = FRAMES / sid
                if outdir.exists():
                    shutil.rmtree(outdir)
                outdir.mkdir(parents=True)
                n = max(2, int(round(scene["anim"] * FPS)))
                for i in range(n):
                    page.evaluate(f"window.__apply({i / (n - 1)})")
                    page.screenshot(path=str(outdir / f"{i:04d}.png"))
                print(f"  anim  {sid}  {n} frames")
            else:
                page.screenshot(path=str(FRAMES / f"{sid}.png"))
                print(f"  still {sid}")

        browser.close()


if __name__ == "__main__":
    import sys
    render_all(only=set(sys.argv[1:]) or None)
