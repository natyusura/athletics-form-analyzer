# -*- coding: utf-8 -*-
"""
学びたい大人のための大学 — 第1回
「平均」にだまされない ― 数字を読むための3つの視点

このファイルが動画の“台本”そのもの。
各シーンは以下を持つ:
  id        : 出力ファイル名に使う識別子
  kind      : "anim"(章の頭などの演出つき) / "still"(静止スライド)
  narration : 音声合成に渡すテキスト。数字は読み間違いを避けるため漢数字で書く。
              空文字なら無音（映像だけ）。
  html      : <div class="stage"> の中身
  hold      : ナレーション後に足す静止時間（秒）
  lead      : ナレーション前に置く無音（秒）
  anim      : kind=="anim" のときのアニメーション尺（秒）
  chapter   : 目次(チャプター)の見出し。設定したシーンの開始時刻が概要欄の目次になる
"""

# ---------------------------------------------------------------- 図版パーツ

def dots_grid(highlight_last=True):
    """100人を10x10のドットで表す図。1人だけ金色。"""
    cells = []
    for i in range(100):
        r, c = divmod(i, 10)
        x, y = 40 + c * 62, 40 + r * 62
        last = (i == 99)
        if last and highlight_last:
            cells.append(
                f'<circle cx="{x}" cy="{y}" r="22" fill="#D9A441"/>'
                f'<circle cx="{x}" cy="{y}" r="32" fill="none" stroke="#D9A441" '
                f'stroke-width="2" opacity=".5"/>'
            )
        else:
            cells.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#3A4756"/>')
    return f'<svg width="700" height="700" viewBox="0 0 700 700">{"".join(cells)}</svg>'


def skewed_hist():
    """右に長い裾を持つ分布（所得型）。平均と中央値の位置を示す。"""
    heights = [8, 34, 92, 148, 176, 168, 140, 112, 86, 66, 50, 38, 29, 22, 17, 13, 10, 8, 6, 5, 4, 3, 3, 2, 2]
    bw, gap, x0, base = 48, 8, 90, 480
    bars = []
    for i, h in enumerate(heights):
        h = int(h * 1.9)
        x = x0 + i * (bw + gap)
        bars.append(f'<rect x="{x}" y="{base - h}" width="{bw}" height="{h}" rx="4" fill="#38485C"/>')
    med_x = x0 + 4 * (bw + gap) + bw / 2      # 中央値 = 山のあたり
    avg_x = x0 + 8 * (bw + gap) + bw / 2      # 平均  = 裾に引っ張られて右
    marks = f'''
      <line x1="{med_x}" y1="76" x2="{med_x}" y2="{base}" stroke="#6BA8DE" stroke-width="4"/>
      <text x="{med_x}" y="56" fill="#6BA8DE" font-size="32" font-weight="700" text-anchor="middle">中央値</text>
      <line x1="{avg_x}" y1="76" x2="{avg_x}" y2="{base}" stroke="#D9A441" stroke-width="4"/>
      <text x="{avg_x}" y="56" fill="#D9A441" font-size="32" font-weight="700" text-anchor="middle">平均値</text>
      <path d="M {med_x + 18} 112 L {avg_x - 20} 112" stroke="#5C6B7D" stroke-width="2"
            stroke-dasharray="6 7" marker-end="url(#ar)"/>
      <line x1="60" y1="{base}" x2="1500" y2="{base}" stroke="#26303D" stroke-width="2"/>
      <text x="1500" y="{base + 48}" fill="#5C6B7D" font-size="30" text-anchor="end">少数の大きな値が、平均だけを右へ引っ張る</text>
    '''
    return f'''<svg width="1560" height="546" viewBox="0 0 1560 546">
      <defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="3"
        orient="auto"><path d="M0,0 L8,3 L0,6 z" fill="#5C6B7D"/></marker></defs>
      {"".join(bars)}{marks}</svg>'''


def _class_hist(heights, color, mean_idx):
    bw, gap, x0, base = 42, 10, 24, 300
    bars = []
    for i, h in enumerate(heights):
        h = int(h * 1.3)
        x = x0 + i * (bw + gap)
        fill = color if h else "none"
        bars.append(f'<rect x="{x}" y="{base - h}" width="{bw}" height="{h}" rx="4" fill="{fill}"/>')
    mx = x0 + mean_idx * (bw + gap) + bw / 2
    bars.append(f'<line x1="{mx}" y1="24" x2="{mx}" y2="{base}" stroke="#D9A441" stroke-width="4"/>')
    bars.append(f'<text x="{mx}" y="{base + 48}" fill="#D9A441" font-size="30" font-weight="700" '
                f'text-anchor="middle">平均 60点</text>')
    bars.append(f'<line x1="8" y1="{base}" x2="662" y2="{base}" stroke="#26303D" stroke-width="2"/>')
    return f'<svg width="670" height="362" viewBox="0 0 670 362">{"".join(bars)}</svg>'


