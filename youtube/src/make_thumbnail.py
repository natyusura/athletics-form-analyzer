# -*- coding: utf-8 -*-
"""サムネイル（1280x720）を書き出す。小さく表示されても読める字だけを置く。"""

import pathlib

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "out"
WORK = OUT / "_work"
CHROME = "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"

HTML = """<!doctype html><html lang="ja"><head><meta charset="utf-8">
<link rel="stylesheet" href="{css}">
<style>
  html, body, .stage {{ width: 1280px; height: 720px; }}
  .t {{ position: absolute; inset: 0; display: flex; align-items: center;
        padding: 0 68px; gap: 56px; }}
  .l {{ flex: 1.5; }}
  .brand {{ font-size: 24px; letter-spacing: .34em; color: #7C8A9C; margin-bottom: 26px; }}
  .big {{ font-family: "NSerifJP", serif; font-weight: 700; font-size: 94px;
          line-height: 1.24; letter-spacing: .01em; }}
  .big .g {{ color: #D9A441; }}
  .rule {{ width: 200px; height: 3px; background: #8A6A2C; margin: 34px 0 26px; }}
  .sub {{ font-size: 34px; color: #A7B4C4; letter-spacing: .06em; }}
  .r {{ flex: 1; display: flex; flex-direction: column; gap: 22px; }}
  .r .cap {{ font-size: 26px; color: #7C8A9C; letter-spacing: .12em; }}
  .box {{ background: #151D27; border: 2px solid #26303D; border-radius: 16px;
          padding: 26px 30px 30px; }}
  .box.a {{ border-color: #8A6A2C; }}
  .box .k {{ font-size: 26px; font-weight: 700; letter-spacing: .16em; color: #93A1B3;
             margin-bottom: 10px; }}
  .box .v {{ font-size: 78px; font-weight: 900; line-height: 1; }}
  .box.a .v {{ color: #D9A441; }}
  .box .u {{ font-size: 30px; font-weight: 700; color: #93A1B3; margin-left: 6px; }}
</style></head><body>
<div class="stage"><div class="t">
  <div class="l">
    <div class="brand">学 び た い 大 人 の た め の 大 学</div>
    <div class="big">「平均」に<br><span class="g">だまされない</span></div>
    <div class="rule"></div>
    <div class="sub">数字を読むための、3つの視点</div>
  </div>
  <div class="r">
    <div class="cap">同じ会社の、同じ年収データ</div>
    <div class="box a"><div class="k">平 均 値</div>
      <div><span class="v">800</span><span class="u">万円</span></div></div>
    <div class="box"><div class="k">中 央 値</div>
      <div><span class="v">300</span><span class="u">万円</span></div></div>
  </div>
</div></div></body></html>
"""


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    path = WORK / "thumbnail.html"
    path.write_text(HTML.format(css="../../src/theme.css"), encoding="utf-8")
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME)
        page = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        page.goto(path.as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(150)
        page.screenshot(path=str(OUT / "thumbnail.png"))
        b.close()
    print(OUT / "thumbnail.png")


if __name__ == "__main__":
    main()
