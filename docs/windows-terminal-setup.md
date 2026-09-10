# Windows ターミナル環境セットアップ手順

このドキュメントは、Windows PC でターミナルを開き、このリポジトリ
(`athletics-form-analyzer`) を手元で動かせるようになるまでの手順書です。

想定読者: ターミナルをほとんど触ったことがない人。
所要時間: 30〜45分（ダウンロード待ち含む）。

---

## 目次

1. [ターミナルを開く](#1-ターミナルを開く)
2. [最低限おぼえるコマンド](#2-最低限おぼえるコマンド)
3. [Git をインストールする](#3-git-をインストールする)
4. [このリポジトリを手元に持ってくる](#4-このリポジトリを手元に持ってくる)
5. [プロトタイプをローカルで動かす](#5-プロトタイプをローカルで動かす)
6. [Claude Code をローカルで動かす](#6-claude-code-をローカルで動かす)
7. [困ったときは](#7-困ったときは)

---

## 1. ターミナルを開く

Windows には「ターミナル」と呼べるものが何種類かあります。まずは
**Windows Terminal + PowerShell** から始めるのが一番ラクです。

### 1-A. 一番かんたんな開き方

キーボードで **`Win` キー + `X`** を同時押し → メニューが出る →
**「ターミナル」**（または「Windows PowerShell」）をクリック。

黒い（または紺色の）ウィンドウが開いて、こんな行が出ていれば成功です。

```
PS C:\Users\あなたの名前>
```

この `PS C:\Users\あなたの名前>` の部分を **プロンプト** と呼びます。
「今ここにいますよ、命令をどうぞ」という意味です。
以降この手順書では、プロンプトは省略してコマンドだけを書きます。

### 1-B. Windows Terminal が入っていない場合

Windows 11 なら標準で入っています。Windows 10 で見当たらない場合は、
Microsoft Store で「**Windows Terminal**」を検索してインストールしてください
（無料）。

### 1-C. 特定のフォルダでターミナルを開く

エクスプローラーでフォルダを開いた状態で、
**フォルダ内の何もないところを Shift + 右クリック** →
「**ターミナルで開く**」または「**PowerShell ウィンドウをここで開く**」。

これを覚えておくと `cd` でフォルダを移動する手間が省けます。

### 1-D. （参考）WSL という選択肢

将来的に本格的に開発をするなら、Windows の中で Linux を動かす
**WSL (Windows Subsystem for Linux)** を入れる手もあります。
Claude Code を動かすなら WSL の方が安定します（[第6章](#6-claude-code-をローカルで動かす)参照）。

インストールは PowerShell を**管理者として実行**して以下1行。

```powershell
wsl --install
```

実行後 PC を再起動すると Ubuntu のセットアップが始まり、
ユーザー名とパスワードを聞かれます。設定が終われば、
スタートメニューから「Ubuntu」で Linux のターミナルが開きます。

> **注意**: WSL のパスワード入力は、打っても画面に何も表示されません
> （`*` すら出ません）。故障ではないので、そのまま打って Enter してください。

---

## 2. 最低限おぼえるコマンド

ターミナルは「今いるフォルダ」の概念がすべてです。まずこの4つ。

| コマンド | 読み | 意味 |
|---|---|---|
| `pwd` | print working directory | 今どのフォルダにいるか表示 |
| `ls` | list | 今のフォルダの中身を一覧表示 |
| `cd フォルダ名` | change directory | そのフォルダに入る |
| `cd ..` | | 一つ上のフォルダに戻る |

実際に打ってみましょう。

```powershell
pwd
ls
cd Documents
ls
cd ..
```

### 覚えておくと一気にラクになる操作

| 操作 | 効果 |
|---|---|
| **Tab キー** | 入力途中のファイル名・フォルダ名を補完してくれる。**必ず使うこと**（打ち間違いが激減します） |
| **↑ / ↓ キー** | 前に打ったコマンドを呼び出す |
| **Ctrl + C** | 実行中のコマンドを強制終了する（固まったらこれ） |
| `cls` | 画面をきれいにする |
| `exit` | ターミナルを閉じる |

### パスにスペースが含まれるとき

`C:\Users\山田 太郎\Documents` のようにスペースが入るパスは、
**ダブルクォートで囲みます**。

```powershell
cd "C:\Users\山田 太郎\Documents"
```

---

## 3. Git をインストールする

Git は「コードの変更履歴を管理する道具」です。このリポジトリを
手元に持ってくるのに必要になります。

### インストール

PowerShell に以下を貼り付けて Enter。

```powershell
winget install --id Git.Git -e --source winget
```

> `winget` が「認識されていません」と出る場合は、Microsoft Store で
> 「アプリ インストーラー」を検索してインストールするか、
> https://git-scm.com/download/win から普通にインストーラーを
> ダウンロードして実行してください。設定は全部デフォルトのままで大丈夫です。

### インストール後の確認

**ターミナルを一度閉じて、開き直してから**（これが重要です。新しく入れた
コマンドは、ターミナルを開き直さないと認識されません）以下を実行。

```powershell
git --version
```

`git version 2.xx.x` のように出れば成功です。

### 初期設定（初回のみ）

自分の名前とメールアドレスを Git に教えます。ここで設定した情報が
コミットの記録に残ります。

```powershell
git config --global user.name "あなたの名前"
git config --global user.email "soukenjyukuyuki@gmail.com"
```

---

## 4. このリポジトリを手元に持ってくる

### 4-1. 置き場所を決めて移動する

ここでは `C:\Users\あなたの名前\dev` に置くことにします。

```powershell
cd ~
mkdir dev
cd dev
```

> `~` は「自分のホームフォルダ」を意味する記号です。
> `C:\Users\あなたの名前` と同じ意味になります。

### 4-2. clone（クローン）する

```powershell
git clone https://github.com/natyusura/athletics-form-analyzer.git
cd athletics-form-analyzer
```

GitHub のユーザー名とパスワードを聞かれた場合は、ブラウザが開いて
GitHub のログイン画面が出ます。そこでログインすれば通ります。

### 4-3. 中身を確認する

```powershell
ls
```

`prototype` と `docs` フォルダが見えれば成功です。

### 4-4. 作業ブランチに切り替える

```powershell
git fetch origin
git checkout claude/terminal-setup-rtsqwt
```

### よく使う Git コマンド

```powershell
git status              # 今何が変更されているか確認
git branch -a           # ブランチ一覧
git pull origin master  # 最新の変更を取り込む
git log --oneline -10   # 直近10件のコミット履歴
```

---

## 5. プロトタイプをローカルで動かす

`prototype/index.html` は MediaPipe BlazePose を使った姿勢推定の
検証用ページです。

### 方法A: ダブルクリックで開く（お手軽）

エクスプローラーで `prototype\index.html` をダブルクリック。
Chrome または Edge で開きます。

動画ファイルを読み込むだけならこれで動きます。

### 方法B: ローカルサーバーで開く（推奨）

**カメラ機能を使う場合は、こちらでないと動きません。**
ブラウザはセキュリティ上、`file://` で開いたページにカメラを
使わせないことがあるためです。

Python が入っていれば、ターミナルで以下1行です。

```powershell
cd prototype
python -m http.server 8000
```

`Serving HTTP on :: port 8000` と表示されたら、ブラウザで
**http://localhost:8000** を開きます。

止めるときは、ターミナルで **Ctrl + C**。

> **Python が入っていない場合**
> ```powershell
> winget install --id Python.Python.3.12 -e
> ```
> インストール後、**ターミナルを開き直して**から再度実行してください。
>
> **Node.js 派の場合**（Python の代わり）
> ```powershell
> winget install --id OpenJS.NodeJS.LTS -e
> ```
> ターミナルを開き直してから:
> ```powershell
> cd prototype
> npx serve -l 8000
> ```

### 動作確認のポイント

`prototype/README.md` に検証項目がまとまっています。

- 動画を開いて骨格が表示されるか
- FPS が 30 以上出ているか
- 角度の数値が破綻なく動くか
- スロー再生（0.05x〜1x）が安定するか

> 初回はモデルファイル（約8MB）をダウンロードするので、
> 起動まで少し待ちます。ネット接続が必要です。

---

## 6. Claude Code をローカルで動かす

自分の PC のターミナルから Claude Code を使えるようにします。

### 6-1. 前提: Node.js

Claude Code は Node.js 18 以上が必要です。

```powershell
node --version
```

出ない、またはバージョンが 18 未満なら:

```powershell
winget install --id OpenJS.NodeJS.LTS -e
```

**ターミナルを開き直して** `node --version` を再確認してください。

### 6-2. インストール

```powershell
npm install -g @anthropic-ai/claude-code
```

### 6-3. 起動とログイン

作業したいフォルダに移動してから起動します。

```powershell
cd ~\dev\athletics-form-analyzer
claude
```

初回はブラウザが開いて認証画面が出るので、
Claude のアカウント（`soukenjyukuyuki@gmail.com`）でログインしてください。

プロンプトが出たら、あとは日本語で話しかけるだけです。

```
> prototype/index.html の FPS 表示部分を説明して
```

### 6-4. 覚えておくと便利なコマンド

| 入力 | 意味 |
|---|---|
| `/help` | 使えるコマンド一覧 |
| `/config` | 設定（モデル・テーマなど）を変更 |
| `/clear` | 会話履歴をリセット |
| `/fast` | 高速モードの切り替え |
| `Ctrl + C` を2回 | 終了 |

### 6-5. うまく動かないとき

Windows のネイティブ環境（PowerShell）で不具合が出る場合は、
[1-D](#1-d-参考-wsl-という選択肢) の WSL を入れて、Ubuntu のターミナルから
同じ手順（Node.js インストール → `npm install -g @anthropic-ai/claude-code`）
を実行するのが確実です。

WSL 内から Windows 側のファイルにアクセスするパスは
`/mnt/c/Users/あなたの名前/dev/...` になります。
ただし**動作速度の面では、WSL 内のホーム（`~/dev/...`）に
clone し直す方が快適です**。

---

## 7. 困ったときは

| 症状 | 対処 |
|---|---|
| `xxx は認識されていません` | インストール直後なら**ターミナルを開き直す**。それでもダメならインストールし直し |
| `npm install -g` で権限エラー | ターミナルを**管理者として実行**して再試行（PowerShell を右クリック →「管理者として実行」） |
| コマンドが終わらない・固まった | **Ctrl + C** |
| 打ち間違いが多い | ファイル名は途中まで打って **Tab キー** で補完する |
| どこにいるか分からなくなった | `pwd` で現在地確認 → `cd ~` でホームに戻る |
| ブラウザで骨格が表示されない | Chrome か Edge を使う。ネット接続を確認（モデルを都度DLするため） |
| カメラが起動しない | `file://` ではなく [方法B](#方法b-ローカルサーバーで開く推奨) のローカルサーバー経由で開く |

### 画面の内容をそのまま貼って聞くのが一番早い

エラーが出たら、**そのエラーメッセージを丸ごとコピーして** Claude に
貼り付けてください。エラー文には原因がほぼ書いてあります。

ターミナルのコピーは、範囲をドラッグで選択 → **Ctrl + C**（または右クリック）。