def hist_narrow():
    return _class_hist([0, 0, 4, 14, 44, 112, 190, 118, 46, 16, 5, 0], "#6BA8DE", 6)


def hist_bimodal():
    return _class_hist([6, 62, 150, 96, 22, 6, 6, 22, 96, 150, 62, 6], "#D97A6C", 5.5)


def survey_funnel():
    return '''<svg width="1540" height="360" viewBox="0 0 1540 360">
      <rect x="20" y="60" width="420" height="150" rx="12" fill="#151D27" stroke="#26303D" stroke-width="2"/>
      <text x="230" y="128" fill="#EEF2F7" font-size="46" font-weight="700" text-anchor="middle">卒業生 1,000人</text>
      <text x="230" y="176" fill="#5C6B7D" font-size="28" text-anchor="middle">本当に知りたい集団</text>

      <path d="M 470 135 L 560 135" stroke="#3A4756" stroke-width="3" marker-end="url(#ar2)"/>
      <text x="515" y="106" fill="#5C6B7D" font-size="26" text-anchor="middle">アンケート</text>

      <rect x="590" y="60" width="380" height="150" rx="12" fill="#151D27" stroke="#8A6A2C" stroke-width="2"/>
      <text x="780" y="128" fill="#D9A441" font-size="46" font-weight="700" text-anchor="middle">回答 200人</text>
      <text x="780" y="176" fill="#5C6B7D" font-size="28" text-anchor="middle">実際に数えられた集団</text>

      <rect x="590" y="248" width="380" height="88" rx="12" fill="#151D27" stroke="#26303D"
            stroke-width="2" stroke-dasharray="8 8"/>
      <text x="780" y="302" fill="#5C6B7D" font-size="34" text-anchor="middle">答えなかった 800人</text>
      <path d="M 780 214 L 780 242" stroke="#26303D" stroke-width="2" stroke-dasharray="6 6"/>

      <path d="M 1000 135 L 1090 135" stroke="#3A4756" stroke-width="3" marker-end="url(#ar2)"/>
      <text x="1290" y="120" fill="#EEF2F7" font-size="46" font-weight="700" text-anchor="middle">平均 1,000万円</text>
      <text x="1290" y="172" fill="#D97A6C" font-size="28" text-anchor="middle">＝ 答えた人だけの平均</text>
      <defs><marker id="ar2" markerWidth="10" markerHeight="10" refX="8" refY="3"
        orient="auto"><path d="M0,0 L8,3 L0,6 z" fill="#3A4756"/></marker></defs>
    </svg>'''


def bomber(show_answer=False):
    """真上から見た爆撃機の模式図。弾痕は翼と胴体に集中している。"""
    holes = [(400, 290), (470, 310), (540, 288), (600, 320), (870, 284), (884, 322),
             (1046, 300), (1290, 340), (1300, 316), (1366, 294), (1436, 308), (1502, 286),
             (930, 238), (958, 268), (912, 300), (966, 340), (928, 378), (950, 412),
             (908, 438), (962, 468)]
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="9" fill="#D97A6C"/>' for x, y in holes)
    critical = ""
    if show_answer:
        critical = '''
          <ellipse cx="960" cy="120" rx="86" ry="72" fill="none" stroke="#D9A441"
                   stroke-width="4" stroke-dasharray="10 8"/>
          <text x="960" y="52" fill="#D9A441" font-size="30" font-weight="700"
                text-anchor="middle">コックピット</text>
          <ellipse cx="754" cy="300" rx="86" ry="58" fill="none" stroke="#D9A441"
                   stroke-width="4" stroke-dasharray="10 8"/>
          <ellipse cx="1166" cy="300" rx="86" ry="58" fill="none" stroke="#D9A441"
                   stroke-width="4" stroke-dasharray="10 8"/>
          <text x="754" y="404" fill="#D9A441" font-size="30" font-weight="700"
                text-anchor="middle">エンジン</text>
          <text x="1166" y="404" fill="#D9A441" font-size="30" font-weight="700"
                text-anchor="middle">エンジン</text>
        '''
    return f'''<svg width="1560" height="560" viewBox="180 8 1560 560">
      <g fill="#2C3846" stroke="#3D4C5D" stroke-width="2">
        <path d="M 930 70 q 30 -22 60 0 l 22 380 q -52 22 -104 0 z"/>
        <path d="M 946 452 l 28 0 l 10 62 q -24 10 -48 0 z"/>
        <path d="M 300 268 l 620 -22 l 0 76 l -620 -18 q -20 -18 0 -36 z"/>
        <path d="M 1620 268 l -620 -22 l 0 76 l 620 -18 q 20 -18 0 -36 z"/>
        <path d="M 700 246 q 0 -34 34 -34 l 40 0 q 34 0 34 34 l 0 108 q 0 34 -34 34
                 l -40 0 q -34 0 -34 -34 z"/>
        <path d="M 1220 246 q 0 -34 -34 -34 l -40 0 q -34 0 -34 34 l 0 108 q 0 34 34 34
                 l 40 0 q 34 0 34 -34 z"/>
        <path d="M 760 470 l 200 -14 l 0 44 l -200 -12 q -12 -10 0 -18 z"/>
        <path d="M 1160 470 l -200 -14 l 0 44 l 200 -12 q 12 -10 0 -18 z"/>
      </g>
      <path d="M 930 88 q 30 -20 60 0 l 6 74 q -36 14 -72 0 z" fill="#1B2531" stroke="#3D4C5D" stroke-width="2"/>
      {dots}{critical}
    </svg>'''


# ---------------------------------------------------------------- 章タイトル

def chapter_card(kicker, title, sub):
    return f'''
    <div class="chapter">
      <div class="kicker" data-a="kicker">{kicker}</div>
      <div class="rule" data-a="rule"></div>
      <div class="title" data-a="title">{title}</div>
      <div class="sub" data-a="sub">{sub}</div>
    </div>'''


# ---------------------------------------------------------------- シーン一覧

TITLE_MAIN = '「平均」に<span class="q">だまされない</span>'
BRAND = "学 び た い 大 人 の た め の 大 学"

SCENES = [
    # ============================================================ オープニング
    dict(
        id="00_opening", kind="anim", anim=3.4, lead=0.6, hold=1.6,
        chapter="オープニング｜平均年収800万円の会社",
        narration="",
        html=f'''
        <div class="opening">
          <div class="brand" data-a="kicker">{BRAND}</div>
          <div class="main" data-a="title">{TITLE_MAIN}</div>
          <div class="rule" data-a="rule"></div>
          <div class="sub" data-a="sub">数字を読むための、3つの視点</div>
        </div>''',
    ),
    dict(
        id="01_hook", kind="still", hold=1.0,
        narration="ある会社の平均年収は、八百万円です。",
        html='''
        <div class="slide center">
          <div class="quote"><span class="mark">「</span>ある会社の平均年収は、<br>八百万円です<span class="mark">」</span></div>
        </div>''',
    ),
    dict(
        id="02_image", kind="still", hold=0.6,
        narration="この一文を聞いて、あなたはどんな景色を思い浮かべたでしょうか。"
                  "おそらく、社員の多くが八百万円くらいをもらっている会社。そんなイメージだったと思います。",
        html='''
        <div class="slide center">
          <div class="statement">たぶん、こんな会社を<br>思い浮かべたはずです</div>
          <div class="caption">社員の多くが 800万円前後 ―― という景色</div>
        </div>''',
    ),
    dict(
        id="03_reality", kind="still", hold=1.2,
        narration="ですが、その会社の社員百人のうち、九十九人の年収が三百万円で、"
                  "社長ひとりが五億円を受け取っていても、平均年収は八百万円になります。",
        html=f'''
        <div class="slide">
          <div class="eyebrow">実際にありうる内訳</div>
          <div class="slide-mid" style="flex-direction:row;align-items:center;gap:96px">
            <div>{dots_grid()}</div>
            <div style="flex:1">
              <div style="font-size:46px;line-height:1.9">
                <span style="color:#93A1B3">99人 ──</span> 年収 <b>300万円</b><br>
                <span style="color:#D9A441">1人 ──</span> 年収 <b style="color:#D9A441">5億円</b>
              </div>
              <div style="height:1px;background:#26303D;margin:46px 0"></div>
              <div style="font-size:56px;font-weight:700">平均年収 ＝ <em>800万円</em></div>
              <div style="margin-top:22px;font-size:30px;color:#5C6B7D">
                (300万 × 99 ＋ 5億) ÷ 100
              </div>
            </div>
          </div>
        </div>''',
    ),
    dict(
        id="04_no_lie", kind="still", hold=1.3,
        narration="平均は、嘘をついていません。計算は、どこまでも正しい。"
                  "それでも私たちは、間違った景色を見てしまいます。",
        html='''
        <div class="slide center">
          <div class="statement">平均は、嘘をつかない。<br>
            <span class="dim">それでも、誤解は生まれる。</span></div>
        </div>''',
    ),
    dict(
        id="05_agenda", kind="still", hold=1.6,
        narration="今日は、この、正しいのに誤解を生む数字と、どう付き合えばいいのかを、"
                  "三つの視点から考えていきます。"
                  "学びたい大人のための大学。今日の講義を、始めます。",
        html='''
        <div class="slide">
          <div class="eyebrow">本日の講義</div>
          <div class="h1" style="font-size:64px">平均値を見たときに立てる、3つの問い</div>
          <div class="slide-mid" style="flex:none;margin-top:64px">
            <div class="cards">
              <div class="card"><div class="num">第 一 講</div>
                <div class="t">平均は<br>「ふつうの人」ではない</div>
                <div class="d">中央値と並べて見る</div></div>
              <div class="card"><div class="num">第 二 講</div>
                <div class="t">同じ平均、<br>まったく違う現実</div>
                <div class="d">ばらつきを一緒に聞く</div></div>
              <div class="card"><div class="num">第 三 講</div>
                <div class="t">その平均は、<br>誰の平均か</div>
                <div class="d">数えられなかった人を疑う</div></div>
            </div>
          </div>
        </div>''',
    ),

    # ============================================================ 第一講
    dict(
        id="10_ch1", kind="anim", anim=3.2, lead=0.5, hold=1.4,
        chapter="第一講｜平均は「ふつうの人」ではない",
        narration="",
        html=chapter_card("第 一 講", "平均は<br>「ふつうの人」ではない", "MEAN IS NOT TYPICAL"),
    ),
    dict(
        id="11_def", kind="still", hold=1.0,
        narration="まず、いちばん大切な前提から確認します。"
                  "平均値、正確には算術平均は、全部を足して、人数で割ったものです。",
        html='''
        <div class="slide">
          <div class="eyebrow">前提の確認</div>
          <div class="h1">平均値（算術平均）とは</div>
          <div class="slide-mid">
            <div style="font-size:72px;font-weight:700;text-align:center;line-height:1.7">
              全部を足して、<br>人数で割った値
            </div>
          </div>
        </div>''',
    ),
    dict(
        id="12_redistribute", kind="still", hold=1.3,
        narration="これは言いかえると、みんなの持ち分をいったん全部集めて、"
                  "平等に配り直したら一人いくらになるか、という数字です。"
                  "つまり平均とは、実在する誰かではなく、配り直したあとの、架空の一人分なんですね。",
        html='''
        <div class="slide center">
          <div class="statement">平均とは、<br>
            <span class="dim">いったん全部集めて、配り直した</span><br>
            <em>架空の一人分</em></div>
          <div class="caption">＝ そこに、その金額の人が実在するとは限らない</div>
        </div>''',
    ),
    dict(
        id="13_trap", kind="still", hold=1.0,
        narration="ここに落とし穴があります。"
                  "私たちは無意識のうちに、平均を、ふつうの人、真ん中の人だと読んでしまう。"
                  "でも、平均は真ん中とは限りません。",
        html='''
        <div class="slide center">
          <div class="statement"><span class="dim">私たちは平均を</span><br>
            「ふつうの人」「真ん中の人」<span class="dim">として読む</span></div>
          <div class="caption">―― けれど、平均は真ん中とは限らない</div>
        </div>''',
    ),
    dict(
        id="14_median", kind="still", hold=1.2,
        narration="真ん中を表す数字は、別にあります。中央値です。"
                  "中央値は、全員を小さい順に並べたとき、ちょうど真ん中に立っている人の数字のことです。",
        html='''
        <div class="slide">
          <div class="eyebrow">もうひとつの代表値</div>
          <div class="h1">中央値（メジアン）</div>
          <div class="slide-mid">
            <div style="font-size:64px;font-weight:700;text-align:center;line-height:1.7">
              全員を小さい順に並べたとき、<br>ちょうど<em>真ん中に立っている人</em>の値
            </div>
          </div>
        </div>''',
    ),
    dict(
        id="15_compare", kind="still", hold=1.5,
        narration="さっきの会社で言えば、百人を年収順に並べた、その真ん中の人。"
                  "その人の年収は三百万円ですから、中央値は三百万円です。"
                  "平均八百万円、中央値三百万円。同じ会社を説明するはずの二つの数字が、これだけ食い違います。",
        html='''
        <div class="slide">
          <div class="eyebrow">同じ会社を、2つの数字で説明する</div>
          <div class="slide-mid">
            <div class="compare">
              <div class="pane accent"><div class="label">平 均 値</div>
                <div><span class="big">800</span><span class="unit">万円</span></div>
                <div class="note">全員の年収を合計し、100で割った値。<br>社長の5億円が丸ごと効いている。</div></div>
              <div class="pane"><div class="label">中 央 値</div>
                <div><span class="big">300</span><span class="unit">万円</span></div>
                <div class="note">100人を年収順に並べた、<br>50番目の人の年収。</div></div>
            </div>
          </div>
        </div>''',
    ),
    dict(
        id="16_why", kind="still", hold=1.4,
        narration="なぜ、こうなるのか。理由はとてもシンプルで、平均は極端に大きな数字に引っ張られるからです。"
                  "五億円というたった一つの数字が、百人分の平均を、ひとりで押し上げてしまった。"
                  "いっぽう中央値は、順番だけを見るので、どれだけ極端な人がいても、びくともしません。",
        html=f'''
        <div class="slide">
          <div class="eyebrow">なぜ2つは離れるのか</div>
          <div class="h1" style="font-size:60px">平均は<em>極端な値に引っ張られる</em>／中央値は動かない</div>
          <div class="slide-mid"><div class="figure" style="margin-top:0">{skewed_hist()}</div></div>
        </div>''',
    ),
    dict(
        id="17_practice", kind="still", hold=1.4,
        narration="ここから、実務的な結論がひとつ出てきます。"
                  "所得、貯蓄、資産、労働時間、ページの滞在時間。"
                  "こうした、上に大きく伸びうるものの平均を見たときは、必ず中央値も探してください。"
                  "その二つが大きく離れていたら、それは、一部の極端な数字に引っ張られている、というサインです。",
        html='''
        <div class="slide">
          <div class="eyebrow">使えるルール</div>
          <div class="h1" style="font-size:64px">「上に大きく伸びうる数字」は<br>必ず中央値とセットで見る</div>
          <div class="list">
            <div class="row"><span class="k">例</span>
              <span>所得・貯蓄・資産／労働時間／ページ滞在時間／売上・寄付額</span></div>
            <div class="row"><span class="k">合図</span>
              <span>平均と中央値が大きく離れていたら、<em>少数の極端な値に引っ張られている</em></span></div>
          </div>
        </div>''',
    ),
    dict(
        id="18_savings", kind="still", hold=1.6,
        narration="日本の世帯の貯蓄額が、まさにその代表例です。"
                  "ある代表的な調査では、平均値が千三百万円台なのに対して、中央値は数百万円台。"
                  "多くの人の実感に近いのは、あきらかに後者のほうです。",
        html='''
        <div class="slide">
          <div class="eyebrow">身近な例｜世帯の貯蓄額</div>
          <div class="slide-mid">
            <div class="compare">
              <div class="pane accent"><div class="label">平 均 値</div>
                <div><span class="big">1,300</span><span class="unit">万円台</span></div>
                <div class="note">ニュースの見出しになりやすい数字。</div></div>
              <div class="pane"><div class="label">中 央 値</div>
                <div><span class="big">数百</span><span class="unit">万円台</span></div>
                <div class="note">多くの人の実感に近い数字。</div></div>
            </div>
          </div>
          <div class="caption">※ 金融広報中央委員会「家計の金融行動に関する世論調査」など。<br>調査・年によって数字は動くが、平均が中央値を大きく上回る形は変わらない</div>
        </div>''',
    ),

    # ============================================================ 第二講
    dict(
        id="20_ch2", kind="anim", anim=3.2, lead=0.5, hold=1.4,
        chapter="第二講｜同じ平均、まったく違う現実",
        narration="",
        html=chapter_card("第 二 講", "同じ平均、<br>まったく違う現実", "THE SPREAD MATTERS"),
    ),
    dict(
        id="21_intro2", kind="still", hold=1.0,
        narration="さて、では中央値も一緒に見れば安心かというと、じつはそうでもありません。"
                  "二つ目の視点は、ばらつきです。",
        html='''
        <div class="slide center">
          <div class="statement"><span class="dim">中央値も見た。それで十分か？</span><br>
            2つ目の視点は <em>ばらつき</em></div>
        </div>''',
    ),
    dict(
        id="22_quiz", kind="still", hold=1.4,
        narration="ここに、二つのクラスがあります。"
                  "エークラスのテストの平均点は六十点。ビークラスの平均点も、六十点。"
                  "平均はまったく同じです。では、この二つのクラスは、同じクラスでしょうか。",
        html='''
        <div class="slide">
          <div class="eyebrow">問題</div>
          <div class="slide-mid">
            <div class="compare">
              <div class="pane"><div class="label">A ク ラ ス</div>
                <div><span class="big">60</span><span class="unit">点</span></div>
                <div class="note">テストの平均点</div></div>
              <div class="pane"><div class="label">B ク ラ ス</div>
                <div><span class="big">60</span><span class="unit">点</span></div>
                <div class="note">テストの平均点</div></div>
            </div>
          </div>
          <div class="caption">この2つは、同じクラスと言えるか？</div>
        </div>''',
    ),
    dict(
        id="23_answer", kind="still", hold=1.6,
        narration="エークラスは、ほとんどの生徒が五十五点から六十五点のあいだにいます。"
                  "いっぽうビークラスは、三十点台の生徒と、九十点台の生徒が、半分ずつ。"
                  "平均はどちらも六十点。けれど、教室で起きていることは、まるで違います。",
        html=f'''
        <div class="slide">
          <div class="eyebrow">中身を開くと</div>
          <div class="slide-mid" style="flex-direction:row;gap:64px;align-items:stretch">
            <div class="pane">
              <div class="label">A ク ラ ス ／ 平 均 60 点</div>
              <div class="pane-mid">{hist_narrow()}
                <div class="note" style="text-align:center">ほとんどが 55〜65点に固まっている</div></div>
            </div>
            <div class="pane">
              <div class="label">B ク ラ ス ／ 平 均 60 点</div>
              <div class="pane-mid">{hist_bimodal()}
                <div class="note" style="text-align:center">30点台と90点台が、半分ずつ</div></div>
            </div>
          </div>
        </div>''',
    ),
    dict(
        id="24_action", kind="still", hold=1.5,
        narration="エークラスの先生がすべきことは、クラス全体を、少しだけ押し上げる授業です。"
                  "ビークラスの先生がすべきことは、二つの層に、別々の手当てをすること。"
                  "同じ数字から、正反対の打ち手が出てきます。",
        html='''
        <div class="slide">
          <div class="eyebrow">打ち手は正反対になる</div>
          <div class="slide-mid">
            <div class="compare">
              <div class="pane"><div class="label">A ク ラ ス</div>
                <div style="font-size:52px;font-weight:700;line-height:1.5">
                  クラス全体を<br>少し押し上げる授業</div>
                <div class="note">全員に同じ処方が効く</div></div>
              <div class="pane"><div class="label">B ク ラ ス</div>
                <div style="font-size:52px;font-weight:700;line-height:1.5">
                  2つの層に<br>別々の手当てをする</div>
                <div class="note">全員に同じ処方は、どちらにも効かない</div></div>
            </div>
          </div>
          <div class="caption">同じ「平均60点」から、正反対の結論</div>
        </div>''',
    ),
    dict(
        id="25_sd", kind="still", hold=1.4,
        narration="この、散らばりの大きさを表す数字が、標準偏差です。"
                  "標準偏差は、ざっくり言えば、平均から、みんながどれくらい離れているか、その平均的な距離のことです。"
                  "この数字が小さければ、みんなが平均の近くに固まっている。大きければ、平均から遠くに散らばっている。",
        html='''
        <div class="slide">
          <div class="eyebrow">ばらつきを表す数字</div>
          <div class="h1">標準偏差（ひょうじゅんへんさ）</div>
          <div class="slide-mid">
            <div style="font-size:60px;font-weight:700;text-align:center;line-height:1.7">
              平均から、みんなが<br>どれくらい離れているか の<em>平均的な距離</em>
            </div>
          </div>
          <div class="list" style="margin-top:0">
            <div class="row"><span class="k">小</span><span>みんなが平均の近くに固まっている（Aクラス）</span></div>
            <div class="row"><span class="k">大</span><span>平均から遠くに散らばっている（Bクラス）</span></div>
          </div>
        </div>''',
    ),
    dict(
        id="26_crush", kind="still", hold=1.6,
        narration="覚えておいてほしいのは、この一言です。"
                  "平均とは、集団を一点に潰した数字である。"
                  "潰す前にそこに何があったのかは、平均だけを見ていても、絶対に分かりません。"
                  "ですから、平均を示されたら、こう聞いてください。その、ばらつきはどれくらいですか。",
        html='''
        <div class="slide center">
          <div class="statement">平均とは、<br>集団を<em>一点に潰した</em>数字。<br>
            <span class="dim">潰す前の形は、そこには残らない。</span></div>
          <div class="caption">だから聞く ――「その、ばらつきはどれくらいですか？」</div>
        </div>''',
    ),

    # ============================================================ 第三講
    dict(
        id="30_ch3", kind="anim", anim=3.2, lead=0.5, hold=1.4,
        chapter="第三講｜その平均は、誰の平均か",
        narration="",
        html=chapter_card("第 三 講", "その平均は、<br>誰の平均か", "WHO WAS COUNTED?"),
    ),
    dict(
        id="31_intro3", kind="still", hold=1.0,
        narration="三つ目の視点は、少し性質が違います。"
                  "計算の話ではなく、誰を数えたか、という話です。",
        html='''
        <div class="slide center">
          <div class="statement"><span class="dim">3つ目は、計算の話ではない。</span><br>
            <em>誰を数えたか</em> の話</div>
        </div>''',
    ),
    dict(
        id="32_survey", kind="still", hold=1.3,
        narration="ある大学が、卒業生にアンケートを取りました。現在の年収を教えてください。"
                  "返ってきた回答の平均は、一千万円でした。この大学は優秀だ。そう言えるでしょうか。",
        html='''
        <div class="slide center">
          <div class="quote" style="font-size:66px"><span class="mark">「</span>本学の卒業生の平均年収は、<br>1,000万円です<span class="mark">」</span></div>
          <div class="caption" style="font-size:36px;margin-top:56px">―― この大学は、優秀と言えるか？</div>
        </div>''',
    ),
    dict(
        id="33_funnel", kind="still", hold=1.5,
        narration="言えません。ここで数えられているのは、アンケートに答えた卒業生だけだからです。",
        html=f'''
        <div class="slide">
          <div class="eyebrow">誰が数えられたのか</div>
          <div class="slide-mid"><div class="figure" style="margin-top:0">{survey_funnel()}</div></div>
        </div>''',
    ),
    dict(
        id="34_bias", kind="still", hold=1.4,
        narration="順調にキャリアを築いている人ほど、母校のアンケートに答えたくなる。"
                  "うまくいっていない人ほど、答えないまま捨ててしまう。"
                  "そうやって、答えた人だけを集めた平均は、実態より必ず高く出ます。"
                  "これを、選択バイアス、あるいは生存者バイアスと呼びます。",
        html='''
        <div class="slide">
          <div class="eyebrow">回答するかどうかが、結果と結びついている</div>
          <div class="list" style="margin-top:20px">
            <div class="row"><span class="k">＋</span><span>順調な人ほど、母校のアンケートに<b>答えたくなる</b></span></div>
            <div class="row"><span class="k">−</span><span>うまくいっていない人ほど、<b>答えないまま捨てる</b></span></div>
          </div>
          <div class="slide-mid" style="flex:none;margin-top:72px">
            <div style="font-size:58px;font-weight:700;text-align:center;line-height:1.6">
              → 答えた人だけの平均は、<em>実態より必ず高く出る</em>
            </div>
            <div class="caption">選択バイアス ／ 生存者バイアス</div>
          </div>
        </div>''',
    ),
    dict(
        id="35_bomber_q", kind="still", hold=1.5,
        narration="有名な例が、第二次世界大戦中の、アメリカ軍の話です。"
                  "帰還した爆撃機を調べたところ、翼と胴体に、たくさんの弾痕がありました。"
                  "軍はこう考えます。弾痕の多い翼と胴体を、装甲で補強しよう。",
        html=f'''
        <div class="slide">
          <div class="eyebrow">有名な例｜帰還した爆撃機</div>
          <div class="slide-mid"><div class="figure" style="margin-top:0">{bomber(False)}</div>
          <div class="caption" style="margin-top:20px;font-size:34px">
            帰ってきた機体の弾痕は、翼と胴体に集中していた<br>
            <span style="color:#93A1B3">→ 「翼と胴体を補強しよう」</span></div></div>
        </div>''',
    ),
    dict(
        id="36_wald", kind="still", hold=1.4,
        narration="これに待ったをかけたのが、統計学者のアブラハム・ウォールドでした。"
                  "彼はこう言います。補強すべきは、その逆だ。エンジンとコックピットだ、と。",
        html=f'''
        <div class="slide">
          <div class="eyebrow">統計学者アブラハム・ウォールドの答え</div>
          <div class="slide-mid"><div class="figure" style="margin-top:0">{bomber(True)}</div>
          <div class="caption" style="margin-top:20px;font-size:34px">
            補強すべきは、その逆。<span style="color:#D9A441">弾痕の「ない」場所</span>だ</div></div>
        </div>''',
    ),
    dict(
        id="37_reason", kind="still", hold=1.6,
        narration="理由は、こうです。調べられたのは、帰ってきた機体だけである。"
                  "翼を撃たれた機体は、帰ってこられた。だから、そこに弾痕が残っている。"
                  "エンジンを撃たれた機体は、そもそも帰ってこなかった。だから、データに現れない。"
                  "弾痕のない場所こそが、致命傷の場所だったんです。",
        html='''
        <div class="slide">
          <div class="eyebrow">なぜそう言えるのか</div>
          <div class="list" style="margin-top:24px">
            <div class="row"><span class="k">1</span><span>調べられたのは <b>帰ってきた機体だけ</b></span></div>
            <div class="row"><span class="k">2</span><span>翼を撃たれた機体は <b>帰ってこられた</b> → だから弾痕が残っている</span></div>
            <div class="row"><span class="k">3</span><span>エンジンを撃たれた機体は <b>帰ってこなかった</b> → だからデータに現れない</span></div>
          </div>
          <div class="slide-mid" style="flex:none;margin-top:76px">
            <div style="font-size:60px;font-weight:700;text-align:center">
              <em>弾痕のない場所</em>こそが、致命傷の場所
            </div>
          </div>
        </div>''',
    ),
    dict(
        id="38_silence", kind="still", hold=1.6,
        narration="数字は、そこにあるものしか語りません。"
                  "数えられなかったものについては、完全に沈黙します。"
                  "だから、平均を見るときの三つ目の問いは、これです。"
                  "この平均には、誰が入っていて、誰が入っていないのか。",
        html='''
        <div class="slide center">
          <div class="statement">数字は、そこにあるものしか語らない。<br>
            <span class="dim">数えられなかったものには、完全に沈黙する。</span></div>
          <div class="caption" style="font-size:36px">
            問い ――「この平均には、誰が入っていて、誰が入っていないのか？」</div>
        </div>''',
    ),

    # ============================================================ まとめ
    dict(
        id="40_ch4", kind="anim", anim=3.0, lead=0.5, hold=1.3,
        chapter="まとめ｜3つの問いと、要約が捨てたもの",
        narration="",
        html=chapter_card("ま と め", "3つの問いを、<br>持ち帰る", "SUMMARY"),
    ),
    dict(
        id="41_recap", kind="still", hold=2.0,
        narration="今日の三つの視点を、もう一度並べます。"
                  "ひとつ。平均は、ふつうの人ではない。中央値と並べて見る。"
                  "ふたつ。平均は、集団を一点に潰した数字。ばらつきを一緒に聞く。"
                  "みっつ。平均は、数えられた人のもの。誰が入っていないかを疑う。",
        html='''
        <div class="slide">
          <div class="eyebrow">今日の3つの視点</div>
          <div class="slide-mid" style="flex:none;margin-top:48px">
            <div class="cards">
              <div class="card"><div class="num">1</div>
                <div class="t">平均は<br>「ふつうの人」ではない</div>
                <div class="d">→ 中央値と<b>並べて見る</b></div></div>
              <div class="card"><div class="num">2</div>
                <div class="t">平均は集団を<br>一点に潰した数字</div>
                <div class="d">→ ばらつきを<b>一緒に聞く</b></div></div>
              <div class="card"><div class="num">3</div>
                <div class="t">平均は<br>数えられた人のもの</div>
                <div class="d">→ 誰が入っていないかを<b>疑う</b></div></div>
            </div>
          </div>
        </div>''',
    ),
    dict(
        id="42_notspecial", kind="still", hold=1.3,
        narration="この三つは、専門知識ではありません。"
                  "数字を見たときに、心のなかで唱える、三つの問いです。",
        html='''
        <div class="slide center">
          <div class="statement"><span class="dim">これは専門知識ではなく、</span><br>
            数字を見たときに唱える<em>3つの問い</em></div>
        </div>''',
    ),
    dict(
        id="43_summary_cost", kind="still", hold=1.8,
        narration="平均値は、世界を要約するための、とても優れた道具です。"
                  "要約は便利で、そして、必ず何かを捨てています。"
                  "何が捨てられたのかを問える人が、数字に使われるのではなく、数字を使える人です。",
        html='''
        <div class="slide center">
          <div class="statement" style="font-size:62px">
            要約は便利で、<span class="dim">そして</span>必ず何かを捨てている。<br>
            <span style="display:inline-block;margin-top:36px">
              <em>何が捨てられたか</em>を問える人が、<br>数字を「使える」人になる。</span></div>
        </div>''',
    ),
    dict(
        id="44_ending", kind="anim", anim=2.6, lead=0.4, hold=2.8,
        narration="学びたい大人のための大学。次回の講義も、お待ちしています。",
        html=f'''
        <div class="ending">
          <div class="main" data-a="title">今日の講義は、ここまで。</div>
          <div class="rule" data-a="rule" style="height:1px;background:#8A6A2C;margin-top:52px"></div>
          <div class="brand" data-a="sub">{BRAND}</div>
        </div>''',
    ),
]
